
import os
import json
import boto3
import pandas as pd

from io import BytesIO
from src.pipeline import process_dataframe

s3 = boto3.client("s3")

OUTPUT_BUCKET = os.environ["OUTPUT_BUCKET"]


def lambda_handler(event, context):
    batch_failures = []

    for record in event.get("Records", []):
        message_id = record["messageId"]

        try:
            message = json.loads(record["body"])

            input_bucket = message["bucket"]
            input_key = message["key"]

            # Download CSV from S3
            response = s3.get_object(
                Bucket=input_bucket,
                Key=input_key
            )

            csv_data = pd.read_csv(
                BytesIO(response["Body"].read())
            )

            # Convert CSV to FHIR Observation Bundle
            fhir_bundle, summary = process_dataframe(csv_data)

            # Generate output filename
            output_key = input_key.replace(
                "raw/", "processed/", 1
            ).rsplit(".", 1)[0] + ".json"

            # Upload FHIR JSON to S3
            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=output_key,
                Body=json.dumps(
                    fhir_bundle,
                    indent=2
                ),
                ContentType="application/fhir+json"
            )

            # Upload processing summary
            summary_key = output_key.replace(
                ".json", "_summary.json"
            )

            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=summary_key,
                Body=json.dumps(summary, indent=2),
                ContentType="application/json"
            )

            print(json.dumps({
                "status": "success",
                "input_key": input_key,
                "output_key": output_key,
                "summary": summary
            }))

        except Exception as error:
            print(json.dumps({
                "status": "failed",
                "message_id": message_id,
                "error": str(error)
            }))

            batch_failures.append({
                "itemIdentifier": message_id
            })

    return {
        "batchItemFailures": batch_failures
    }
