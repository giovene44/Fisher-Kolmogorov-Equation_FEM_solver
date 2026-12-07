# Fisher-Kolmogorov equation for neurodegenerative diseases

A C++ finite element solver that simulates how misfolded proteins spread through the brain, as in Alzheimer's and Parkinson's disease. It was written for the course *Numerical Methods for Partial Differential Equations* (Politecnico di Milano, A.Y. 2024/2025).

**Authors:** Lorenzo Esposito, Francesco Grassi and Giorgio Venezia

The model follows [Weickenmeier, Jucker, Goriely and Kuhl (2019)](https://doi.org/10.1016/j.jmps.2018.10.013). It combines the Fisher-Kolmogorov equation, which describes growth, with a diffusion term that spreads faster along the brain's nerve fibres than across them.

## What it does

- **3D solver** (`src/brain-nD`): runs on a brain mesh, written with [deal.II](https://www.dealii.org/) and MPI.
- **1D solver** (`src/brain`): a simpler version for testing how the parameters behave.
- Implicit time stepping, with Newton's method for the nonlinear part.
- Two diffusion types in 3D: `radial` (the same in all directions) and `axonal` (faster along fibres).

The full derivation is in the [report](text/report/main.pdf). The [slides](text/slides/presentation.pdf) give a shorter overview.

## Results

Run time of the 3D problem on the test mesh, by number of MPI processes:

| Processes | Total time (s) | Speed-up |
|---|---|---|
| 1 | 1411 | 1.0x |
| 2 | 1025 | 1.4x |
| 4 | 781 | 1.8x |
| 8 | 699 | 2.0x |
| 16 | 577 | 2.4x |

Solving the system takes almost all of the time. Setup is fastest with 4 processes and gets slower after that, because the processes spend more time talking to each other. The report explains why.

## Requirements

- A C++17 compiler and CMake 3.12 or newer
- An MPI library
- Boost 1.72 or newer
- deal.II 9.3.1 or newer, built with MPI and Trilinos
- Python 3 with `pandas`, `matplotlib` and `numpy` (only for the plot scripts)

On the university cluster, load the modules first:

```bash
module load gcc-glibc dealii
```

## Build and run (3D)

```bash
cd src/brain-nD
mkdir build && cd build
cmake ..
make
```

Get the mesh before running:

1. Create the folder `src/brain-nD/mesh`.
2. Download the [test mesh](https://www.dropbox.com/scl/fi/a3099q5ulovb4hbfvs08w/mesh.msh?rlkey=0s0f0gi62pr7h8dq897zris73&st=826vvc5o&dl=0) into it.
3. Name it `brain_gm_wm.msh`, or change `mesh_file_name` in `src/params/parameters.prm`.

> This is a test mesh. We are not allowed to share the original mesh from the authors of the article.

Run from the `build` folder:

```bash
mpirun -np 4 ./main
```

Results are written as `.pvtu` files that you can open in [ParaView](https://www.paraview.org/). Run times are saved in `src/brain-nD/csv/`.

## Parameters

Edit `src/params/parameters.prm`. Values for the grey and white matter are written as `1:value,2:value`.

| Parameter | Meaning |
|---|---|
| `mesh_file_name` | Mesh file, relative to the `build` folder |
| `degree` | Polynomial degree of the finite elements |
| `T`, `deltat` | Total simulated time and time step |
| `theta` | Time stepping scheme (1.0 is implicit Euler) |
| `alpha` | Growth rate |
| `d_ext` | Diffusion coefficient in all directions |
| `d_axn` | Extra diffusion along nerve fibres |
| `diffusion_type` | `radial` or `axonal` |

## Build and run (1D)

```bash
cd src/brain
mkdir build && cd build
cmake ..
make
mpirun -np 1 ./main-1D
```

The 1D program runs several fixed test configurations, so its parameters are set in `src/brain/src/main-1D.cpp`.

## Helper scripts

In `src/scripts`:

- `plots.py` makes the run-time graphs from a CSV file.
- `unify_images.py` joins the 1D result images into one picture.
- `from_inp_to_msh.py` converts an Abaqus `.inp` mesh to `.msh`.

## Folder structure

```text
src/brain-nD   3D solver and run-time data
src/brain      1D solver
src/common     shared CMake settings
src/params     parameter file
src/scripts    Python helper scripts
text/report    report (LaTeX source and PDF)
text/slides    presentation
```

## Reference

J. Weickenmeier, M. Jucker, A. Goriely, E. Kuhl. *A physics-based model explains the prion-like features of neurodegeneration in Alzheimer's disease, Parkinson's disease, and amyotrophic lateral sclerosis.* Journal of the Mechanics and Physics of Solids 124 (2019) 264-281.