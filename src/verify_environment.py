"""Environment and dependency verification script for Phase 01.5."""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REQUIRED_PACKAGES: list[tuple[str, str]] = [
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("opencv-python", "cv2"),
    ("Pillow", "PIL"),
    ("scikit-image", "skimage"),
    ("scikit-learn", "sklearn"),
    ("matplotlib", "matplotlib"),
    ("seaborn", "seaborn"),
    ("datasets", "datasets"),
    ("huggingface_hub", "huggingface_hub"),
    ("joblib", "joblib"),
    ("tqdm", "tqdm"),
    ("psutil", "psutil"),
    ("PyYAML", "yaml"),
    ("jupyter", "jupyter_core"),
    ("ipykernel", "ipykernel"),
    ("pytest", "pytest"),
]


def verify_environment(output_path: Path | None = None) -> dict:
    """Verify Python runtime, virtual environment isolation, imports, and pip check."""
    packages_report: list[dict] = []
    all_imports_ok = True

    for pkg_name, import_name in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(import_name)
            version = getattr(module, "__version__", "unknown")
            packages_report.append(
                {
                    "package": pkg_name,
                    "import_name": import_name,
                    "version": str(version),
                    "import_success": True,
                    "error": None,
                }
            )
        except Exception as exc:  # noqa: BLE001
            all_imports_ok = False
            packages_report.append(
                {
                    "package": pkg_name,
                    "import_name": import_name,
                    "version": None,
                    "import_success": False,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )

    pip_check = subprocess.run(
        [sys.executable, "-m", "pip", "check"],
        capture_output=True,
        text=True,
        check=False,
    )

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": {
            "version": sys.version.split()[0],
            "full_version": sys.version,
            "executable": sys.executable,
            "prefix": sys.prefix,
            "base_prefix": sys.base_prefix,
            "virtual_env_active": sys.prefix != sys.base_prefix,
        },
        "pip_check": {
            "returncode": pip_check.returncode,
            "output": (pip_check.stdout or pip_check.stderr).strip(),
            "healthy": pip_check.returncode == 0,
        },
        "all_imports_ok": all_imports_ok,
        "packages": packages_report,
    }

    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    return report


def main() -> int:
    project_root = Path(__file__).resolve().parent.parent
    out_file = project_root / "results" / "reports" / "environment_verification.json"
    report = verify_environment(output_path=out_file)

    print(f"Python: {report['python']['version']} ({report['python']['executable']})")
    print(f"Virtual Env Active: {report['python']['virtual_env_active']}")
    print(f"pip check healthy: {report['pip_check']['healthy']} -> {report['pip_check']['output']}")
    print(f"All imports OK: {report['all_imports_ok']}")
    for pkg in report["packages"]:
        status = "OK" if pkg["import_success"] else f"FAIL ({pkg['error']})"
        print(f"  - {pkg['package']} ({pkg['version']}): {status}")
    print(f"Saved report: {out_file}")

    return 0 if (report["all_imports_ok"] and report["pip_check"]["healthy"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
