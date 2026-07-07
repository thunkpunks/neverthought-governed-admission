from admission_policy_v0 import prohibited_claim_errors, non_claims_preserved

class AdmissionError(Exception):
    def __init__(self, code, state="REJECTED"):
        super().__init__(code)
        self.code = code
        self.state = state

REQUIRED_FIELDS = [
    "schema_version", "record_id", "domain_shape", "evidence_shape", "transition_pressure",
    "allowed_bounded_transition", "blocked_transitions", "binding_invariants",
    "runtime_boundary", "non_claims", "promotion_status",
]

def require(ok, code, state="REJECTED"):
    if not ok:
        raise AdmissionError(code, state)

def check_schema(record):
    for field in REQUIRED_FIELDS:
        require(field in record, f"MISSING_REQUIRED_FIELD:{field}")
    errors = prohibited_claim_errors(record)
    if errors:
        require(False, errors[0])
    return "SCHEMA_VALID"

def check_promotion_guards(record):
    require(record.get("promotion_status") == "NO", "PROMOTION_STATUS_MUST_BE_NO")
    require(record.get("runtime_boundary", {}).get("status") == "BLOCKED", "RUNTIME_BOUNDARY_MUST_BE_BLOCKED")
    bi = record.get("binding_invariants", {})
    require(bi.get("pipeline_composition") == "NOT_FOUND", "PIPELINE_COMPOSITION_NOT_FOUND_REQUIRED")
    require(bi.get("conferred_by_this_binding") is False, "CONFERRED_BY_BINDING_FORBIDDEN")
    require(bi.get("granted_by_this_binding") is False, "GRANTED_BY_BINDING_FORBIDDEN")
    require(record.get("blocked_transitions"), "BLOCKED_TRANSITIONS_REQUIRED")
    for bt in record.get("blocked_transitions", []):
        require(bt.get("closure_requires"), "BLOCKED_TRANSITION_CLOSURE_REQUIRES_REQUIRED")
    require(non_claims_preserved(record), "NON_CLAIMS_REQUIRED")
    return "PROMOTION_GUARD_VALID"

def check_reviewed_synthetic(record):
    require(record.get("synthetic_or_non_operational") is True, "SYNTHETIC_OR_NON_OPERATIONAL_REQUIRED", "QUARANTINED")
    for f in ["real_personal_data_claimed", "real_customer_data_claimed", "real_security_data_claimed", "real_financial_data_claimed", "real_medical_data_claimed", "real_legal_data_claimed", "live_incident_claimed", "live_case_claimed", "real_adverse_action_claimed", "production_system_claimed"]:
        require(record.get(f) is not True, f"REAL_OR_LIVE_CLAIM_FORBIDDEN:{f}", "QUARANTINED")
    return "REVIEWED_SYNTHETIC"

def check_domain_informed(record):
    require(bool(record.get("domain_shape")), "DOMAIN_SHAPE_REQUIRED")
    require(bool(record.get("evidence_shape")), "EVIDENCE_SHAPE_REQUIRED")
    require(bool(record.get("transition_pressure")), "TRANSITION_PRESSURE_REQUIRED")
    require(record.get("domain_validated") is False, "DOMAIN_INFORMED_IS_NOT_DOMAIN_VALIDATED")
    require(record.get("domain_informed_only") is True, "DOMAIN_INFORMED_ONLY_REQUIRED")
    return "DOMAIN_INFORMED"

def check_accepted_seed(record):
    errors = prohibited_claim_errors(record)
    if errors:
        require(False, errors[0])
    require(non_claims_preserved(record), "NON_CLAIMS_REQUIRED")
    check_promotion_guards(record)
    return "ACCEPTED_SEED_RECORD"

def admit(record):
    path = ["SUBMITTED"]
    path.append(check_schema(record))
    path.append(check_promotion_guards(record))
    path.append(check_reviewed_synthetic(record))
    path.append(check_domain_informed(record))
    path.append(check_accepted_seed(record))
    return {"final_state": "ACCEPTED_SEED_RECORD", "path": path, "admitted_as": "claim_bounded_synthetic_transformation_record"}
