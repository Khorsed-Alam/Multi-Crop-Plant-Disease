# PHASE 01.4: PROJECT DIRECTORY STRUCTURE AND FILE ORGANIZATION

**Project Title:** Multi-Crop Plant Disease Classification Using Optimized Random Forest  
**Phase:** Phase 01 — Project Environment Setup  
**Sub-Phase:** 01.4 — Design the Project Directory Structure and File Organization  
**Date:** 2026-12-01  
**Status:** `IN PROGRESS` (Awaiting User Review & Approval)

---

## 1. Project Information

| Attribute | Value | Reference |
| :--- | :--- | :--- |
| **Project Title** | Multi-Crop Plant Disease Classification Using Optimized Random Forest | `PHASE_01_1_PROJECT_REQUIREMENTS.md` |
| **Workspace Root** | `F:\Multi-Crop-Plant-Disease` (183.72 GB free) | `PHASE_01_2_ENVIRONMENT_INSPECTION.md` |
| **Technology Stack** | Python 3.14.6 (`.venv`), OpenCV, Pillow, scikit-image, Scikit-learn, HF `datasets` | `PHASE_01_3_TECHNOLOGY_STACK.md` |

---

## 2. Directory Structure Overview

The project structure adapts the standard 30-phase ML research layout to the existing `F:\Multi-Crop-Plant-Disease` Git repository, preserving the already-established `documentation/Phase/` subfolder for per-sub-phase deliverables while separating **raw/split data**, **modular `src/` code**, **cached `float32` feature matrices**, **serialized models/pipelines**, **experimental logs**, and **evaluation outputs**.

---

## 3. Complete Directory Tree

```text
F:\Multi-Crop-Plant-Disease\
│
├── .venv\                                  # Local Python virtual environment (gitignored)
│
├── dataset\                                # Raw & split image data (gitignored)
│   ├── raw\                                # Original downloaded archives / HF cache
│   ├── train\                              # Training split (class subdirectories)
│   ├── valid\                              # Validation split (class subdirectories)
│   └── test\                               # Held-out test split (class subdirectories)
│
├── notebooks\                              # Interactive EDA & phase verification notebooks
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_image_preprocessing.ipynb
│   ├── 03_feature_extraction.ipynb
│   ├── 04_feature_analysis.ipynb
│   ├── 05_feature_selection.ipynb
│   ├── 06_baseline_random_forest.ipynb
│   ├── 07_hyperparameter_optimization.ipynb
│   ├── 08_optimized_random_forest.ipynb
│   └── 09_final_evaluation.ipynb
│
├── src\                                    # Modular production Python package
│   ├── __init__.py
│   ├── data_loading.py
│   ├── preprocessing.py
│   ├── feature_extraction.py
│   ├── feature_analysis.py
│   ├── feature_selection.py
│   ├── dataset_preparation.py
│   ├── model_training.py
│   ├── optimization.py
│   ├── evaluation.py
│   ├── visualization.py
│   └── utils.py
│
├── features\                               # Cached float32 feature matrices (gitignored)
│   ├── extracted\                          # Color, GLCM, HOG & combined matrices per split
│   ├── selected\                           # Post-selection feature matrices per split
│   └── metadata\                           # Feature names, shapes, label maps, stats
│
├── models\                                 # Trained models & fitted pipelines (gitignored)
│   ├── baseline\                           # baseline_random_forest.joblib
│   ├── optimized\                          # optimized_random_forest.joblib
│   └── preprocessing\                      # scaler, label_encoder, feature_selector, full pipeline
│
├── results\                                # Evaluation outputs & publication figures
│   ├── metrics\                            # Classification reports, JSON/CSV metric summaries
│   ├── graphs\                             # Distributions, feature importance, timing plots
│   ├── confusion_matrices\                 # Raw & normalized confusion matrix plots/CSVs
│   ├── feature_importance\                 # Ranked feature importance tables & charts
│   ├── comparisons\                        # Baseline vs. Optimized tables & charts
│   └── misclassified_samples\              # Error analysis tables & sample montages
│
├── experiments\                            # Reproducible run tracking
│   ├── configurations\                     # Saved per-run parameter snapshots
│   ├── logs\                               # Execution & search logs (gitignored)
│   └── checkpoints\                        # Intermediate tuning/extraction checkpoints (gitignored)
│
├── tests\                                  # Automated verification & leakage tests
│   ├── test_data_loading.py
│   ├── test_preprocessing.py
│   ├── test_feature_extraction.py
│   ├── test_feature_selection.py
│   └── test_model_pipeline.py
│
├── documentation\                          # Academic & project management documentation
│   ├── Phase\                              # Sub-phase reports (PHASE_01_1_...md, etc.)
│   ├── PROJECT_MASTER_REGISTER.md
│   ├── PROJECT_PROGRESS_REPORT.md
│   ├── PROJECT_AUDIT_REPORT.md
│   ├── Project_Prompt.md
│   ├── DATASET_ANALYSIS.md
│   ├── METHODOLOGY.md
│   ├── IMPLEMENTATION_LOG.md
│   ├── EXPERIMENT_LOG.md
│   ├── RESULTS_ANALYSIS.md
│   ├── TECHNICAL_DECISIONS.md
│   ├── KNOWN_ISSUES.md
│   └── FINAL_REPORT.md
│
├── configs\                                # Central YAML/JSON configuration files
│   ├── project_config.yaml
│   ├── preprocessing_config.yaml
│   └── model_config.yaml
│
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

---

## 4. Main Directory Explanations

| Directory | Purpose | Belonging Files | Phases Used | Outputs Stored | Version Controlled? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `dataset/` | Immutable image storage | Raw archives, `train/`, `valid/`, `test/` class folders | 02–08 | Verified split images | **No** (too large; tracked via docs) |
| `notebooks/` | Interactive exploration & visual walkthroughs | `01_*.ipynb` – `09_*.ipynb` | 01, 03–28, 30 | EDA & visual cell outputs | **Yes** (strip heavy outputs if needed) |
| `src/` | Clean, reusable, testable Python modules | `*.py` pipeline modules | 06–28, 30 | Modular codebase | **Yes** |
| `features/` | Cached `float32` feature arrays & metadata | `.npy`/`.npz`, `.json`/`.csv` | 09–15, 17–26 | Extracted & selected matrices | **No** (binary cache; `metadata/*.json` optional) |
| `models/` | Serialized `.joblib` models & preprocessors | `.joblib` artifacts, model cards | 12, 14, 17–26, 30 | Fitted scalers, selectors, RF models | **No** (large binaries; tracked via logs) |
| `results/` | Quantitative & visual evaluation artifacts | `.csv`, `.json`, `.png` | 04–05, 13, 18–20, 25–28 | Metrics, CMs, plots, comparisons | **Yes** (metrics/charts; exclude huge raw dumps) |
| `experiments/` | Run configs, logs, and checkpoints | `.json`, `.log`, `.joblib` | 17–26 | Hyperparameter search & run logs | **Configs: Yes**; **Logs/Checkpoints: No** |
| `tests/` | Unit & integrity tests (shapes, no leakage) | `test_*.py` | 06–26 | Pass/fail verification | **Yes** |
| `documentation/` | Project management & 8-chapter academic docs | `*.md` | 01–30 | Registers, logs, `FINAL_REPORT.md` | **Yes** |
| `configs/` | Central reproducible parameters & seeds | `*.yaml` | 01, 07–26 | Global seeds, bins, RF params | **Yes** |

---

## 5. Dataset Organization

- **`dataset/raw/`:** Stores untouched original downloads or Hugging Face dataset cache. Never modified after download.
- **`dataset/train/`, `dataset/valid/`, `dataset/test/`:** Preserves the exact original split boundaries. Each contains 1 subfolder per class (e.g., `dataset/train/<class_name>/*.jpg`).
- **Immutability & Leakage Rules:**
  1. Never edit, overwrite, or move images between `train`, `valid`, and `test`.
  2. Never save resized/processed copies back into `dataset/`; resizing and color conversions happen in-memory per batch (or, if temporary cache is ever needed, outside `dataset/`).
  3. Store verified class lists, image counts, and split checksums/manifests in `features/metadata/` and `documentation/DATASET_ANALYSIS.md`.

---

## 6. Source Code Organization

- **`src/`** separates concerns cleanly so notebooks and `main.py` call tested functions rather than duplicating logic:
  - `data_loading.py`: HF download, directory indexing, batch generators.
  - `preprocessing.py`: Image validation, resizing, RGB/HSV/Grayscale conversion, normalization.
  - `feature_extraction.py`: Color histograms, GLCM, HOG, batch extraction + disk caching.
  - `feature_analysis.py`: Descriptive statistics, variance, correlation & redundancy checks.
  - `feature_selection.py`: RF Importance, `SelectFromModel`, Mutual Information (train-only fit).
  - `dataset_preparation.py`: Label encoding, NaN/Inf checks, final train/valid/test matrix assembly.
  - `model_training.py`: Baseline & Optimized `RandomForestClassifier` training & timing.
  - `optimization.py`: `RandomizedSearchCV` / `GridSearchCV` experiment runner.
  - `evaluation.py`: Accuracy, Macro/Weighted Precision/Recall/F1, confusion matrices, comparisons.
  - `visualization.py`: All matplotlib/seaborn plotting helpers.
  - `utils.py`: Seed setting (`RANDOM_STATE = 42`), logging, memory/disk helpers, config loader.
- **`main.py`:** CLI entry point to orchestrate stages reproducibly.

---

## 7. Feature Storage Organization

- **`features/extracted/`:** Stores split-separated `float32` `.npy` matrices (e.g., `train_color_features.npy`, `train_glcm_features.npy`, `train_hog_features.npy`, `train_combined_features.npy`, plus `valid_*` and `test_*`).
- **`features/selected/`:** Stores post-selection matrices (`train_selected_features.npy`, `valid_selected_features.npy`, `test_selected_features.npy`).
- **`features/metadata/`:** Stores `feature_names.json`, `selected_feature_indices.npy`, `class_mapping.json`, `label_encoder.joblib`, and `feature_extraction_config.json` so every feature column is traceable.

---

## 8. Model Storage Organization

- **`models/baseline/`:** `baseline_random_forest.joblib` + `baseline_model_config.json`.
- **`models/optimized/`:** `optimized_random_forest.joblib` + `optimized_model_config.json`.
- **`models/preprocessing/`:** `scaler.joblib` (if applied), `feature_selector.joblib`, `label_encoder.joblib`, and `preprocessing_pipeline.joblib` containing exact preprocessing & feature parameters used at training time.

---

## 9. Results Organization

- **`results/metrics/`:** `baseline_validation_metrics.json`, `baseline_test_metrics.json`, `optimized_validation_metrics.json`, `optimized_test_metrics.json`, plus per-class CSV classification reports.
- **`results/confusion_matrices/`:** `confusion_matrix_baseline.png`, `confusion_matrix_optimized.png`, and raw `.csv` matrices.
- **`results/graphs/`:** Class distribution plots, image dimension plots, training/prediction time charts.
- **`results/feature_importance/`:** `feature_importance_baseline.png`, `feature_importance_optimized.png`, and ranked CSVs.
- **`results/comparisons/`:** `baseline_vs_optimized_comparison.csv` and comparative bar charts.
- **`results/misclassified_samples/`:** Top confused class pairs and sample error tables.

---

## 10. Experiment Organization

- **`experiments/configurations/`:** Numbered JSON snapshots (e.g., `experiment_001.json`) recording random seed, feature set, hyperparameters, and dataset manifest.
- **`experiments/logs/`:** Timestamped `.log` files from batch extraction, training, and CV runs.
- **`experiments/checkpoints/`:** Partial batch extraction or CV search checkpoints to allow safe resume on `15.11 GB` RAM.

---

## 11. Documentation Organization

- **`documentation/`** holds permanent project management and academic files (`PROJECT_MASTER_REGISTER.md`, `PROJECT_PROGRESS_REPORT.md`, `PROJECT_AUDIT_REPORT.md`, `DATASET_ANALYSIS.md`, `METHODOLOGY.md`, `IMPLEMENTATION_LOG.md`, `EXPERIMENT_LOG.md`, `RESULTS_ANALYSIS.md`, `TECHNICAL_DECISIONS.md`, `KNOWN_ISSUES.md`, `FINAL_REPORT.md`).
- **`documentation/Phase/`** holds detailed sub-phase reports (`PHASE_01_1_PROJECT_REQUIREMENTS.md`, `PHASE_01_2_ENVIRONMENT_INSPECTION.md`, `PHASE_01_3_TECHNOLOGY_STACK.md`, `PHASE_01_4_DIRECTORY_STRUCTURE.md`, etc.).
- Every completed sub-phase records objective, actions, files, verification evidence, results, issues, decisions, and next step.

---

## 12. File Naming Conventions

All project files use **lowercase `snake_case`** with descriptive, unambiguous names (never `final2.py`, `new_model.py`, or `test_latest.ipynb`):

| Artifact Type | Naming Pattern | Examples |
| :--- | :--- | :--- |
| **Python Modules** | `<module_purpose>.py` | `feature_extraction.py`, `model_training.py` |
| **Notebooks** | `<2-digit_order>_<topic>.ipynb` | `01_dataset_exploration.ipynb`, `06_baseline_random_forest.ipynb` |
| **Unit Tests** | `test_<module>.py` | `test_feature_extraction.py`, `test_model_pipeline.py` |
| **Configs** | `<scope>_config.yaml` | `project_config.yaml`, `preprocessing_config.yaml` |
| **Feature Matrices** | `<split>_<feature_group>_features.npy` | `train_combined_features.npy`, `test_selected_features.npy` |
| **Models** | `<variant>_random_forest.joblib` | `baseline_random_forest.joblib`, `optimized_random_forest.joblib` |
| **Metrics / Reports** | `<variant>_<split>_metrics.{json,csv}` | `baseline_test_metrics.json`, `optimized_test_report.csv` |
| **Figures** | `<chart_type>_<variant>.png` | `feature_importance.png`, `confusion_matrix_optimized.png` |
| **Experiment Logs** | `experiment_<3-digit_id>.json` | `experiment_001.json`, `experiment_002.json` |
| **Phase Docs** | `PHASE_<2-digit>_<subphase>_<TOPIC>.md` | `PHASE_01_4_DIRECTORY_STRUCTURE.md` |

---

## 13. Git and .gitignore Strategy

- **Committed to Git:** `src/`, `tests/`, `configs/`, `documentation/`, `notebooks/` (lightweight/cleaned), `results/` (summary CSVs/JSONs/PNGs), `experiments/configurations/`, `requirements.txt`, `README.md`, `main.py`, `.gitignore`.
- **Ignored via `.gitignore`:**
  - Python caches: `__pycache__/`, `*.py[cod]`, `*.egg-info/`, `.pytest_cache/`
  - Virtual environments: `.venv/`, `venv/`, `env/`
  - Notebook checkpoints: `.ipynb_checkpoints/`
  - Large data & caches: `dataset/`, `features/extracted/`, `features/selected/`
  - Large binaries: `models/**/*.joblib`, `models/**/*.pkl`
  - Runtime logs & temp files: `experiments/logs/`, `experiments/checkpoints/`, `*.log`, `*.tmp`, `.DS_Store`, `Thumbs.db`
  - Local secrets/env: `.env`, `.hf_token`

---

## 14. Storage and Backup Recommendations

1. Keep `dataset/` and `features/` exclusively on `F:\Multi-Crop-Plant-Disease` (`183.72 GB` free) rather than `C:\`.
2. Store `float32` matrices to halve disk/RAM usage.
3. Back up `models/`, `experiments/configurations/`, `results/`, and `documentation/` externally (cloud/external drive) at major milestones (after Phase 15, Phase 20, Phase 26, Phase 29).

---

## 15. Phase-to-Directory Mapping

| Project Phase | Main Activity | Required Directory | Expected Files |
| :--- | :--- | :--- | :--- |
| **Phase 01** | Environment setup, requirements, stack, structure | `documentation/`, `configs/`, `.venv/` | `PHASE_01_*.md`, `requirements.txt`, `README.md` |
| **Phase 02** | Dataset collection & HF download | `dataset/`, `src/`, `documentation/` | `dataset/{raw,train,valid,test}/`, `data_loading.py` |
| **Phase 03** | Dataset structure & class count analysis | `dataset/`, `notebooks/`, `documentation/` | `01_dataset_exploration.ipynb`, `DATASET_ANALYSIS.md` |
| **Phase 04** | Dataset visualization | `notebooks/`, `results/graphs/` | `class_distribution.png`, `sample_crops.png` |
| **Phase 05** | Dataset quality & duplicate/leakage inspection | `src/`, `results/metrics/`, `documentation/` | `quality_report.json`, `DATASET_ANALYSIS.md` |
| **Phase 06** | Image loading pipeline | `src/`, `tests/` | `data_loading.py`, `test_data_loading.py` |
| **Phase 07** | Image resizing | `src/`, `configs/`, `notebooks/` | `preprocessing.py`, `preprocessing_config.yaml`, `02_image_preprocessing.ipynb` |
| **Phase 08** | Color processing & normalization | `src/`, `configs/`, `models/preprocessing/` | `preprocessing.py`, `preprocessing_config.yaml` |
| **Phase 09** | Color histogram feature extraction | `src/`, `features/extracted/`, `notebooks/` | `feature_extraction.py`, `*_color_features.npy`, `03_feature_extraction.ipynb` |
| **Phase 10** | GLCM texture & HOG shape extraction | `src/`, `features/extracted/` | `feature_extraction.py`, `*_glcm_features.npy`, `*_hog_features.npy` |
| **Phase 11** | Feature combination & matrix caching | `src/`, `features/extracted/`, `features/metadata/` | `*_combined_features.npy`, `feature_names.json` |
| **Phase 12** | Feature scaling & transformation (train-only fit) | `src/`, `models/preprocessing/` | `preprocessing.py`, `scaler.joblib` |
| **Phase 13** | Feature analysis (stats, correlations, variance) | `src/`, `notebooks/`, `results/graphs/` | `feature_analysis.py`, `04_feature_analysis.ipynb` |
| **Phase 14** | Feature selection (RF Imp, SelectFromModel, MI) | `src/`, `features/selected/`, `models/preprocessing/` | `feature_selection.py`, `feature_selector.joblib`, `05_feature_selection.ipynb` |
| **Phase 15** | Final ML dataset preparation & label encoding | `src/`, `features/selected/`, `features/metadata/` | `dataset_preparation.py`, `label_encoder.joblib`, `class_mapping.json` |
| **Phase 16** | Random Forest theory & baseline design | `configs/`, `documentation/` | `model_config.yaml`, `METHODOLOGY.md` |
| **Phase 17** | Baseline Random Forest training | `src/`, `models/baseline/`, `experiments/` | `model_training.py`, `baseline_random_forest.joblib`, `experiment_001.json` |
| **Phase 18** | Baseline model validation | `src/`, `results/metrics/`, `notebooks/` | `evaluation.py`, `baseline_validation_metrics.json`, `06_baseline_random_forest.ipynb` |
| **Phase 19** | Baseline model testing | `src/`, `results/metrics/` | `evaluation.py`, `baseline_test_metrics.json`, `baseline_test_report.csv` |
| **Phase 20** | Baseline result visualization | `src/`, `results/{confusion_matrices,graphs,feature_importance}/` | `visualization.py`, `confusion_matrix_baseline.png`, `feature_importance_baseline.png` |
| **Phase 21** | Optimization strategy design | `configs/`, `documentation/` | `model_config.yaml`, `EXPERIMENT_LOG.md` |
| **Phase 22** | Hyperparameter tuning (Grid/RandomizedSearchCV) | `src/`, `experiments/`, `notebooks/` | `optimization.py`, `07_hyperparameter_optimization.ipynb`, search results JSON |
| **Phase 23** | Feature optimization & subset selection | `src/`, `features/selected/`, `models/preprocessing/` | `feature_selection.py`, updated `feature_selector.joblib` |
| **Phase 24** | Optimized Random Forest training | `src/`, `models/optimized/`, `experiments/` | `model_training.py`, `optimized_random_forest.joblib`, `08_optimized_random_forest.ipynb` |
| **Phase 25** | Optimized model validation | `src/`, `results/metrics/` | `evaluation.py`, `optimized_validation_metrics.json` |
| **Phase 26** | Optimized model testing | `src/`, `results/metrics/` | `evaluation.py`, `optimized_test_metrics.json`, `optimized_test_report.csv` |
| **Phase 27** | Baseline vs. Optimized comparison | `src/`, `results/comparisons/` | `evaluation.py`, `baseline_vs_optimized_comparison.csv` |
| **Phase 28** | Result analysis & visualization | `src/`, `notebooks/`, `results/{comparisons,confusion_matrices,misclassified_samples}/` | `09_final_evaluation.ipynb`, `confusion_matrix_optimized.png`, `RESULTS_ANALYSIS.md` |
| **Phase 29** | Final academic project documentation | `documentation/` | `FINAL_REPORT.md` (8 chapters, references, appendices) |
| **Phase 30** | Final presentation, packaging & optional demo | `src/`, `notebooks/`, `documentation/`, root | `main.py`, `README.md`, `requirements.txt`, presentation slides |

---

## 16. Final Structure Justification

This directory layout enforces **data immutability** (`dataset/`), **leakage-free reproducibility** (`configs/` + train-only `models/preprocessing/`), **compute/memory efficiency** (`features/` `float32` disk caching), **clean software engineering** (`src/` + `tests/`), and **academic auditability** (`documentation/` + `documentation/Phase/` + `results/`).
