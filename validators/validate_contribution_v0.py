import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "admission"))
from admission_state_machine_v0 import admit, AdmissionError

def validate(path):
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    return admit(record)

if __name__ == "__main__":
    try:
        print(validate(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parents[1] / "examples/submitted_record.example.yaml")))
        sys.exit(0)
    except Exception as e:
        print(str(e))
        sys.exit(1)
