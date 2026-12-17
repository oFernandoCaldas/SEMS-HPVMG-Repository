"""Verify the unified SEMS HPVMG archive without retraining models."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify_root_manifest():
    manifest = ROOT / "MANIFEST_SHA256.json"
    records = json.loads(manifest.read_text(encoding="utf-8"))
    for record in records:
        path = ROOT / record["file"]
        if not path.is_file():
            raise FileNotFoundError(f"Missing repository file: {path}")
        if path.stat().st_size != record["bytes"]:
            raise ValueError(f"Unexpected file size: {path}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != record["sha256"]:
            raise ValueError(f"File differs from unified release: {path}")
    print(f"Unified repository: {len(records)} verified files")


def main():
    verify_root_manifest()
    checker = ROOT / "revision_analyses" / "check_tables.py"
    subprocess.run([sys.executable, str(checker)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
