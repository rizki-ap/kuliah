`timescale 1ns/1ps
// Self-checking: drives the bus like Nios V, compares with Python golden results
module tb;
  parameter N = 24;
  reg clk = 0, reset = 1; always #10 clk = ~clk;             // 50 MHz
  reg [10:0] a = 0; reg wr = 0, rd = 0; reg [31:0] wd = 0; wire [31:0] q;
  cnn_avmm dut (clk, reset, a, wr, rd, wd, q);
  reg [31:0] im [0:1024*N-1]; reg [31:0] gz [0:4*N-1]; reg [31:0] gc [0:N-1];
  integer n, k, fail = 0; reg bad;
  task w(input [10:0] ad, input [31:0] d); begin @(negedge clk); a = ad; wd = d; wr = 1; @(negedge clk); wr = 0; end endtask
  task r(input [10:0] ad); begin @(negedge clk); a = ad; rd = 1; @(negedge clk); rd = 0; end endtask
  initial begin
    $readmemh("tv/img.hex", im); $readmemh("tv/logit.hex", gz); $readmemh("tv/class.hex", gc);
    repeat (4) @(negedge clk); reset = 0;
    for (n = 0; n < N; n = n + 1) begin
      for (k = 0; k < 1024; k = k + 1) w(11'd1024 + k, im[1024*n + k]);
      w(0, 1);
      w(11'd1024, 32'h00FFFFFF);                              // write while busy: must be ignored
      w(0, 1);                                                // start while busy: must be ignored
      r(0); while (!q[1]) r(0);
      bad = 0;
      for (k = 0; k < 4; k = k + 1) begin r(11'd4 + k); if (q !== gz[4*n + k]) begin bad = 1;
        if (fail < 3) $display("  image %0d logit %0d: got %0d expected %0d", n, k, $signed(q), $signed(gz[4*n + k])); end end
      r(1); if (q !== gc[n]) bad = 1;
      if (bad) fail = fail + 1;
    end
    r(2);
    $display("%s: %0d of %0d images match, %0d cycles per image", fail ? "FAIL" : "PASS", N - fail, N, q);
    $finish;
  end
endmodule
