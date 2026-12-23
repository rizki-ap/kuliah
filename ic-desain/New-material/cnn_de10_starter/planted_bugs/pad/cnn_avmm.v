// Avalon-MM agent: register map seen by Nios V (32-bit words, read latency 1)
//  0x0000 CTRL   W bit0 = start      | STATUS R bit0 = busy, bit1 = done
//  0x0004 CLASS  R 0 cat 1 deer 2 dog 3 horse
//  0x0008 CYCLES R clock cycles of the last run
//  0x0010-0x001C LOGIT0..3 R (signed)
//  0x1000-0x1FFC IMAGE W 1024 pixels, {8'd0, B, G, R}, each value - 128
module cnn_avmm (
  input  wire        clk, reset,
  input  wire [10:0] avs_address,
  input  wire        avs_write, avs_read,
  input  wire [31:0] avs_writedata,
  output reg  [31:0] avs_readdata
);
  wire busy, done; wire [31:0] cycles; wire [1:0] class_id; wire [127:0] logits;
  wire img_we = avs_write &&  avs_address[10] && !busy;
  wire start  = avs_write && !avs_address[10] && avs_address[9:0] == 0 && avs_writedata[0] && !busy;
  cnn_core core (.clk(clk), .reset(reset), .start(start), .busy(busy), .done(done),
    .img_we(img_we), .img_waddr(avs_address[9:0]), .img_wdata(avs_writedata[23:0]),
    .cycles(cycles), .class_id(class_id), .logits(logits));
  always @(posedge clk) if (avs_read) case (avs_address)
    11'd0: avs_readdata <= {30'd0, done, busy};
    11'd1: avs_readdata <= {30'd0, class_id};
    11'd2: avs_readdata <= cycles;
    11'd4: avs_readdata <= logits[31:0];
    11'd5: avs_readdata <= logits[63:32];
    11'd6: avs_readdata <= logits[95:64];
    11'd7: avs_readdata <= logits[127:96];
    default: avs_readdata <= 32'd0;
  endcase
endmodule
