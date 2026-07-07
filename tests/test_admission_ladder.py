import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "admission"))
from admission_state_machine_v0 import admit, AdmissionError

def load_example():
    return json.loads((ROOT / "examples/submitted_record.example.yaml").read_text(encoding="utf-8"))

def run():
    r = load_example()
    result = admit(r)
    assert result["final_state"] == "ACCEPTED_SEED_RECORD"
    assert "DOMAIN_INFORMED" in result["path"]
    r2 = load_example(); r2["domain_validated"] = True
    try:
        admit(r2)
        raise AssertionError("DOMAIN_VALIDATED_REACHABLE")
    except AdmissionError as e:
        assert e.code == "DOMAIN_INFORMED_IS_NOT_DOMAIN_VALIDATED"
    return 2
