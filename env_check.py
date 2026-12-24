"""Day 1 交付物：检查本机开发环境并输出报告。"""
import json
import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def run_cmd(cmd):
    try:
        out = subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).strip()
        return out.splitlines()[0] if out else "unknown"
    except Exception as exc:
        return f"unavailable ({type(exc).__name__})"


def check_torch():
    try:
        import torch
        return {
            "torch": torch.__version__,
            "cuda_available": torch.cuda.is_available(),
            "device_count": torch.cuda.device_count() if torch.cuda.is_available() else 0,
        }
    except ImportError:
        return {"torch": "not installed (expected before W4)", "cuda_available": False, "device_count": 0}


def main():
    info = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "in_venv": sys.prefix != sys.base_prefix,
        "venv_path": sys.prefix if sys.prefix != sys.base_prefix else None,
        "git": run_cmd(["git", "--version"]),
        "nvidia_smi": "present" if shutil.which("nvidia-smi") else "not found (CPU-only today)",
        "torch": check_torch(),
        "cwd": str(Path.cwd()),
        "env_vars": {k: os.environ.get(k) for k in ("USERNAME", "HOME", "PATH") if k in os.environ},
    }
    report = Path("reports/env_check.json")
    report.parent.mkdir(exist_ok=True)
    report.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print("=== Environment Check ===")
    for k, v in info.items():
        if k != "env_vars":
            print(f"{k:14s}: {v}")
    print(f"report saved  : {report}")


if __name__ == "__main__":
    main()
