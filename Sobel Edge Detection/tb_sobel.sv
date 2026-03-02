module tb_sobel;

  localparam int W = 256;
  localparam int H = 160;
  localparam int N = W*H;

  localparam string INFILE   = "input_gray.memh";
  localparam string REFFILE  = "reference_output.memh";
  localparam string OUTFILE  = "dut_output.memh";
  localparam string OUTPGM   = "dut_output.pgm";

  // Instantiate DUT (it reads/writes files internally in its initial block)
  sobel_filter #(
    .W(W), .H(H),
    .INFILE(INFILE),
    .OUTFILE(OUTFILE)
  ) dut();

  logic [7:0] ref_mem [0:N-1];
  logic [7:0] dut_mem [0:N-1];

  task automatic write_pgm(input string fname, input logic [7:0] mem [0:N-1]);
    int fd;
    int x, y;
    fd = $fopen(fname, "w");
    if (fd == 0) begin
      $display("[TB] ERROR: Cannot open %s", fname);
      $finish;
    end
    $fdisplay(fd, "P2");
    $fdisplay(fd, "%0d %0d", W, H);
    $fdisplay(fd, "255");
    for (y = 0; y < H; y++) begin
      for (x = 0; x < W; x++) begin
        $fwrite(fd, "%0d ", mem[y*W + x]);
      end
      $fwrite(fd, "\n");
    end
    $fclose(fd);
  endtask

  initial begin : CHECK
    int i;
    int mism;
    int max_show;
    mism = 0;
    max_show = 10;

    // wait a little for DUT initial block to finish
    #1;

    $display("[TB] Reading reference: %s", REFFILE);
    $readmemh(REFFILE, ref_mem);

    $display("[TB] Reading DUT output: %s", OUTFILE);
    $readmemh(OUTFILE, dut_mem);

    for (i = 0; i < N; i++) begin
      if (dut_mem[i] !== ref_mem[i]) begin
        mism++;
        if (mism <= max_show) begin
          $display("[TB] MISMATCH @%0d: DUT=%02h REF=%02h", i, dut_mem[i], ref_mem[i]);
        end
      end
    end

    if (mism == 0) $display("[TB] PASS: DUT matches reference for all %0d pixels.", N);
    else $display("[TB] FAIL: %0d mismatches out of %0d pixels.", mism, N);

    $display("[TB] Writing %s", OUTPGM);
    write_pgm(OUTPGM, dut_mem);

    $finish;
  end

endmodule
