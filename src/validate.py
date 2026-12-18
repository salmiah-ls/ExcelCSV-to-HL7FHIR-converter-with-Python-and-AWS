
from datetime import datetime


def validate_fhir(fhir):

    if not isinstance(fhir, dict):
        return False

    # Required top-level fields
    required_fields = [
        "resourceType",
        "status",
        "subject",
        "code",
        "valueQuantity",
        "effectiveDateTime"
    ]

    if not all(field in fhir for field in required_fields):
        return False

    # Resource type
    if fhir["resourceType"] != "Observation":
        return False

    # Observation status
    valid_status = [
        "registered",
        "preliminary",
        "final",
        "amended",
        "corrected",
        "cancelled",
        "entered-in-error",
        "unknown"
    ]

    if fhir["status"] not in valid_status:
        return False

    # Patient reference
    subject = fhir["subject"]

    if not isinstance(subject, dict):
        return False

    if not subject.get("reference", "").startswith("Patient/"):
        return False

    # Observation code
    code = fhir["code"]

    if not isinstance(code, dict) or not code.get("text"):
        return False

    # Quantity validation
    quantity = fhir["valueQuantity"]

    if not isinstance(quantity, dict):
        return False

    if not isinstance(quantity.get("value"), (int, float)):
        return False

    if not quantity.get("unit"):
        return False

    # Date validation
    try:
        datetime.fromisoformat(
            fhir["effectiveDateTime"].replace("Z", "+00:00")
        )
    except (ValueError, AttributeError):
        return False

    return True
