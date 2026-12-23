// One processing element: multiply-accumulate, then round, shift, clip (ReLU)
module pe (
  input  wire               clk,
  input  wire               load,    // start a new sum from the bias
  input  wire               en,      // add one product
  input  wire signed [31:0] bias,
  input  wire signed [7:0]  act,
  input  wire signed [7:0]  wgt,
  input  wire [3:0]         shift,
  output reg  signed [31:0] acc,
  output wire [7:0]         q
);
  reg signed [15:0] prod;
  reg               en_d;
  always @(posedge clk) begin
    prod <= act * wgt;
    en_d <= en;
    if (load)      acc <= bias;
    else if (en_d) acc <= acc + {{16{prod[15]}}, prod};
  end
  wire signed [31:0] half = 32'sd1 <<< (shift - 4'd1);
  wire signed [31:0] r    = (acc + half) >>> shift;
  assign q = r[31] ? 8'd0 : (r > 32'sd127) ? 8'd127 : r[7:0];
endmodule
