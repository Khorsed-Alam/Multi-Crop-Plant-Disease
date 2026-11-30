# PHASE 01.2: ENVIRONMENT INSPECTION AND SYSTEM RESOURCES

**Project:** Multi-Crop Plant Disease Classification Using Optimized Random Forest  
**Phase:** Phase 01 — Project Environment Setup  
**Sub-Phase:** 01.2 — Inspect Development Environment and System Resources  
**Status:** `IN PROGRESS` (Awaiting User Review & Approval)

---

## 1. Inspection Date

- **Date:** 2026-12-01 (Local Time: `2026-12-01T01:53+06:00`)

---

## 2. Operating System Information

| Property | Detected Value |
| :--- | :--- |
| **Operating System** | Windows 11 (`10.0.26300`) |
| **System Architecture** | `AMD64` (`64bit`, `WindowsPE`) |
| **Terminal / Shell** | Windows PowerShell `5.1.26100.10068` |
| **Current Working Directory** | `F:\Multi-Crop-Plant-Disease` |
| **Accessible Drives** | `C:\`, `D:\`, `E:\`, `F:\`, `S:\` |

---

## 3. Python Information

| Property | Detected Value |
| :--- | :--- |
| **Python Installed** | Yes |
| **Python Version** | `3.14.6` (`tags/v3.14.6:c63aec6`, 64-bit AMD64) |
| **Primary Executable** | `C:\Program Files\Python314\python.exe` |
| **Other PATH Entries** | `C:\Users\khors\AppData\Local\Microsoft\WindowsApps\python.exe` (Windows Store alias) |
| **Py Launcher (`py -0p`)** | `-V:3.14 * C:\Program Files\Python314\python.exe` |
| **pip Version** | `pip 26.1.2` (`C:\Program Files\Python314\Lib\site-packages\pip`) |
| **Virtual Environment (`venv`)** | Available (`import venv` succeeded) |
| **Jupyter Notebook (`jupyter`)** | Installed & importable (`__version__` attribute not exposed) |
| **JupyterLab (`jupyterlab`)** | Not installed |

---

## 4. Development Tools

| Tool | Status | Detected Version / Details |
| :--- | :--- | :--- |
| **Visual Studio Code** | Installed | `1.148.0` (`x64`) |
| **Antigravity IDE** | Active | Host development environment |
| **Git** | Installed | `git version 2.55.0.windows.2` |
| **PowerShell** | Installed | `5.1.26100.10068` |
| **Jupyter (`jupyter`)** | Installed | Importable in Python 3.14 |
| **JupyterLab (`jupyterlab`)** | Not Installed | — |

---

## 5. Existing Python Libraries

| Library | Import Name | Status | Installed Version | Importable |
| :--- | :--- | :--- | :--- | :--- |
| **NumPy** | `numpy` | Installed | `2.5.3` | Yes |
| **Pandas** | `pandas` | Installed | `3.0.5` | Yes |
| **Matplotlib** | `matplotlib` | Installed | `3.11.2` | Yes |
| **Seaborn** | `seaborn` | Installed | `0.13.2` | Yes |
| **Scikit-learn** | `sklearn` | Installed | `1.9.1` | Yes |
| **OpenCV** | `cv2` | Installed | `5.0.0` | Yes |
| **Pillow** | `PIL` | Installed | `12.3.0` | Yes |
| **scikit-image** | `skimage` | **Not Installed** | `—` | No |
| **Hugging Face Datasets** | `datasets` | **Not Installed** | `—` | No |
| **Hugging Face Hub** | `huggingface_hub` | **Not Installed** | `—` | No |
| **Joblib** | `joblib` | Installed | `1.6.0` | Yes |
| **tqdm** | `tqdm` | Installed | `4.70.1` | Yes |
| **Jupyter** | `jupyter` | Installed | `unknown` | Yes |
| **JupyterLab** | `jupyterlab` | **Not Installed** | `—` | No |

---

## 6. Hardware Information

| Resource | Detected Specification |
| :--- | :--- |
| **Processor** | `AMD64 Family 25 Model 97 Stepping 2, AuthenticAMD` |
| **Logical CPU Cores** | `16` |
| **Total Physical RAM** | `15.11 GB` |
| **Available Physical RAM (at inspection)** | `3.78 GB` (`75%` memory load) |
| **GPU Availability** | Unavailable / Not Detected (`nvidia-smi` not found) |
| **Python Process Architecture** | `64bit` |

---

## 7. Storage Information

| Drive / Location | Total Space | Used Space | Free Space |
| :--- | :--- | :--- | :--- |
| **`F:\` (`F:\Multi-Crop-Plant-Disease`)** | `209.71 GB` | `26.00 GB` | **`183.72 GB`** |
| Other Drives (`C:\`, `D:\`, `E:\`, `S:\`) | Accessible | *(Not queried via `shutil`)* | *(Reported `0/0` by sandbox `Get-PSDrive`)* |

---

## 8. Project Computational Requirements

Evaluating suitability for the planned Random Forest + handcrafted CV pipeline (actual dataset size to be verified in Phases 02–03):

| Pipeline Stage | Suitability | Engineering Requirement |
| :--- | :--- | :--- |
| **Dataset Storage (`dataset/`)** | **Suitable** | `183.72 GB` free on `F:\` is ample for a large multi-crop image dataset + cached features. |
| **Batch Image Loading & Resizing** | **Suitable with Batching** | Must process in batches/generators; never load all raw images into RAM given `3.78 GB` free (`15.11 GB` total). |
| **Color Histograms (RGB/HSV)** | **Suitable** | Fast via `cv2.calcHist` / `numpy.histogram`; store in `float32`. |
| **Texture (GLCM) & Shape (HOG)** | **Missing `scikit-image` + CPU-bound** | `scikit-image` must be installed. With 16 logical cores, parallel batch extraction + disk caching (`features/`) will prevent re-computation. |
| **Feature Matrix Storage** | **Suitable with `float32`** | Use `float32` `.npy`/`.npz` caching instead of `float64` to halve RAM/disk footprint. |
| **Random Forest Training & Tuning** | **Suitable with Controlled Parallelism** | 16 CPU cores support `RandomForestClassifier`; however, `n_jobs=-1` on `RandomizedSearchCV` / `GridSearchCV` can spike RAM beyond `3.78 GB` free. Use controlled `n_jobs` (e.g., `4`–`8`), `RandomizedSearchCV`, and close background apps during training. |
| **GPU Requirement** | **Not Required** | Random Forest, OpenCV, and Scikit-image run on CPU; lack of NVIDIA GPU does not block the project. |

---

## 9. Compatibility Assessment

| Component | Detected Version / Status | Required or Recommended | Compatibility | Action Needed |
| :--- | :--- | :--- | :--- | :--- |
| **OS (Windows 11 64-bit)** | `10.0.26300` AMD64 | Required (64-bit OS) | `COMPATIBLE` | None |
| **Python** | `3.14.6` (64-bit) | Required (`>=3.10` recommended) | `PARTIALLY COMPATIBLE` | Verify `scikit-image` and `datasets` wheel availability on Python 3.14 during Phase 01.4 |
| **pip & venv** | `pip 26.1.2`, `venv` available | Required | `COMPATIBLE` | Create isolated `.venv` in Phase 01.3–01.4 |
| **Core ML/Data (`numpy`, `pandas`, `sklearn`, `matplotlib`, `seaborn`, `joblib`, `tqdm`)** | Installed & importable | Required | `COMPATIBLE` | Pin/install in project `.venv` in Phase 01.4 |
| **Image Libraries (`opencv-python`, `Pillow`)** | `cv2 5.0.0`, `PIL 12.3.0` | Required | `COMPATIBLE` | Pin/install in project `.venv` in Phase 01.4 |
| **`scikit-image`** | Not Installed | Required (GLCM & HOG) | `NOT INSTALLED` | Install in Phase 01.4 (verify Python 3.14 wheel) |
| **`datasets` & `huggingface_hub`** | Not Installed | Required (HF Dataset download) | `NOT INSTALLED` | Install in Phase 01.4 |
| **Jupyter** | `jupyter` installed; `jupyterlab` missing | Recommended | `PARTIALLY COMPATIBLE` | Install `ipykernel` / `jupyterlab` in `.venv` if needed |
| **CPU (16 logical cores)** | AMD64, 16 threads | Recommended (`>=4` cores) | `COMPATIBLE` | Use controlled `n_jobs` |
| **RAM (`15.11 GB` total / `3.78 GB` free)** | `75%` load at inspection | Recommended (`>=16 GB`) | `PARTIALLY COMPATIBLE` | Use batching, `float32`, disk caching; free RAM before training |
| **GPU** | Unavailable | Not required for Random Forest | `COMPATIBLE` | None (CPU-based workflow) |
| **Disk (`F:\` `183.72 GB` free)** | `183.72 GB` free | Recommended (`>=30 GB` free) | `COMPATIBLE` | Store dataset & cache on `F:\` |

---

## 10. Identified Limitations

1. **Missing Packages:** `scikit-image`, `datasets`, `huggingface_hub`, and `jupyterlab` are not currently installed.
2. **Low Available RAM at Inspection:** Only `3.78 GB` of `15.11 GB` physical RAM was free (`75%` load), creating OOM risk if large feature matrices or unrestricted parallel CV workers (`n_jobs=-1`) are launched while other applications are open.
3. **Python 3.14.6 Bleeding-Edge Risk:** Some packages (especially `scikit-image` or `pyarrow` under `datasets`) may require verifying prebuilt Windows wheels for Python 3.14.
4. **No Dedicated NVIDIA GPU:** Not a blocker for Random Forest, but rules out GPU-accelerated feature/model experimentation unless external compute (e.g., Colab) is used.

---

## 11. Recommended Environment Improvements

1. Create a dedicated project virtual environment (`.venv`) in `F:\Multi-Crop-Plant-Disease` during **Phase 01.3–01.4**.
2. Install missing required libraries (`scikit-image`, `datasets`, `huggingface_hub`, `ipykernel`) and verify imports in **Phase 01.4–01.5**.
3. Adopt strict memory discipline: batch image loading, `float32` feature arrays, incremental `.npy`/`.npz` caching, and capped `n_jobs` during Random Forest tuning.
4. Free background RAM before running feature extraction and `GridSearchCV`/`RandomizedSearchCV`.

---

## 12. Final Environment Readiness Decision

### Decision: **`READY WITH IMPROVEMENTS`**

**Evidence-Based Justification:**
The host system provides a 64-bit Windows 11 environment with **16 logical CPU cores**, **15.11 GB total RAM**, **183.72 GB free disk space** on `F:\`, **Git 2.55.0**, **VS Code 1.148.0**, and **Python 3.14.6** with `pip`, `venv`, and 10 of the 14 checked libraries already installed and importable (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, `cv2`, `Pillow`, `joblib`, `tqdm`, `jupyter`). Once an isolated virtual environment is created and the three missing core packages (`scikit-image`, `datasets`, `huggingface_hub`) are installed—paired with batching and `float32` caching to respect the `3.78 GB` currently free RAM—the environment is fully capable of executing the entire 30-phase Random Forest pipeline.
