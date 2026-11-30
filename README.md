# Multi-Crop Plant Disease Classification Using Optimized Random Forest

A reproducible, leak-free classical Computer Vision and Machine Learning research project classifying plant diseases across multiple crop categories using handcrafted visual features (RGB/HSV Color Histograms, GLCM Texture, HOG Shape), feature selection, and an **Optimized Random Forest** classifier.

## Dataset

- **Dataset:** Bangladesh Multi-Crop Plant Disease Classification Dataset
- **Source:** [`Saon110/bd-crop-vegetable-plant-disease-dataset`](https://huggingface.co/datasets/Saon110/bd-crop-vegetable-plant-disease-dataset)
- **Reported Statistics (to be locally verified in Phases 02–03):**
  - Total images: `123,588` (`86,467` train / `24,698` valid / `12,423` test)
  - Classes: `94` disease and healthy classes
  - Crop count note: Proposal states `13` crops; dataset card lists `14` crop names (to be verified against actual metadata).

## Environment Setup

1. Create and activate the virtual environment (Windows):
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate.bat
   ```
   *(If PowerShell blocks `Activate.ps1`, invoke `.\.venv\Scripts\python.exe` directly or use Command Prompt `activate.bat`.)*
2. Install verified dependencies:
   ```cmd
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
3. Verify environment & hardware:
   ```cmd
   .venv\Scripts\python.exe src\verify_environment.py
   .venv\Scripts\python.exe src\system_info.py
   .venv\Scripts\python.exe -m pytest tests\ -v
   ```

## Project Structure

- `configs/` — YAML project configuration (`project_config.yaml`)
- `dataset/` — Immutable `raw/`, `train/`, `valid/`, and `test/` splits (gitignored)
- `src/` — Modular Python source code
- `notebooks/` — Interactive Jupyter notebooks (`01_environment_setup.ipynb`, etc.)
- `features/` — Cached `float32` feature matrices and metadata (gitignored)
- `models/` — Serialized Baseline RF, Optimized RF, and preprocessing pipelines (gitignored)
- `results/` — Verification reports, metrics, confusion matrices, and plots
- `experiments/` — Run configurations, logs, and checkpoints
- `tests/` — Automated pytest verification suite
- `documentation/` — Project Master Register, audit reports, phase logs, and academic report
