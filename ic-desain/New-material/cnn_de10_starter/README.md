# CNN accelerator for Nios V: starter files

Classifies 32x32 RGB images as cat, deer, dog or horse. Plain Verilog, no vendor blocks.

| Folder or file | Content |
|---|---|
| `rtl/` | `pe.v`, `cnn_core.v`, `cnn_avmm.v` (top, Avalon-MM) and the testbench `tb.v` |
| `weights.hex`, `bias.hex` | Trained 8-bit weights and biases |
| `tv/` | 24 test images with Python's expected scores and classes |
| `planted_bugs/` | Six broken copies of the RTL, to check that the testbench catches errors |
| `sw/` | C driver, one test image and `board_main.c` |
| `sw/pc_simulation/` | C-only CNN and the small RISC-V simulator used for the speed comparison |
| `train.py`, `golden.py`, `export.py`, `q.npz` | Training, integer reference model, file export, trained model |

## Run the simulation

From this folder:

    iverilog -g2005 -o sim rtl/*.v
    vvp sim

Expected: `PASS: 24 of 24 images match, 109516 cycles per image`

To test a planted bug, replace `rtl/*.v` with `planted_bugs/<name>/*.v rtl/tb.v`. The result must be FAIL.

In Questa, compile `rtl/*.v`, run `tb` and use this folder as the working directory, because the `.hex` paths are relative.

## In Quartus

- `weights.hex` and `bias.hex` are plain text for `$readmemh`, not Intel HEX. If Quartus cannot find them, write their full path in `cnn_core.v`.
- Do not add `tb.v` to synthesis.
- In Component Editor: top module `cnn_avmm`, address units WORDS, read latency 1, no waitrequest. The address span is 8 KB.
- Name the instance `cnn_avmm_0`, or change `CNN_BASE` in `cnn_accel.h`.

## Status

- Checked: simulation, six planted bugs, driver compiled for RISC-V and tested on a register model.
- Not checked: Quartus compile, timing, Vivado report, real board. `board_main.c` has only been compiled on a PC.
- To retrain, put CIFAR-10 images in `ds/train/<class>/` and `ds/test/<class>/` (github.com/YoongiKim/CIFAR-10-images).
