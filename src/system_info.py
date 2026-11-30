"""Hardware and system resource inspection script for Phase 01.6."""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import psutil
import yaml


def detect_gpu() -> dict:
    """Detect NVIDIA GPU via nvidia-smi if available without assuming a GPU exists."""
    try:
        proc = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            gpus = [line.strip() for line in proc.stdout.strip().splitlines() if line.strip()]
            return {"available": True, "devices": gpus, "note": "Detected via nvidia-smi"}
    except FileNotFoundError:
        pass
    return {"available": False, "devices": [], "note": "No NVIDIA GPU / nvidia-smi not found"}


def collect_system_info(
    project_root: Path | None = None,
    output_path: Path | None = None,
) -> dict:
    """Collect CPU, RAM, GPU, disk, Python, and project resource configuration."""
    root = project_root or Path(__file__).resolve().parent.parent
    vm = psutil.virtual_memory()
    disk = shutil.disk_usage(root)

    config_path = root / "configs" / "project_config.yaml"
    project_config = {}
    if config_path.exists():
        project_config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}

    info = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "machine": platform.machine(),
            "architecture": platform.architecture()[0],
        },
        "cpu": {
            "processor": platform.processor(),
            "logical_cores": os.cpu_count(),
            "physical_cores": psutil.cpu_count(logical=False),
        },
        "ram": {
            "total_gb": round(vm.total / (1024**3), 2),
            "available_gb": round(vm.available / (1024**3), 2),
            "used_gb": round(vm.used / (1024**3), 2),
            "percent_used": vm.percent,
        },
        "gpu": detect_gpu(),
        "disk": {
            "path": str(root),
            "total_gb": round(disk.total / (1024**3), 2),
            "used_gb": round(disk.used / (1024**3), 2),
            "free_gb": round(disk.free / (1024**3), 2),
        },
        "python": {
            "version": sys.version.split()[0],
            "executable": sys.executable,
            "virtual_env_active": sys.prefix != sys.base_prefix,
        },
        "resource_config": project_config.get("resources", {}),
    }

    if output_path is not None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(info, indent=2), encoding="utf-8")

    return info


def main() -> int:
    project_root = Path(__file__).resolve().parent.parent
    out_file = project_root / "results" / "reports" / "system_info.json"
    info = collect_system_info(project_root=project_root, output_path=out_file)

    print(f"OS: {info['os']['system']} {info['os']['release']} ({info['os']['architecture']})")
    print(
        f"CPU: {info['cpu']['processor']} | "
        f"Physical: {info['cpu']['physical_cores']} | Logical: {info['cpu']['logical_cores']}"
    )
    print(
        f"RAM: Total {info['ram']['total_gb']} GB | "
        f"Available {info['ram']['available_gb']} GB | Used {info['ram']['percent_used']}%"
    )
    print(f"GPU Available: {info['gpu']['available']} ({info['gpu']['note']})")
    print(
        f"Disk ({info['disk']['path']}): "
        f"Free {info['disk']['free_gb']} GB / Total {info['disk']['total_gb']} GB"
    )
    print(f"Resource Config: {info['resource_config']}")
    print(f"Saved report: {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
