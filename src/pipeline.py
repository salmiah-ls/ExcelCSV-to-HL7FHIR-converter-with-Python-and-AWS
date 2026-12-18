
import pandas as pd
import json
import logging

from pathlib import Path

from src.transform import transform_row
from src.validate import validate_fhir

logger = logging.getLogger(__name__)


def process_dataframe(df, mapping):
    """
    Convert a DataFrame into FHIR resources.
    Returns valid resources and a processing summary.
    """

    output = []
    invalid_rows = 0

    for index, row in df.iterrows():

        try:
            # Transform row into FHIR
            fhir = transform_row(row, mapping)

            # Validate FHIR resource
            if validate_fhir(fhir):
                output.append(fhir)
            else:
                invalid_rows += 1
                logger.warning(
                    "Validation failed for row %s", index
                )

        except Exception:
            invalid_rows += 1
            logger.exception(
                "Transformation failed for row %s", index
            )

    summary = {
        "total_rows": len(df),
        "successful": len(output),
        "failed": invalid_rows
    }

    return output, summary


def run_pipeline():
    """Run the local CSV-to-FHIR pipeline."""

    base_dir = Path(__file__).resolve().parent.parent

    input_file = base_dir / "data/raw/lab_data.csv"
    mapping_file = base_dir / "config/mapping.json"
    output_file = base_dir / "data/output/fhir_output.json"

    # Load CSV
    df = pd.read_csv(input_file)

    # Load mapping
    with open(mapping_file, "r", encoding="utf-8") as f:
        mapping = json.load(f)

    # Process data
    output, summary = process_dataframe(df, mapping)

    # Save FHIR output
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    logger.info("FHIR conversion completed: %s", summary)

    return summary


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run_pipeline()

