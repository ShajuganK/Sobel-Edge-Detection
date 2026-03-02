Milestone 1 - Sobel Edge Detection (Behavioral Simulation)

Files included
1) test_image.png                 : test image (resized to 256x160)
2) input_gray.memh                : grayscale pixels used as DUT input (1 byte/line, hex)
3) reference_output.png           : reference Sobel magnitude image (Python)
4) reference_output.memh          : reference pixels (1 byte/line, hex)
5) sobel_filter.sv                : DUT (behavioral Sobel)
6) tb_sobel.sv                    : testbench (compares DUT vs reference)
7) report.pdf                     : submission report
8) (optional) dut_output.memh/pgm : generated when you run simulation

How to run (example using Icarus Verilog)
- Put sobel_filter.sv, tb_sobel.sv, input_gray.memh, reference_output.memh in the same folder.
- Run:
    iverilog -g2012 -o sim tb_sobel.sv sobel_filter.sv
    vvp sim
- Outputs:
    dut_output.memh
    dut_output.pgm   (view with any image viewer that supports PGM)

Sobel details
- 3x3 kernels:
  Gx = [-1 0 1; -2 0 2; -1 0 1]
  Gy = [ 1 2 1;  0 0 0; -1 -2 -1]
- magnitude = |Gx| + |Gy| (L1), clipped to 0..255
- border pixels set to 0
