# PROJECT MASTER REGISTER

> **Single Source of Truth** for the Multi-Crop Plant Disease Classification Using Optimized Random Forest project.
> Last Updated: 2026-12-01

---

## A. Project Identity

- **Project Title:** Multi-Crop Plant Disease Classification Using Optimized Random Forest
- **Project Domain:** Machine Learning, Computer Vision, Digital Image Processing, Agricultural Technology, Multi-Class Classification
- **Dataset:** Bangladesh Multi-Crop Plant Disease Classification Dataset
- **Hugging Face Dataset URL:** `https://huggingface.co/datasets/Saon110/bd-crop-vegetable-plant-disease-dataset`
- **Workspace Path:** `F:\Multi-Crop-Plant-Disease`
- **Primary Reference Proposal:** Original project proposal PPTX (referenced in instructions; **not yet present in workspace** — see Section O: Known Issues).

---

## B. Original Objectives

| ID | Objective | Status |
| :--- | :--- | :--- |
| OBJ-01 | Develop a multi-crop plant disease classification system | NOT STARTED |
| OBJ-02 | Use the Bangladesh Multi-Crop Plant Disease Dataset | NOT STARTED |
| OBJ-03 | Preprocess plant images and extract useful visual features | NOT STARTED |
| OBJ-04 | Develop a baseline Random Forest classifier | NOT STARTED |
| OBJ-05 | Apply appropriate feature selection techniques | NOT STARTED |
| OBJ-06 | Optimize Random Forest hyperparameters | NOT STARTED |
| OBJ-07 | Develop an optimized Random Forest classifier | NOT STARTED |
| OBJ-08 | Compare the baseline and optimized models | NOT STARTED |
| OBJ-09 | Evaluate using Accuracy, Precision, Recall, F1-score, and Confusion Matrix | NOT STARTED |
| OBJ-10 | Identify important visual features | NOT STARTED |
| OBJ-11 | Prepare complete academic project documentation | IN PROGRESS (Initial audit/register created) |
| OBJ-12 | Prepare a final project presentation and demonstration | NOT STARTED |

**Main Research Contribution:**
Investigate the performance of an optimized Random Forest classifier using image feature extraction, feature selection, and hyperparameter optimization. Random Forest must remain the main proposed model (not replaced by CNN, ResNet, MobileNet, or other deep learning architectures).

---

## C. Official 30-Phase Roadmap

All 30 phases (7 sub-phases each = 210 total sub-phases) are tracked below:

| Phase | Title | Status | Completed Sub-Phases |
| :--- | :--- | :--- | :--- |
| Phase 01 | Project Environment Setup | IN PROGRESS | 0 / 7 (1.1 In Progress) |
| Phase 02 | Dataset Collection | NOT STARTED | 0 / 7 |
| Phase 03 | Dataset Structure Analysis | NOT STARTED | 0 / 7 |
| Phase 04 | Dataset Visualization | NOT STARTED | 0 / 7 |
| Phase 05 | Dataset Quality Inspection | NOT STARTED | 0 / 7 |
| Phase 06 | Image Loading | NOT STARTED | 0 / 7 |
| Phase 07 | Image Resizing | NOT STARTED | 0 / 7 |
| Phase 08 | Image Color Processing and Normalization | NOT STARTED | 0 / 7 |
| Phase 09 | Color Feature Extraction | NOT STARTED | 0 / 7 |
| Phase 10 | Texture and Shape Feature Extraction | NOT STARTED | 0 / 7 |
| Phase 11 | Feature Combination | NOT STARTED | 0 / 7 |
| Phase 12 | Feature Scaling and Transformation | NOT STARTED | 0 / 7 |
| Phase 13 | Feature Analysis | NOT STARTED | 0 / 7 |
| Phase 14 | Feature Selection | NOT STARTED | 0 / 7 |
| Phase 15 | Final Machine Learning Dataset Preparation | NOT STARTED | 0 / 7 |
| Phase 16 | Random Forest Model Introduction | NOT STARTED | 0 / 7 |
| Phase 17 | Baseline Random Forest Training | NOT STARTED | 0 / 7 |
| Phase 18 | Baseline Model Validation | NOT STARTED | 0 / 7 |
| Phase 19 | Baseline Model Testing | NOT STARTED | 0 / 7 |
| Phase 20 | Baseline Result Visualization | NOT STARTED | 0 / 7 |
| Phase 21 | Optimization Strategy | NOT STARTED | 0 / 7 |
| Phase 22 | Hyperparameter Tuning | NOT STARTED | 0 / 7 |
| Phase 23 | Feature Optimization | NOT STARTED | 0 / 7 |
| Phase 24 | Optimized Random Forest Training | NOT STARTED | 0 / 7 |
| Phase 25 | Optimized Model Validation | NOT STARTED | 0 / 7 |
| Phase 26 | Optimized Model Testing | NOT STARTED | 0 / 7 |
| Phase 27 | Baseline vs Optimized Model Comparison | NOT STARTED | 0 / 7 |
| Phase 28 | Result Analysis and Visualization | NOT STARTED | 0 / 7 |
| Phase 29 | Final Project Documentation | NOT STARTED | 0 / 7 |
| Phase 30 | Final Presentation and Deployment | NOT STARTED | 0 / 7 |

---

## D. Sub-Phase Completion Register & Progress Metrics

- **Total Phases:** 30
- **Total Sub-Phases:** 210 (30 phases × 7 sub-phases)

### Status Counts
- **NOT STARTED:** 209
- **PLANNED:** 0
- **IN PROGRESS:** 1 (Sub-Phase 1.1)
- **IMPLEMENTED:** 0
- **VERIFIED:** 0
- **COMPLETED:** 0
- **BLOCKED:** 0
- **NEEDS REVIEW:** 0

### Progress Percentages
- **Overall Completion Percentage:** `(0 / 210) × 100 = 0.00%`
- **Implementation Progress:** `0.00%`
- **Verification Progress:** `0.00%`
- **Documentation Progress:** Initial audit & register files created (`PROJECT_MASTER_REGISTER.md`, `PROJECT_PROGRESS_REPORT.md`, `PROJECT_AUDIT_REPORT.md`); phase documentation `0 / 30` phases completed.
- **Research Objective Completion:** `0 / 12` fully completed (`OBJ-11` initiated via initial audit).

---

## E. Current Active Phase and Sub-Phase

- **Current Phase:** Phase 01: Project Environment Setup
- **Current Sub-Phase:** Sub-Phase 1.1 (*Understand project requirements*) — `IN PROGRESS`
- **Next Scheduled Sub-Phase:** Phase 01, Sub-Phase 1.2 (*Select development environment*) — awaiting user confirmation of 1.1

---

## F. Dataset Information

### Reported in Project Materials (Unverified Locally)
- **Total images:** 123,588
- **Disease/healthy classes:** 94
- **Training images:** 86,467
- **Validation images:** 24,698
- **Testing images:** 12,423
- **Crop count discrepancy:** Proposal states **13 crops**, while the detailed dataset card lists **14 crop names**. (Must be preserved and explicitly verified in Phase 03 rather than silently corrected.)

### Verified Locally
- **Status:** Not yet downloaded or accessed locally. All dataset statistics above remain **reported/unverified** until Phase 02 & Phase 03.

---

## G. Development Environment

- **Operating System:** Windows
- **Workspace:** `F:\Multi-Crop-Plant-Disease` (Git initialized, branch `main`, 1 commit `4ffc5d9 first commit`)
- **Python Detected:** `Python 3.14.6` (observed via `python --version`)
- **Virtual Environment & Libraries:** Not yet created or verified (scheduled for Phase 01).

---

## H. Feature Extraction Configuration

- **Status:** Not yet configured. Planned methods: Color Histograms (RGB/HSV), GLCM (contrast, homogeneity, energy, correlation), and HOG.

---

## I. Feature Selection Configuration

- **Status:** Not yet configured. Planned methods: Random Forest feature importance, `SelectFromModel`, Mutual Information (training data only).

---

## J. Baseline Model Configuration

- **Status:** Not yet configured.

---

## K. Optimized Model Configuration

- **Status:** Not yet configured.

---

## L. Experimental Results

- **Status:** No experiments executed yet.

---

## M. Generated Files and Artifact Inventory

| Path | Type | Status | Notes |
| :--- | :--- | :--- | :--- |
| `README.md` | Documentation | Empty (0 bytes) | Present in initial commit |
| `documentation/Project_Prompt.md` | Specification | Present (14,832 bytes) | Master Project Instruction saved in workspace |
| `documentation/PROJECT_MASTER_REGISTER.md` | Documentation | Created | Initialized during Initial Project Audit |
| `documentation/PROJECT_PROGRESS_REPORT.md` | Documentation | Created | Initialized during Initial Project Audit |
| `documentation/PROJECT_AUDIT_REPORT.md` | Documentation | Created | Initialized during Initial Project Audit |
| `documentation/IMPLEMENTATION_LOG.md` | Documentation | Created | Phase 01 Sub-Phase 1.1 logged |

---

## N. Methodology Changes

- None recorded.

---

## O. Known Issues

1. **Missing Proposal PPTX:** The uploaded original project proposal PPTX referenced in the project instructions is not present in `F:\Multi-Crop-Plant-Disease`.
2. **Crop Count Discrepancy:** Proposal reportedly states 13 crops while the dataset card lists 14 crop names; requires verification against actual dataset classes in Phase 03.
3. **Python 3.14.6 Compatibility Risk:** Python 3.14.6 is installed globally; third-party scientific/CV packages (`opencv-python`, `scikit-image`, `scikit-learn`, `datasets`) may require checking wheel availability or using a compatible Python version/virtual environment in Phase 01.

---

## P. Pending Tasks

- Obtain user review and approval of the Initial Project Audit.
- Optionally receive/locate the original proposal PPTX if available.
- Begin Phase 01: Project Environment Setup (Sub-Phase 1.1).
- Execute Phases 01–30 sequentially, one sub-phase at a time.

---

## Q. Research Documentation Status

- `documentation/PROJECT_MASTER_REGISTER.md`: Created (Initial Audit)
- `documentation/PROJECT_PROGRESS_REPORT.md`: Created (Initial Audit)
- `documentation/PROJECT_AUDIT_REPORT.md`: Created (Initial Audit)
- Remaining planned docs (`DATASET_ANALYSIS.md`, `METHODOLOGY.md`, `IMPLEMENTATION_LOG.md`, `EXPERIMENT_LOG.md`, `RESULTS_ANALYSIS.md`, `TECHNICAL_DECISIONS.md`, `KNOWN_ISSUES.md`, `FINAL_REPORT.md`): Not started.

---

## R. Next Recommended Action

1. Review the Initial Project Audit Report (`documentation/PROJECT_AUDIT_REPORT.md`).
2. Confirm whether the original proposal PPTX should be placed in the workspace (or proceed using the objectives and statistics specified in the Master Project Instruction).
3. Approve proceeding to **Phase 01, Sub-Phase 1.1: Understand project requirements**.
