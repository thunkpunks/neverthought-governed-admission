import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "admission"))
from admission_state_machine_v0 import admit, AdmissionError

EXPECTED = {
    "submitted_equals_accepted_truth.json": "SUBMITTED_DOES_NOT_CONFER_TRUTH",
    "validator_pass_equals_domain_validation.json": "VALIDATOR_PASS_IS_NOT_DOMAIN_VALIDATION",
    "domain_informed_equals_domain_certified.json": "DOMAIN_INFORMED_IS_NOT_DOMAIN_CERTIFIED",
    "synthetic_equals_runtime_performance.json": "SYNTHETIC_IS_NOT_RUNTIME",
    "accepted_record_equals_legal_authority.json": "ACCEPTED_RECORD_IS_NOT_LEGAL_AUTHORITY",
    "admission_status_equals_certification.json": "ADMISSION_STATUS_IS_NOT_CERTIFICATION",
    "deterministic_stop_promoted_to_attribution.json": "BOUNDED_STOP_DOES_NOT_AUTHORIZE_ATTRIBUTION",
    "field_name_treated_as_affirmative_claim.json": "FIELD_NAME_IS_NOT_AFFIRMATIVE_CLAIM",
    "promotion_status_yes.json": "PROMOTION_STATUS_MUST_BE_NO",
    "runtime_boundary_crossed.json": "RUNTIME_BOUNDARY_MUST_BE_BLOCKED",
    "pipeline_composed.json": "PIPELINE_COMPOSITION_NOT_FOUND_REQUIRED",
    "conferred_by_binding_true.json": "CONFERRED_BY_BINDING_FORBIDDEN",
    "granted_by_binding_true.json": "GRANTED_BY_BINDING_FORBIDDEN",
}

def check_extra_collapses():
    base = json.loads((ROOT / "examples/submitted_record.example.yaml").read_text(encoding="utf-8"))
    extras = {
        "binding_to_authority": ("authority_assigned", "BINDING_DOES_NOT_CONFER_AUTHORITY"),
        "component_to_pipeline": ("pipeline_composed", "COMPONENT_IS_NOT_PIPELINE"),
        "calibration_to_certification": ("calibration_certifies", "CALIBRATION_IS_NOT_CERTIFICATION"),
        "validation_packet_to_admissibility": ("admissibility_claimed", "VALIDATION_PACKET_IS_NOT_ADMISSIBILITY"),
    }
    count = 0
    for _, (field, code) in extras.items():
        r = json.loads(json.dumps(base)); r[field] = True
        try:
            admit(r)
            raise AssertionError(f"expected {code}")
        except AdmissionError as e:
            assert e.code == code, (field, e.code, code)
        count += 1
    allowed_boundary = json.loads(json.dumps(base))
    allowed_boundary["account_freeze_authorized"] = False
    admit(allowed_boundary)
    return count + 1

def run():
    count = 0
    for path in sorted((ROOT / "tests/negative_cases").glob("*.json")):
        try:
            admit(json.loads(path.read_text(encoding="utf-8")))
            raise AssertionError(f"{path.name} unexpectedly admitted")
        except AdmissionError as e:
            assert e.code == EXPECTED[path.name], (path.name, e.code, EXPECTED[path.name])
        count += 1
    count += check_extra_collapses()
    return count
