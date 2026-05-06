"""Run the public-safe AI pricing workflow demo."""
from __future__ import annotations
import json
from .config import MOCK_DATA_DIR, RESULTS_DIR
from .extract_pricing_request import extract_pricing_fields, load_email
from .generate_confirmation import generate_confirmation_message
from .validate_pricing_fields import validate_pricing_request

def run_workflow() -> dict:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    email_text = load_email(MOCK_DATA_DIR / "sample_pricing_request_email.txt")
    extracted = extract_pricing_fields(email_text)
    validation = validate_pricing_request(extracted)
    confirmation = generate_confirmation_message(extracted)
    summary = {"workflow_status": "ready_for_human_review" if validation["is_valid"] else "needs_clarification", "extracted_fields": extracted, "validation": validation, "confirmation_message": confirmation, "business_value": {"before": "up to 3 days", "after": "under 1 hour"}}
    (RESULTS_DIR / "workflow_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (RESULTS_DIR / "supplier_confirmation_draft.txt").write_text(confirmation, encoding="utf-8")
    return summary
if __name__ == "__main__": print(json.dumps(run_workflow(), indent=2))
