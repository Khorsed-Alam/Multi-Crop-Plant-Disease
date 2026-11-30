# PHASE 01.1: PROJECT REQUIREMENTS SPECIFICATION

**Project Title:** Multi-Crop Plant Disease Classification Using Optimized Random Forest  
**Phase:** Phase 01 — Project Environment Setup  
**Sub-Phase:** 01.1 — Understand Project Requirements  
**Date:** 2026-12-01  
**Status:** `IN PROGRESS` (Awaiting User Review & Approval)

---

## 1. Project Information

| Attribute | Value | Verification Status |
| :--- | :--- | :--- |
| **Project Title** | Multi-Crop Plant Disease Classification Using Optimized Random Forest | `CONFIRMED` (`documentation/Project_Prompt.md`) |
| **Domain** | Machine Learning, Computer Vision, Digital Image Processing, Agricultural Technology, Multi-Class Classification | `CONFIRMED` (`documentation/Project_Prompt.md`) |
| **Dataset Name** | Bangladesh Multi-Crop Plant Disease Classification Dataset | `CONFIRMED` (`documentation/Project_Prompt.md`) |
| **Dataset URL** | `https://huggingface.co/datasets/Saon110/bd-crop-vegetable-plant-disease-dataset` | `UNVERIFIED` (Not yet accessed locally) |
| **Original Proposal PPTX** | Referenced as primary proposal source | `NOT AVAILABLE` (Not present in workspace `F:\Multi-Crop-Plant-Disease`) |
| **Workspace Directory** | `F:\Multi-Crop-Plant-Disease` | `CONFIRMED` |

---

## 2. Project Overview

- **Background and Motivation:** Agricultural productivity in Bangladesh and globally suffers significant losses from crop and vegetable diseases. Manual visual inspection by farmers or agronomists is slow, subjective, and difficult to scale across diverse crops. Automated computer vision and machine learning systems can provide rapid, consistent, and accessible disease screening.
- **Main Purpose:** Design, implement, optimize, and evaluate a reproducible multi-crop plant disease classification system using handcrafted visual features (color, texture, shape) and an **Optimized Random Forest** classifier.
- **Expected Outcome:** A complete, leak-free, end-to-end ML pipeline comparing a Baseline Random Forest against an Optimized Random Forest across 94 reported disease/healthy classes, supported by full academic documentation, reproducible artifacts, and a final presentation/demonstration.

---

## 3. Problem Statement

Given leaf/plant images spanning multiple crops and disease conditions, classify each image into its correct crop–disease or healthy category (reported as 94 classes). The core challenge is achieving strong multi-class discrimination using classical handcrafted image features and Random Forest—handling high dataset scale (reported 123,588 images), inter-class visual similarity, potential class imbalance, and high-dimensional feature spaces—without resorting to deep learning (CNN/ResNet/MobileNet) as the primary model.

---

## 4. Main Objective

> **Investigate and develop an Optimized Random Forest classifier for multi-crop plant disease classification using the Bangladesh Multi-Crop Plant Disease Dataset, improving classification performance through image preprocessing, handcrafted feature extraction, feature selection, and hyperparameter optimization.**

*(Preserved from `documentation/Project_Prompt.md`, Sections 1 & 2.)*

---

## 5. Specific Objectives

Preserved from `documentation/Project_Prompt.md` (Section 2, Objectives 1–12):

1. **OBJ-01:** Develop a multi-crop plant disease classification system.
2. **OBJ-02:** Use the Bangladesh Multi-Crop Plant Disease Dataset.
3. **OBJ-03:** Preprocess plant images and extract useful visual features.
4. **OBJ-04:** Develop a baseline Random Forest classifier.
5. **OBJ-05:** Apply appropriate feature selection techniques.
6. **OBJ-06:** Optimize Random Forest hyperparameters.
7. **OBJ-07:** Develop an optimized Random Forest classifier.
8. **OBJ-08:** Compare the baseline and optimized models.
9. **OBJ-09:** Evaluate using Accuracy, Precision, Recall, F1-score, and Confusion Matrix.
10. **OBJ-10:** Identify important visual features.
11. **OBJ-11:** Prepare complete academic project documentation.
12. **OBJ-12:** Prepare a final project presentation and demonstration.

---

## 6. Dataset Requirements

| Item | Reported Value (Project Materials) | Status |
| :--- | :--- | :--- |
| **Dataset Name** | Bangladesh Multi-Crop Plant Disease Classification Dataset | `CONFIRMED` (Reference) |
| **Source URL** | `https://huggingface.co/datasets/Saon110/bd-crop-vegetable-plant-disease-dataset` | `UNVERIFIED` (Access not yet tested) |
| **Total Images** | 123,588 | `UNVERIFIED` |
| **Disease / Healthy Classes** | 94 | `UNVERIFIED` |
| **Training Split** | 86,467 images (`dataset/train/`) | `UNVERIFIED` |
| **Validation Split** | 24,698 images (`dataset/valid/`) | `UNVERIFIED` |
| **Testing Split** | 12,423 images (`dataset/test/`) | `UNVERIFIED` |
| **Crop Count** | Proposal reports **13 crops**; dataset card lists **14 crop names** | `UNVERIFIED` (Known discrepancy) |
| **Image Formats & Dimensions** | Not documented in `Project_Prompt.md` | `UNVERIFIED` (To be inspected in Phases 03–05) |
| **Access & License Conditions** | Unknown until repository inspected in Phase 02 | `UNVERIFIED` |

---

## 7. Machine Learning Requirements

1. **Primary Algorithm:** `RandomForestClassifier` (Scikit-learn). Must **not** be replaced by CNN, ResNet, MobileNet, or other deep learning architectures.
2. **Data Split Discipline (Leakage Prevention):**
   - Keep `train`, `valid`, and `test` splits strictly separated.
   - Fit all learned transformations (scalers, feature selectors) on `train` data only.
   - Tune hyperparameters using `train` (cross-validation) and/or `valid` data only.
   - Reserve `test` data strictly for final evaluation.
3. **Reproducibility:** Fixed random seeds, saved configurations, and serialized pipelines (`joblib` / `.pkl`).
4. **Baseline vs. Optimized Comparison:** Both models must be evaluated on identical `test` samples with identical class mappings.

---

## 8. Image Processing Requirements

1. **Image Loading:** Batch-capable loading via Pillow / OpenCV (`src/data_loading.py`) with image–label verification.
2. **Image Resizing:** Analyze original dimensions first (Phase 07.1), select a uniform target dimension (Phase 07.2), and resize `train`, `valid`, and `test` consistently.
3. **Color Space Processing:** Standardize color format to **RGB**, explore **HSV** (for color histograms) and **Grayscale** (for GLCM/HOG), and apply suitable normalization (`src/preprocessing.py`).
4. **Quality Inspection:** Detect unreadable/corrupt images, verify formats, and inspect for exact or cross-split duplicates (Phase 05).

---

## 9. Feature Extraction Requirements

Handcrafted visual features (`src/feature_extraction.py`):
1. **Color Features:** RGB color histograms and HSV color histograms with justified bin counts and normalization (Phase 09).
2. **Texture Features:** Gray-Level Co-occurrence Matrix (GLCM) properties — **contrast**, **homogeneity**, **energy**, and **correlation** (Phase 10.1–10.5).
3. **Shape / Edge Features:** Histogram of Oriented Gradients (**HOG**) with controlled dimensionality (Phase 10.6–10.7).
4. **Feature Combination & Caching:** Concatenate feature groups, associate class labels, and cache matrices to disk (`features/`) using memory-efficient `float32` types (Phase 11).

---

## 10. Feature Selection Requirements

1. **Baseline Benchmark:** Establish performance on the full combined feature set (Phase 14.1).
2. **Candidate Methods (`src/feature_selection.py`):**
   - Random Forest Feature Importance
   - `SelectFromModel`
   - Mutual Information
3. **Leakage Rule:** Fit and select features using **training data only** (Phase 14.6).
4. **Persistence:** Save selected feature indices and selection pipeline (Phase 14.7).

---

## 11. Random Forest Requirements

1. **Baseline Model (`models/baseline_rf.pkl`):** Standard/default or minimally configured `RandomForestClassifier` trained on `train` features with recorded training duration (Phases 16–17).
2. **Interpretability:** Extract and visualize feature importances to identify key visual descriptors (OBJ-10).

---

## 12. Model Optimization Requirements

1. **Optimization Strategy (Phase 21):** Analyze baseline errors and weaknesses before tuning.
2. **Hyperparameters to Tune (Phase 22):** `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_features`.
3. **Search Methods:** `GridSearchCV` and/or `RandomizedSearchCV` with cross-validation on `train` (and validation comparison), balancing computational feasibility.
4. **Feature Optimization (Phase 23):** Compare original vs. selected feature subsets and finalize feature configuration.
5. **Optimized Model (`models/optimized_rf.pkl`):** Train with best parameters + optimized features, validate, and test (Phases 24–26).

---

## 13. Evaluation Requirements

### Explicitly Required Metrics (Proposal / Master Instruction)
- **Accuracy**
- **Precision** (Macro & Weighted)
- **Recall** (Macro & Weighted)
- **F1-score** (Macro & Weighted)
- **Confusion Matrix**
- **Baseline vs. Optimized Comparison** (metrics + training/prediction time)

### Additional Recommended Metrics / Analyses
- Per-class classification report (to expose minority/difficult classes across 94 categories)
- Top-N error / misclassification analysis (Phase 28.3–28.4)
- Feature group contribution breakdown (Color vs. GLCM vs. HOG)

---

## 14. Software and Hardware Requirements

### Software (Confirmed Required / Recommended Stack)
- **Language:** Python (currently `Python 3.14.6` detected on system; package wheel compatibility to be verified in Phase 01.4–01.5)
- **Core Libraries:** `numpy`, `pandas`, `matplotlib`, `seaborn`, `opencv-python`, `pillow`, `scikit-image`, `scikit-learn`, `datasets` (Hugging Face), `joblib`
- **Environment:** Jupyter Notebook / VS Code / Local Python virtual environment (to be selected in Phase 01.2)

### Hardware & Computational Resources
- **CPU:** Multi-core CPU (for parallel Random Forest `n_jobs` and feature extraction)
- **RAM:** Sufficient RAM for batch feature extraction and `float32` feature matrices (exact system RAM to be verified in Phase 01.6)
- **Storage:** Adequate free disk space on `F:` for raw dataset, cached feature matrices, models, and figures (exact free space to be verified in Phase 01.6)

*(No packages installed or hardware benchmarks run during Phase 01.1.)*

---

## 15. Expected Deliverables

### Confirmed Deliverables (Explicitly Required)
1. Organized modular source code (`src/data_loading.py`, `preprocessing.py`, `feature_extraction.py`, `feature_selection.py`, `model_training.py`, `optimization.py`, `evaluation.py`)
2. Reproducible preprocessing & feature selection pipeline (`models/preprocessing_pipeline.pkl`)
3. Verified dataset analysis & quality report (`documentation/DATASET_ANALYSIS.md`)
4. Cached extracted feature matrices (`features/`)
5. Trained Baseline Random Forest (`models/baseline_rf.pkl`) and Optimized Random Forest (`models/optimized_rf.pkl`)
6. Evaluation reports, classification reports, confusion matrices, feature importance plots, and Baseline vs. Optimized comparison (`results/`)
7. Complete 8-chapter academic report (`documentation/FINAL_REPORT.md`) and supporting logs
8. `requirements.txt` and `README.md`
9. Final presentation slides and demonstration/viva preparation

### Suggested / Optional Deliverables
- `tests/` unit test suite for pipeline verification
- Optional image-upload prediction interface (Phase 30.4)

---

## 16. Project Scope

### 1. In Scope
- Acquiring and auditing the Bangladesh Multi-Crop Plant Disease Dataset (`train`, `valid`, `test`).
- Image preprocessing (loading, resizing, RGB/HSV/Grayscale standardization).
- Handcrafted feature extraction (RGB/HSV histograms, GLCM, HOG).
- Leak-free feature scaling, analysis, and selection.
- Baseline Random Forest training, validation, and testing.
- Hyperparameter tuning and feature optimization for Optimized Random Forest.
- Quantitative and visual comparison of Baseline vs. Optimized models.
- Full 30-phase academic documentation and presentation slides.

### 2. Out of Scope
- Replacing Random Forest with CNN, ResNet, MobileNet, Vision Transformers, or other deep learning architectures as the main model.
- Collecting new field images outside the specified Hugging Face dataset.
- Production cloud deployment / mobile app engineering beyond an optional local demo interface (Phase 30.4).

### 3. Optional Enhancements
- Automated unit tests (`tests/`) for data/feature/model integrity.
- Lightweight local image-upload demo UI (Phase 30.4).
- Supplementary ablation notes (if explicitly approved later).

---

## 17. Constraints and Risks

| ID | Risk / Constraint | Category | Status | Mitigation Plan |
| :--- | :--- | :--- | :--- | :--- |
| RSK-01 | Original proposal PPTX missing from workspace | Documentation | `CONFIRMED` | Request PPTX from user or confirm `Project_Prompt.md` as authoritative baseline |
| RSK-02 | Crop count discrepancy (13 vs. 14 crops) | Dataset | `REQUIRING INVESTIGATION` | Verify directly from dataset class folders/metadata in Phase 03 |
| RSK-03 | High RAM/disk usage across 123,588 images & HOG features | Computational | `POTENTIAL` | Use batch processing, `float32`, disk caching, and controlled HOG cell/block sizes |
| RSK-04 | Slow GLCM extraction & CV search on 86,467 × 94 classes | Computational | `POTENTIAL` | Cache features once, use `RandomizedSearchCV` / staged tuning, parallel `n_jobs` |
| RSK-05 | Cross-split duplicates / data leakage | Methodology | `POTENTIAL` | Run exact & near-duplicate checks across splits in Phase 05; fit transforms on `train` only |
| RSK-06 | Class imbalance across 94 classes | Evaluation | `POTENTIAL` | Report Macro & Weighted Precision/Recall/F1 alongside Accuracy and per-class analysis |
| RSK-07 | Python 3.14.6 wheel compatibility for CV/ML libraries | Software | `REQUIRING INVESTIGATION` | Test package installation/wheels in Phase 01.4–01.5 |
| RSK-08 | Dataset access/auth or network requirements on Hugging Face | Dataset | `REQUIRING INVESTIGATION` | Inspect repo and access conditions in Phase 02.1–02.3 |

---

## 18. Assumptions Requiring Verification

1. **ASM-01:** `Saon110/bd-crop-vegetable-plant-disease-dataset` is accessible via Hugging Face `datasets` or direct download without gated restrictions (to verify in Phase 02).
2. **ASM-02:** The dataset actually contains `86,467` train, `24,698` valid, and `12,423` test images across `94` classes (to verify in Phase 03).
3. **ASM-03:** The crop count discrepancy (`13` vs. `14`) can be resolved by inspecting all 94 class names (to verify in Phase 03).
4. **ASM-04:** Available local RAM, CPU, and disk space on `F:` are sufficient for feature caching and Random Forest training (to verify in Phase 01.6).
5. **ASM-05:** All required ML/CV libraries install cleanly on `Python 3.14.6` (or a compatible Python environment can be selected in Phase 01.2–01.4).

---

## 19. Requirement Traceability Table

| Requirement ID | Requirement | Source | Category | Priority | Verification Method | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| REQ-001 | Develop multi-crop plant disease classification system | `Project_Prompt.md` (OBJ-01) | Functional | High | End-to-end pipeline test (Phase 26/30) | `CONFIRMED` |
| REQ-002 | Use Bangladesh Multi-Crop Plant Disease Dataset | `Project_Prompt.md` (OBJ-02) | Data | High | Hugging Face download & check (Phase 02) | `PARTIALLY CONFIRMED` |
| REQ-003 | Verify 123,588 images, 94 classes, and 13 vs. 14 crop count | `Project_Prompt.md` (Sec. 1/4) | Data | High | Directory & metadata count (Phase 03) | `UNVERIFIED` |
| REQ-004 | Original proposal PPTX alignment check | `Project_Prompt.md` (Sec. 1) | Documentation | Medium | Inspect uploaded `.pptx` file | `NOT AVAILABLE` |
| REQ-005 | Maintain strict `train`/`valid`/`test` split separation | `Project_Prompt.md` (Rule 8–9) | Methodology | High | Split & leakage audit (Phase 05, 12, 14) | `CONFIRMED` |
| REQ-006 | Preprocess images (resize, RGB, HSV, Grayscale) | `Project_Prompt.md` (OBJ-03) | Processing | High | Shape & color-space assertions (Phase 07–08) | `CONFIRMED` |
| REQ-007 | Extract RGB & HSV color histograms | `Project_Prompt.md` (Phase 09) | Features | High | Feature shape & range checks (Phase 09) | `CONFIRMED` |
| REQ-008 | Extract GLCM texture features (contrast, homogeneity, energy, correlation) | `Project_Prompt.md` (Phase 10) | Features | High | Feature shape & NaN checks (Phase 10) | `CONFIRMED` |
| REQ-009 | Extract HOG shape features with feasible dimensionality | `Project_Prompt.md` (Phase 10) | Features | High | Dimension & memory check (Phase 10–11) | `CONFIRMED` |
| REQ-010 | Apply feature selection on training data only (RF Importance, SelectFromModel, MI) | `Project_Prompt.md` (OBJ-05) | Features | High | Train-only fit verification (Phase 14) | `CONFIRMED` |
| REQ-011 | Train Baseline Random Forest classifier | `Project_Prompt.md` (OBJ-04) | Modeling | High | Model artifact & val/test run (Phase 17–19) | `CONFIRMED` |
| REQ-012 | Optimize Random Forest hyperparameters (`n_estimators`, `max_depth`, etc.) | `Project_Prompt.md` (OBJ-06) | Modeling | High | CV/Search logs & best params (Phase 22) | `CONFIRMED` |
| REQ-013 | Train Optimized Random Forest classifier | `Project_Prompt.md` (OBJ-07) | Modeling | High | Model artifact & val/test run (Phase 24–26) | `CONFIRMED` |
| REQ-014 | Evaluate with Accuracy, Precision, Recall, F1 (macro/weighted), Confusion Matrix | `Project_Prompt.md` (OBJ-09) | Evaluation | High | Saved metric JSON/CSV & plots (Phase 19–26) | `CONFIRMED` |
| REQ-015 | Compare Baseline vs. Optimized models on identical test set | `Project_Prompt.md` (OBJ-08) | Evaluation | High | Comparison table & charts (Phase 27–28) | `CONFIRMED` |
| REQ-016 | Identify important visual features | `Project_Prompt.md` (OBJ-10) | Analysis | Medium | Feature importance ranking & plots (Phase 20/28) | `CONFIRMED` |
| REQ-017 | Produce 8-chapter academic report & documentation | `Project_Prompt.md` (OBJ-11) | Documentation | High | `FINAL_REPORT.md` & logs (Phase 29) | `CONFIRMED` |
| REQ-018 | Prepare presentation slides & final demonstration | `Project_Prompt.md` (OBJ-12) | Delivery | Medium | Slide deck & demo test (Phase 30) | `CONFIRMED` |

**Traceability Coverage Summary:**
- Total Traceable Requirements: `18`
- `CONFIRMED`: `15` (`83.33%`)
- `PARTIALLY CONFIRMED`: `1` (`5.56%`)
- `UNVERIFIED`: `1` (`5.56%`)
- `NOT AVAILABLE`: `1` (`5.56%`)

---

## 20. Final Requirement Understanding Summary

The project requirements are clear, structured, and methodologically well-defined: we are building a **reproducible, leak-free, handcrafted-feature + Optimized Random Forest** classification pipeline for the **Bangladesh Multi-Crop Plant Disease Dataset**, benchmarking Baseline vs. Optimized Random Forest with full academic rigor. Before moving to **Phase 01.2 (Select Development Environment)**, the only open items are confirming whether the original proposal `.pptx` will be provided and proceeding to verify local hardware/software capabilities in subsequent Phase 01 sub-phases.
