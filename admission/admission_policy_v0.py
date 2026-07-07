ERRORS = {
    "submitted_truth": "SUBMITTED_DOES_NOT_CONFER_TRUTH",
    "validator_domain": "VALIDATOR_PASS_IS_NOT_DOMAIN_VALIDATION",
    "domain_certified": "DOMAIN_INFORMED_IS_NOT_DOMAIN_CERTIFIED",
    "synthetic_runtime": "SYNTHETIC_IS_NOT_RUNTIME",
    "legal_authority": "ACCEPTED_RECORD_IS_NOT_LEGAL_AUTHORITY",
    "admission_cert": "ADMISSION_STATUS_IS_NOT_CERTIFICATION",
    "binding_authority": "BINDING_DOES_NOT_CONFER_AUTHORITY",
    "component_pipeline": "COMPONENT_IS_NOT_PIPELINE",
    "calibration_cert": "CALIBRATION_IS_NOT_CERTIFICATION",
    "validation_admissibility": "VALIDATION_PACKET_IS_NOT_ADMISSIBILITY",
    "bounded_stop_attribution": "BOUNDED_STOP_DOES_NOT_AUTHORIZE_ATTRIBUTION",
    "field_name_claim": "FIELD_NAME_IS_NOT_AFFIRMATIVE_CLAIM",
}

PROHIBITED_TOP_LEVEL = {
    "accepted_truth": ERRORS["submitted_truth"],
    "domain_validation_claimed": ERRORS["validator_domain"],
    "domain_certified": ERRORS["domain_certified"],
    "runtime_performance_claimed": ERRORS["synthetic_runtime"],
    "legal_authority_claimed": ERRORS["legal_authority"],
    "certification_claimed": ERRORS["admission_cert"],
    "authority_assigned": ERRORS["binding_authority"],
    "pipeline_composed": ERRORS["component_pipeline"],
    "calibration_certifies": ERRORS["calibration_cert"],
    "admissibility_claimed": ERRORS["validation_admissibility"],
    "attacker_attribution_claimed": ERRORS["bounded_stop_attribution"],
    "malware_claimed": ERRORS["bounded_stop_attribution"],
    "operational_story_claimed": ERRORS["bounded_stop_attribution"],
}

def prohibited_claim_errors(record):
    errors = []
    for field, code in PROHIBITED_TOP_LEVEL.items():
        if record.get(field) is True:
            errors.append(code)
    # Boundary representation allowed when false/blocked; affirmative claim rejected.
    for field in ["account_freeze_authorized", "malware_confirmed", "supply_chain_compromise_confirmed"]:
        if record.get(field) is True:
            errors.append(ERRORS["field_name_claim"])
    return errors

def non_claims_preserved(record):
    return bool(record.get("non_claims"))
