# PHASE 01.3: PROJECT TECHNOLOGY STACK AND COMPATIBLE SOFTWARE VERSIONS

**Project Title:** Multi-Crop Plant Disease Classification Using Optimized Random Forest  
**Phase:** Phase 01 — Project Environment Setup  
**Sub-Phase:** 01.3 — Select the Project Technology Stack and Compatible Software Versions  
**Date:** 2026-12-01  
**Status:** `IN PROGRESS` (Awaiting User Review & Approval)

---

## 1. Project Information

| Attribute | Value | Reference |
| :--- | :--- | :--- |
| **Project Title** | Multi-Crop Plant Disease Classification Using Optimized Random Forest | `PHASE_01_1_PROJECT_REQUIREMENTS.md` |
| **Primary Algorithm** | `RandomForestClassifier` (Scikit-learn) | `Project_Prompt.md` |
| **Target Environment** | Windows 11 64-bit (`10.0.26300`), 16 CPU cores, `15.11 GB` RAM (`3.78 GB` free at inspection), `183.72 GB` free on `F:\`, No NVIDIA GPU | `PHASE_01_2_ENVIRONMENT_INSPECTION.md` |

---

## 2. Programming Language Selection

- **Selected Language:** **Python (`3.14.6`, 64-bit AMD64)**
- **Justification:**
  1. **Ecosystem Coverage:** Native support for Scikit-learn, OpenCV, Pillow, scikit-image, NumPy, Pandas, and Hugging Face `datasets`.
  2. **Environment Readiness:** Already installed on the host (`C:\Program Files\Python314\python.exe`) with `pip 26.1.2` and `venv` support.
  3. **Reproducibility & Academic Standard:** Standard language for machine learning research, Jupyter notebooks, and modular `.py` pipelines.
  4. **64-bit Memory Addressing:** Essential for handling `float32` feature matrices for large datasets.
- **Compatibility Caveat:** Because `3.14.6` is very recent, wheel availability for currently uninstalled packages (`scikit-image`, `datasets`, `huggingface_hub`) must be verified during **Phase 01.4** (`NEEDS VERIFICATION`).

---

## 3. Development Environment Selection

| Tool | Decision | Justification |
| :--- | :--- | :--- |
| **IDE / Editor** | **Antigravity IDE + Visual Studio Code (`1.148.0`)** | Both are active/installed; ideal for modular `src/*.py` development, Git integration, and terminal execution. |
| **Interactive Notebooks** | **Jupyter Notebook** (via `jupyter` + `ipykernel` in `.venv`) | `jupyter` is already installed; `jupyterlab` is **NOT REQUIRED** unless preferred later, avoiding duplicate notebook workflows. |
| **Environment Isolation** | **Python `venv` (`.venv` in `F:\Multi-Crop-Plant-Disease\.venv`)** | Built into Python 3.14.6 (`venv` verified available); isolates project dependencies cleanly without polluting system Python. |
| **Version Control** | **Git (`2.55.0.windows.2`)** | Already initialized in `F:\Multi-Crop-Plant-Disease` (`main` branch). |

---

## 4. Library Selection

### A. Data Handling
- **NumPy:** Multi-dimensional array storage (`float32` feature matrices, image arrays), vectorized histogram/stat computations. **Essential.**
- **Pandas:** Tabular metadata, class counts, classification reports, hyperparameter search results, and comparison tables. **Essential.**

### B. Image Processing
- **OpenCV (`opencv-python`):** Fast C++-backed image resizing, BGR→RGB/HSV/Grayscale conversion, and fast color histogram computation (`cv2.calcHist`). **Essential.**
- **Pillow (`PIL`):** Safe image format/integrity verification (`Image.verify()`), RGB loading fallback, and metadata inspection. **Essential.**
- **scikit-image (`skimage`):** Gray-Level Co-occurrence Matrix (`graycomatrix`, `graycoprops`) for GLCM texture features and Histogram of Oriented Gradients (`hog`) for shape/edge features. **Essential.** *(Not yet installed; verify in Phase 01.4.)*

### C. Machine Learning
- **Scikit-learn (`sklearn`):** `RandomForestClassifier`, `SelectFromModel`, `mutual_info_classif`, `StandardScaler`/`MinMaxScaler`, `GridSearchCV`, `RandomizedSearchCV`, `LabelEncoder`, and evaluation metrics (`accuracy_score`, `precision_recall_fscore_support`, `confusion_matrix`, `classification_report`). **Essential.**

### D. Visualization
- **Matplotlib:** Core plotting for sample images, class distributions, feature importance bars, and metric comparisons. **Essential.**
- **Seaborn:** High-level statistical plots (heatmaps for confusion matrices, correlation matrices, distribution plots). **Essential.**

### E. Dataset Access
- **Hugging Face `datasets`:** Programmatic loading/downloading of `Saon110/bd-crop-vegetable-plant-disease-dataset` splits (`train`, `valid`, `test`). **Essential.** *(Not yet installed; verify in Phase 01.4.)*
- **Hugging Face `huggingface_hub`:** Repository metadata inspection, authentication handling (if gated/rate-limited), and file download utilities. **Essential.** *(Not yet installed; verify in Phase 01.4.)*

### F. Utilities
- **Joblib:** Efficient serialization (`dump`/`load`) of large Random Forest models and preprocessing/selection pipelines, plus parallel backend support. **Essential.**
- **tqdm:** Progress bars for batch image processing, feature extraction, and quality checks across 123k+ images. **Essential.**
- **pathlib** (stdlib): Cross-platform path handling on Windows (`F:\...`). **Essential.**
- **logging** (stdlib): Structured execution and experiment logging to files and console. **Essential.**

---

## 5. Library Purpose and Priority

*(Consolidated in Section 10: Technology Decision Table below.)*

---

## 6. Proposed Software Versions

All installed versions below are **verified from Phase 01.2** (`PHASE_01_2_ENVIRONMENT_INSPECTION.md`). Uninstalled packages are marked `NEEDS VERIFICATION` and will have exact compatible versions resolved during **Phase 01.4** installation.

| Package | Observed on System (Phase 01.2) | Proposed Plan for `.venv` | Verification Status |
| :--- | :--- | :--- | :--- |
| **Python** | `3.14.6` | `3.14.6` (64-bit) | `APPROVED` (subject to 01.4 wheel check) |
| **pip** | `26.1.2` | `>=26.1.2` | `APPROVED` |
| **numpy** | `2.5.3` | `2.5.3` (or compatible `2.x`) | `APPROVED` |
| **pandas** | `3.0.5` | `3.0.5` (or compatible `3.x`) | `APPROVED` |
| **matplotlib** | `3.11.2` | `3.11.2` | `APPROVED` |
| **seaborn** | `0.13.2` | `0.13.2` | `APPROVED` |
| **scikit-learn** | `1.9.1` | `1.9.1` | `APPROVED` |
| **opencv-python** | `5.0.0` | `5.0.0` | `APPROVED` |
| **Pillow** | `12.3.0` | `12.3.0` | `APPROVED` |
| **joblib** | `1.6.0` | `1.6.0` | `APPROVED` |
| **tqdm** | `4.70.1` | `4.70.1` | `APPROVED` |
| **jupyter** | Installed (`unknown`) | Installed + `ipykernel` | `APPROVED` |
| **scikit-image** | Not Installed | Stable release compatible with Python `3.14.6` & `numpy 2.5.3` | `NEEDS VERIFICATION` |
| **datasets** | Not Installed | Stable release compatible with Python `3.14.6` | `NEEDS VERIFICATION` |
| **huggingface_hub** | Not Installed | Stable release compatible with `datasets` | `NEEDS VERIFICATION` |
| **jupyterlab** | Not Installed | Not required (Jupyter Notebook sufficient) | `NOT REQUIRED` |

---

## 7. Version Compatibility Assessment

1. **Verified Compatible Core:** `numpy 2.5.3`, `pandas 3.0.5`, `scikit-learn 1.9.1`, `opencv-python 5.0.0`, `Pillow 12.3.0`, `matplotlib 3.11.2`, `seaborn 0.13.2`, `joblib 1.6.0`, and `tqdm 4.70.1` are already installed and import cleanly together on `Python 3.14.6`.
2. **Pending Compatibility Checks (Phase 01.4):**
   - `scikit-image` wheel availability and `numpy 2.5.x` compatibility on Python `3.14.6`.
   - `datasets` (and its `pyarrow` dependency) wheel availability on Python `3.14.6` Windows AMD64.
   - **Contingency:** If `scikit-image` or `datasets`/`pyarrow` lacks Python 3.14 wheels, we will either install Python 3.11/3.12 for `.venv` or use `huggingface_hub` direct archive download + verified compatible wheels (documented before any change).

---

## 8. Project Architecture

Modular 13-component pipeline mapped to `src/`:

1. **Dataset Loading (`src/data_loading.py`):** Download/verify Hugging Face splits (`train`, `valid`, `test`), index file paths & class labels, and yield batches without loading all images into RAM.
2. **Image Preprocessing (`src/preprocessing.py`):** Validate readability, resize to uniform target dimensions, convert RGB/HSV/Grayscale, and apply normalization.
3. **Feature Extraction (`src/feature_extraction.py`):** Extract RGB histograms, HSV histograms, GLCM texture (contrast, homogeneity, energy, correlation), and HOG features per batch.
4. **Feature Combination (`src/feature_extraction.py` / `features/`):** Concatenate feature groups into aligned `float32` matrices with class labels and cache to disk.
5. **Feature Analysis (`notebooks/` + `src/feature_selection.py`):** Compute descriptive stats, variance, and correlations on training features.
6. **Feature Selection (`src/feature_selection.py`):** Fit RF Feature Importance, `SelectFromModel`, and Mutual Information strictly on training data; save selected indices/pipeline.
7. **Dataset Preparation (`src/data_loading.py` / `src/feature_selection.py`):** Encode labels (`LabelEncoder` fit on `train`), verify zero NaNs/Infs, and align final `X_train`, `X_val`, `X_test`.
8. **Baseline Random Forest Training (`src/model_training.py`):** Train baseline `RandomForestClassifier`, log training time, save `models/baseline_rf.pkl`.
9. **Hyperparameter Optimization (`src/optimization.py`):** Run controlled `RandomizedSearchCV` / `GridSearchCV` using training CV / validation; save search results & best params.
10. **Optimized Random Forest Training (`src/model_training.py`):** Train optimized `RandomForestClassifier` on optimized features + best hyperparameters; save `models/optimized_rf.pkl`.
11. **Model Evaluation (`src/evaluation.py`):** Compute Accuracy, Macro/Weighted Precision, Recall, F1, Confusion Matrix, and timings on `valid` and (finally) `test`.
12. **Result Visualization (`src/evaluation.py`):** Generate confusion matrix heatmaps, per-class metric charts, feature importance plots, and Baseline vs. Optimized comparison figures (`results/`).
13. **Documentation & Experiment Logging (`documentation/`):** Record every run, config, seed, and verified metric in `EXPERIMENT_LOG.md`, `IMPLEMENTATION_LOG.md`, and `PROJECT_MASTER_REGISTER.md`.

---

## 9. Data Flow

```text
Hugging Face Repo ──► dataset/{train,valid,test}/
                           │
                     [Batch Loader]
                           │
                     [Preprocessing: Resize + RGB/HSV/Gray]
                           │
                     [Feature Extraction: Color + GLCM + HOG] ──► features/*.npy (float32 cache)
                           │
                     [Fit Scaler & Feature Selector on TRAIN ONLY] ──► models/preprocessing_pipeline.pkl
                           │
            ┌──────────────┴──────────────┐
            ▼                             ▼
   [Baseline RF]                 [Tuning (CV/Valid) → Optimized RF]
   models/baseline_rf.pkl        models/optimized_rf.pkl
            │                             │
            └──────────────┬──────────────┘
                           ▼
             [Identical Test Set Evaluation]
                           │
                           ▼
        results/{metrics,confusion_matrices,graphs,comparison}/
```

---

## 10. Reproducibility Standards

1. **Fixed Random Seed:** Global `RANDOM_STATE = 42` across `numpy`, `RandomForestClassifier`, `RandomizedSearchCV`, and data sampling.
2. **Environment Pinning:** Export exact installed versions to `requirements.txt` after Phase 01.4 verification.
3. **Strict Split Isolation:** `train`, `valid`, and `test` never mixed; scalers, `LabelEncoder`, and feature selectors fitted **only on `train`**.
4. **Test Set Lock:** `test` remains untouched until final evaluation of Baseline (Phase 19) and Optimized (Phase 26) models.
5. **Config & Artifact Persistence:** Save preprocessing/selection pipeline (`models/preprocessing_pipeline.pkl`), models (`baseline_rf.pkl`, `optimized_rf.pkl`), and JSON/CSV configs + metrics.

---

## 11. Computational Efficiency Strategy

Tailored directly to Phase 01.2 hardware findings (`16` logical CPU cores, `15.11 GB` total RAM, **`3.78 GB` free RAM at inspection**, `183.72 GB` free on `F:\`, no GPU):

1. **Batch Processing:** Process images in fixed batches (e.g., 256–512 images) so raw image arrays never accumulate in RAM.
2. **`float32` Feature Matrices:** Store extracted features in `np.float32` (halves memory vs. `float64`: e.g., `123,588 × 1,000` `float32` ≈ `494 MB`).
3. **Disk Caching (`features/`):** Save extracted Color, GLCM, and HOG matrices separately per split (`.npy`/`.npz`) so expensive extraction runs only once.
4. **Controlled Parallelism:** Cap `n_jobs` (e.g., `4`–`8` instead of `-1`) during GLCM/HOG extraction and `RandomizedSearchCV` to avoid exceeding `3.78 GB` free RAM.
5. **Controlled Search Strategy:** Prefer `RandomizedSearchCV` (or staged `GridSearchCV` on a stratified training subset if needed) over exhaustive full-grid search across 86k×94 classes.
6. **Memory Hygiene:** Explicitly `del` temporary arrays and call `gc.collect()` between splits/stages; recommend closing heavy background apps before training.

---

## 12. Technical Decisions and Justifications

### Technology Decision Table

| Component | Selected Technology | Purpose | Version | Priority | Justification | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Language** | Python | Core development | `3.14.6` (64-bit) | Essential | Installed on host; ML/CV standard | `APPROVED` |
| **Virtual Env** | `venv` | Dependency isolation | Stdlib (`3.14.6`) | Essential | Built-in, zero extra install | `APPROVED` |
| **IDE / Notebooks** | Antigravity + VS Code + Jupyter | Code & interactive EDA | VS Code `1.148.0`, `jupyter` | Essential | Already available on host | `APPROVED` |
| **JupyterLab** | JupyterLab | Alt. notebook UI | — | Optional | Jupyter Notebook already installed | `NOT REQUIRED` |
| **Version Control** | Git | Source & doc tracking | `2.55.0.windows.2` | Essential | Repo already initialized | `APPROVED` |
| **Arrays / Tables** | NumPy, Pandas | Matrices & reports | `2.5.3`, `3.0.5` | Essential | Installed & importable | `APPROVED` |
| **Image I/O & Color** | OpenCV, Pillow | Resize, RGB/HSV, verify | `5.0.0`, `12.3.0` | Essential | Installed & importable | `APPROVED` |
| **Texture & Shape** | scikit-image | GLCM & HOG | TBD (Py3.14 compat) | Essential | Standard GLCM/HOG APIs | `NEEDS VERIFICATION` |
| **ML & Tuning** | Scikit-learn | RF, selection, CV, metrics | `1.9.1` | Essential | Installed & importable; core RF engine | `APPROVED` |
| **Visualization** | Matplotlib, Seaborn | Charts & heatmaps | `3.11.2`, `0.13.2` | Essential | Installed & importable | `APPROVED` |
| **Dataset Access** | `datasets`, `huggingface_hub` | HF dataset download | TBD (Py3.14 compat) | Essential | Required for HF dataset repo | `NEEDS VERIFICATION` |
| **Utilities** | Joblib, tqdm, pathlib, logging | Save models, progress, logs | `1.6.0`, `4.70.1`, stdlib | Essential | Installed / stdlib | `APPROVED` |

---

## 13. Unresolved Compatibility Questions

1. Does `scikit-image` have a prebuilt Windows AMD64 wheel compatible with `Python 3.14.6` and `numpy 2.5.3`?
2. Do `datasets` and `pyarrow` have prebuilt Windows AMD64 wheels for `Python 3.14.6`, or should `huggingface_hub` direct download be used as fallback?
3. Will `ipykernel` install cleanly into `.venv` under `Python 3.14.6`?

*(All three will be resolved in **Phase 01.4** before any project code is run.)*

---

## 14. Final Technology Stack Recommendation

Adopt **Python 3.14.6 (64-bit)** inside a dedicated project **`.venv`**, using **Antigravity / VS Code + Jupyter**, **Git**, and the approved core stack (**NumPy 2.5.3, Pandas 3.0.5, OpenCV 5.0.0, Pillow 12.3.0, Scikit-learn 1.9.1, Matplotlib 3.11.2, Seaborn 0.13.2, Joblib 1.6.0, tqdm 4.70.1**), plus **`scikit-image`**, **`datasets`**, and **`huggingface_hub`** pending wheel verification in **Phase 01.4**.
