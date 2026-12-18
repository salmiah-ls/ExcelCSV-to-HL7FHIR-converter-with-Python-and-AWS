
import pandas as pd


def transform_row(row, mapping):

    # Map laboratory test name
    test_name = mapping.get(
        str(row["test"]).strip(),
        str(row["test"]).strip()
    )

    # Convert result to numeric value
    result = pd.to_numeric(row["result"], errors="raise")

    # Check required fields
    required_fields = [
        "patient_id",
        "test",
        "result",
        "unit",
        "date"
    ]

    for field in required_fields:
        if pd.isna(row[field]):
            raise ValueError(f"Missing required field: {field}")

    if pd.isna(result):
        raise ValueError("Invalid laboratory result")

    # Create FHIR Observation
    fhir = {
        "resourceType": "Observation",
        "status": "final",

        "subject": {
            "reference": f"Patient/{row['patient_id']}"
        },

        "code": {
            "text": test_name
        },

        "valueQuantity": {
            "value": float(result),
            "unit": str(row["unit"])
        },

        "effectiveDateTime": pd.to_datetime(
            row["date"],
            errors="raise"
        ).isoformat()
    }

    return fhir
