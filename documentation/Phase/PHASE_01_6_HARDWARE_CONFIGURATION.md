# PHASE 01.6: HARDWARE AND RESOURCE CONFIGURATION REPORT

**Sub-Phase:** 1.6 — Configure GPU/CPU and Available RAM  
**Date:** 2026-12-01  
**Status:** `COMPLETED`

---

- **Objective:** Inspect actual CPU, RAM, GPU, and disk resources and configure justifiable CPU/RAM settings in `configs/project_config.yaml`.
- **Actions Performed:** Created `configs/project_config.yaml` and `src/system_info.py`; executed `.\.venv\Scripts\python.exe src\system_info.py`; saved `results/reports/system_info.json`.
- **Files Created:** `configs/project_config.yaml`, `src/system_info.py`, `results/reports/system_info.json`.
- **Commands Executed:** `.\.venv\Scripts\python.exe src\system_info.py` (exit code `0`).
- **Verification Results:**
  - **OS:** Windows 11 (`64bit`)
  - **CPU:** `AMD64 Family 25 Model 97 Stepping 2, AuthenticAMD` (`8` physical cores, `16` logical cores)
  - **RAM:** `15.11 GB` total, `3.70 GB` available (`75.5%` used)
  - **GPU:** `False` (`No NVIDIA GPU / nvidia-smi not found`)
  - **Disk (`F:\Multi-Crop-Plant-Disease`):** `170.13 GiB` free / `195.31 GiB` total
  - **Configured Resource Policy (`configs/project_config.yaml`):** `use_gpu: false`, `n_jobs: 4`, `batch_size: 256`, `feature_dtype: float32`, `enable_feature_caching: true` (justified by `3.70 GB` free RAM).
- **Errors Encountered / Fixes Applied:** None.
- **Remaining Work:** None.
- **Final Status:** **`COMPLETED`**
