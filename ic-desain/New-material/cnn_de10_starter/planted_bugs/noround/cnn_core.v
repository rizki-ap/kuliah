// Right shift per layer, from the quantised model
`ifndef SH0
`define SH0 7
`endif
`ifndef SH1
`define SH1 7
`endif
`ifndef SH2
`define SH2 8
`endif
// 3 x (conv 3x3 + ReLU + maxpool 2x2) + fully connected, 8 parallel PEs
module cnn_core (
  input  wire        clk, reset,
  input  wire        start,
  output reg         busy, done,
  input  wire        img_we,
  input  wire [9:0]  img_waddr,
  input  wire [23:0] img_wdata,          // {B,G,R}, each pixel - 128
  output reg  [31:0] cycles,
  output reg  [1:0]  class_id,
  output reg  [127:0] logits
);
  // ---- memories (all on-chip) ----
  reg [23:0]  img  [0:1023];
  reg [63:0]  amem [0:511];
  reg [63:0]  wrom [0:1258];
  reg [255:0] brom [0:7];
  initial begin
    $readmemh("weights.hex", wrom);
    $readmemh("bias.hex", brom);
  end

  // ---- layer table ----
  reg [1:0] layer;
  reg [5:0] ch;       // input channels
  reg [2:0] lw;       // log2(input width)
  reg [1:0] grp_last;
  reg [8:0] rbase, wbase;
  reg [3:0] shift;
  always @* case (layer)
    2'd0: begin ch=6'd3;  lw=3'd5; grp_last=2'd0; rbase=9'd0;   wbase=9'd0;   shift=4'd`SH0; end
    2'd1: begin ch=6'd8;  lw=3'd4; grp_last=2'd1; rbase=9'd0;   wbase=9'd256; shift=4'd`SH1; end
    2'd2: begin ch=6'd16; lw=3'd3; grp_last=2'd3; rbase=9'd256; wbase=9'd384; shift=4'd`SH2; end
    default: begin ch=6'd32; lw=3'd2; grp_last=2'd0; rbase=9'd384; wbase=9'd0; shift=4'd1; end
  endcase
  wire fc = (layer == 2'd3);

  // ---- counters: group, pooled cell, sub-pixel, kernel, channel ----
  reg [1:0]  grp, sub, ky, kx;
  reg [3:0]  py, px;
  reg [5:0]  c;
  reg [10:0] waddr, wstart;
  reg [2:0]  baddr;
  wire [1:0] klast = fc ? 2'd3 : 2'd2;
  wire [3:0] plast = (4'd1 << (lw - 3'd1)) - 4'd1;
  wire signed [6:0] ay = fc ? {5'd0, ky} : {2'd0, py, sub[1]} + {5'd0, ky} - 7'sd1;
  wire signed [6:0] ax = fc ? {5'd0, kx} : {2'd0, px, sub[0]} + {5'd0, kx} - 7'sd1;
  wire inside = (ay >= 0) && (ax >= 0) && (ay < (7'sd1 <<< lw)) && (ax < (7'sd1 <<< lw));
  wire [9:0] pix   = ({5'd0, ay[4:0]} << lw) | {5'd0, ax[4:0]};
  wire [8:0] raddr = (layer <= 2'd1) ? rbase + pix[8:0] :
                     (layer == 2'd2) ? rbase + {pix[7:0], c[3]} :
                                       rbase + {pix[6:0], c[4:3]};

  localparam IDLE=3'd0, LOAD=3'd1, RUN=3'd2, DRAIN=3'd3, POOL=3'd4, WRITE=3'd5, FIN=3'd6;
  reg [2:0] st;
  reg [1:0] dr;
  wire run = (st == RUN);
  wire klast_all = (c == ch - 6'd1) && (kx == klast) && (ky == klast);

  // ---- read pipeline: address -> memory -> PE ----
  reg [63:0] aword, wword;
  reg [23:0] iword;
  reg        v1, in1;
  reg [2:0]  c1;
  always @(posedge clk) begin
    aword <= amem[raddr];
    iword <= img[pix];
    wword <= wrom[waddr];
    v1 <= run; in1 <= inside; c1 <= c[2:0];
    if (img_we) img[img_waddr] <= img_wdata;
  end
  wire [7:0] abyte = (layer == 2'd0) ? iword[{c1[1:0], 3'b000} +: 8] : aword[{c1, 3'b000} +: 8];
  wire signed [7:0] act = in1 ? abyte : 8'sd0;

  // ---- 8 processing elements + pooling register ----
  reg  [255:0] bword;
  always @(posedge clk) bword <= brom[baddr];
  wire [63:0]  q;
  wire [255:0] acc;
  reg  [63:0]  best;
  genvar i;
  generate for (i = 0; i < 8; i = i + 1) begin : g
    pe u (.clk(clk), .load(st == LOAD), .en(v1), .bias(bword[32*i +: 32]), .act(act),
          .wgt(wword[8*i +: 8]), .shift(shift), .acc(acc[32*i +: 32]), .q(q[8*i +: 8]));
    always @(posedge clk)
      if (st == POOL) best[8*i +: 8] <= (sub == 0 || q[8*i +: 8] > best[8*i +: 8]) ? q[8*i +: 8] : best[8*i +: 8];
  end endgenerate

  wire [8:0] cell_a = ({5'd0, py} << (lw - 3'd1)) | {5'd0, px};
  wire [8:0] wr_a   = (layer == 2'd0) ? wbase + cell_a :
                      (layer == 2'd1) ? wbase + {cell_a[7:0], grp[0]} :
                                        wbase + {cell_a[6:0], grp};
  always @(posedge clk) if (st == WRITE) amem[wr_a] <= best;

  // ---- argmax ----
  wire signed [31:0] z0 = acc[31:0], z1 = acc[63:32], z2 = acc[95:64], z3 = acc[127:96];
  wire m01 = z1 > z0, m23 = z3 > z2;
  wire signed [31:0] a = m01 ? z1 : z0, b = m23 ? z3 : z2;

  // ---- control FSM ----
  reg bwait;
  always @(posedge clk) begin
    if (reset) begin st <= IDLE; busy <= 0; done <= 0; cycles <= 0; end
    else begin
      if (busy) cycles <= cycles + 1;
      case (st)
      IDLE: if (start) begin
        busy <= 1; done <= 0; cycles <= 0; layer <= 0; grp <= 0; sub <= 0; py <= 0; px <= 0;
        ky <= 0; kx <= 0; c <= 0; waddr <= 0; wstart <= 0; baddr <= 0; bwait <= 1; st <= LOAD; end
      LOAD: if (bwait) bwait <= 0; else st <= RUN;       // wait for bias memory
      RUN: begin
        waddr <= waddr + 1;
        if (c == ch - 6'd1) begin c <= 0;
          if (kx == klast) begin kx <= 0; ky <= (ky == klast) ? 2'd0 : ky + 2'd1; end
          else kx <= kx + 2'd1; end
        else c <= c + 6'd1;
        if (klast_all) begin st <= DRAIN; dr <= 0; end end
      DRAIN: begin dr <= dr + 2'd1; if (dr == 2'd1) st <= fc ? FIN : POOL; end
      POOL: begin
        sub <= sub + 2'd1;
        if (sub == 2'd3) st <= WRITE;
        else begin waddr <= wstart; st <= LOAD; end end
      WRITE: begin
        st <= LOAD;
        if (px != plast) begin px <= px + 4'd1; waddr <= wstart; end
        else begin px <= 0;
          if (py != plast) begin py <= py + 4'd1; waddr <= wstart; end
          else begin py <= 0; wstart <= waddr; baddr <= baddr + 3'd1; bwait <= 1;
            if (grp != grp_last) grp <= grp + 2'd1;
            else begin grp <= 0; layer <= layer + 2'd1; end end end end
      FIN: begin
        logits <= acc[127:0];
        class_id <= (b > a) ? {1'b1, m23} : {1'b0, m01};
        busy <= 0; done <= 1; st <= IDLE; end
      default: st <= IDLE;
      endcase
    end
  end
endmodule
