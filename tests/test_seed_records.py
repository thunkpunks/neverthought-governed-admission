import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run():
    p = subprocess.run([sys.executable, str(ROOT / "validators/validate_seed_records_v0.py")], cwd=str(ROOT), text=True, capture_output=True)
    assert p.returncode == 0, p.stdout + p.stderr
    return 1
