module sobel_filter #(
  parameter int W = 256,
  parameter int H = 160,
  parameter string INFILE  = "input_gray.memh",
  parameter string OUTFILE = "dut_output.memh"
);

  localparam int N = W*H;

  logic [7:0] img_in  [0:N-1];
  logic [7:0] img_out [0:N-1];

  function automatic int abs_i(input int v);
    if (v < 0) abs_i = -v; else abs_i = v;
  endfunction

  function automatic int clip8(input int v);
    if (v < 0) clip8 = 0;
    else if (v > 255) clip8 = 255;
    else clip8 = v;
  endfunction

  // Main compute
  initial begin : RUN
    int x, y;
    int gx, gy, mag;
    int idx;

    // init output to 0
    for (idx = 0; idx < N; idx++) img_out[idx] = 8'h00;

    $display("[SOBEL] Reading input: %s", INFILE);
    $readmemh(INFILE, img_in);

    // Sobel kernels:
    // Gx = [-1 0 1; -2 0 2; -1 0 1]
    // Gy = [ 1 2 1;  0 0 0; -1 -2 -1]
    for (y = 1; y < H-1; y++) begin
      for (x = 1; x < W-1; x++) begin
        gx = 0;
        gy = 0;

        // Row y-1
        gx += -1 * img_in[(y-1)*W + (x-1)];
        gx +=  0 * img_in[(y-1)*W + (x  )];
        gx +=  1 * img_in[(y-1)*W + (x+1)];

        gy +=  1 * img_in[(y-1)*W + (x-1)];
        gy +=  2 * img_in[(y-1)*W + (x  )];
        gy +=  1 * img_in[(y-1)*W + (x+1)];

        // Row y
        gx += -2 * img_in[(y  )*W + (x-1)];
        gx +=  0 * img_in[(y  )*W + (x  )];
        gx +=  2 * img_in[(y  )*W + (x+1)];

        gy +=  0 * img_in[(y  )*W + (x-1)];
        gy +=  0 * img_in[(y  )*W + (x  )];
        gy +=  0 * img_in[(y  )*W + (x+1)];

        // Row y+1
        gx += -1 * img_in[(y+1)*W + (x-1)];
        gx +=  0 * img_in[(y+1)*W + (x  )];
        gx +=  1 * img_in[(y+1)*W + (x+1)];

        gy += -1 * img_in[(y+1)*W + (x-1)];
        gy += -2 * img_in[(y+1)*W + (x  )];
        gy += -1 * img_in[(y+1)*W + (x+1)];

        mag = clip8(abs_i(gx) + abs_i(gy));
        img_out[y*W + x] = mag[7:0];
      end
    end

    $display("[SOBEL] Writing output: %s", OUTFILE);
    $writememh(OUTFILE, img_out);

    $display("[SOBEL] Done.");
  end

endmodule
