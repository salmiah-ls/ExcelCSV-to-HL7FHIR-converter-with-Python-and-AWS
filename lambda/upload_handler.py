
import os
import json
import base64
import boto3
import uuid

s3 = boto3.client("s3")
sqs = boto3.client("sqs")

INPUT_BUCKET = os.environ["INPUT_BUCKET"]
QUEUE_URL = os.environ["QUEUE_URL"]


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))

        filename = body.get("filename", "lab_data.csv")
        csv_content = body.get("file_content")

        if not csv_content:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing CSV content"})
            }

        # Decode uploaded CSV content
        csv_bytes = base64.b64decode(csv_content)

        # Generate unique S3 key
        file_id = str(uuid.uuid4())
        s3_key = f"raw/{file_id}/{filename}"

        # Upload CSV to S3
        s3.put_object(
            Bucket=INPUT_BUCKET,
            Key=s3_key,
            Body=csv_bytes,
            ContentType="text/csv"
        )

        # Send S3 reference to SQS
        message = {
            "bucket": INPUT_BUCKET,
            "key": s3_key
        }

        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps(message)
        )

        return {
            "statusCode": 202,
            "body": json.dumps({
                "message": "CSV uploaded and queued for processing",
                "file_id": file_id,
                "s3_key": s3_key
            })
        }

    except Exception as error:
        print(f"Upload error: {str(error)}")

        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Upload failed"})
        }
