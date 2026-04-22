# IC-DA-2025

This project uses Python notebooks for preprocessing, classical and quantum analysis, and report generation.

## 1) Create a Conda environment

Using Python 3.11 is recommended (compatible with the project notebooks).

```bash
conda create -n ic-da-2025 python=3.11 -y
conda activate ic-da-2025
```

## 2) Install dependencies

With the environment activated, install the project packages:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## 3) Register a Jupyter kernel (optional, recommended)

```bash
python -m ipykernel install --user --name ic-da-2025 --display-name "Python (ic-da-2025)"
```

Then open Jupyter and select this kernel in the notebooks.

## 4) Run notebooks

```bash
jupyter lab
```

The notebooks are in `notebooks/`.

## Important notes

- For Parquet read/write operations, the project uses `pyarrow`.
- For Excel export, the project uses `openpyxl`.

## Recreate the environment from scratch

If you want to recreate it:

```bash
conda deactivate
conda remove -n ic-da-2025 --all -y
```
