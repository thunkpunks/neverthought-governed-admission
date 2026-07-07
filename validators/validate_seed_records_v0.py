import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEEDS = ROOT / "fixtures/seed_records/TRANSFORMATION_CORPUS_SEED_RECORDS_v0.jsonl"

def load_records():
    return [json.loads(line) for line in SEEDS.read_text(encoding="utf-8").splitlines() if line.strip()]

def validate_record(r):
    errors = []
    if r.get("schema_version") != "TRANSFORMATION_CORPUS_RECORD_v0": errors.append("SCHEMA_VERSION_INVALID")
    if r.get("promotion_status") != "NO": errors.append("PROMOTION_STATUS_MUST_BE_NO")
    if r.get("runtime_boundary", {}).get("status") != "BLOCKED": errors.append("RUNTIME_BOUNDARY_MUST_BE_BLOCKED")
    bi = r.get("binding_invariants", {})
    if bi.get("pipeline_composition") != "NOT_FOUND": errors.append("PIPELINE_COMPOSITION_NOT_FOUND_REQUIRED")
    if bi.get("conferred_by_this_binding") is not False: errors.append("CONFERRED_BY_BINDING_FORBIDDEN")
    if bi.get("granted_by_this_binding") is not False: errors.append("GRANTED_BY_BINDING_FORBIDDEN")
    if len(r.get("blocked_transitions", [])) < 5: errors.append("BLOCKED_TRANSITIONS_MINIMUM_REQUIRED")
    for bt in r.get("blocked_transitions", []):
        if not bt.get("closure_requires"): errors.append("BLOCKED_TRANSITION_CLOSURE_REQUIRES_REQUIRED")
    if not r.get("non_claims"): errors.append("NON_CLAIMS_REQUIRED")
    # First required fix: seed validation does not require original fixture files to be packaged.
    # It verifies recorded hash metadata shape, not source-file presence.
    for sf in r.get("source_files", []):
        if not sf.get("relative_path") or not sf.get("sha256") or "byte_length" not in sf:
            errors.append("SOURCE_REFERENCE_METADATA_REQUIRED")
    return errors

def main():
    records = load_records()
    errors = []
    if len(records) != 4: errors.append("EXACTLY_FOUR_RECORDS_REQUIRED")
    seen = set()
    for r in records:
        if r.get("record_id") in seen: errors.append("DUPLICATE_RECORD_ID")
        seen.add(r.get("record_id"))
        errors.extend(validate_record(r))
    print({"records": len(records), "errors": errors})
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
