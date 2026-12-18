# Excel/CSV to HL7 FHIR Converter with Python& AWS

Currently developing a healthcare data engineering project inspired by Indonesia’s SATUSEHAT ecosystem.

The project focuses on transforming raw laboratory data (Excel/CSV) into HL7 FHIR-compliant resources ready for integration into national healthcare platforms.

HL7 FHIR (Fast Healthcare Interoperability Resources) is a healthcare data standard designed to enable interoperable and structured exchange of medical information between healthcare systems.<br/>
<br/>
<img src="https://github.com/salmiah-ls/ExcelCSV-to-HL7FHIR-converter-with-Python/blob/main/images/tech-stack.png" alt="Technology Stack" width="800"></img>
<br/><br/>
<b>Main components:</b>
- Python for data processing and transformation
- FHIR Observation resource mapping
- Data validation and standardization
- Configurable mapping for different laboratory formats
- Modular pipeline architecture
- Amazon S3 for raw data and processed FHIR JSON storage
- Amazon SQS for asynchronous job queuing
- AWS Lambda for serverless data processing and FHIR conversion
 -Dead Letter Queue (DLQ) for handling failed processing jobs
<br />
<b>Project Structure:</b>

csv-to-fhir/<br/>
│<br />
├── main.py<br/>
│<br/>
├── config/<br/>
│   └── mapping.py<br/>
│<br/>
├── src/<br/>
│   ├── pipeline.py<br/>
│   ├── transform.py<br/>
│   └── validate.py<br/>
│<br/>
├── lambda/<br/>
│   ├── upload_handler.py<br/>
│   └── fhir_worker.py<br/>
│<br/>
├── data/<br/>
│   ├── raw/<br/>
│   │   └── lab_data.csv<br/>
│   │<br/>
│   └── output/<br/>
│       └── fhir_output.json<br/>
│<br/>
├── tests/<br/>
│   ├── test_transform.py<br/>
│   └── test_validate.py<br/>
│<br/>
├── requirements.txt<br/>
├── .env.example<br/>
└── README.md<br/>
<br/>
<b>Project workflow:</b><br/>
<img src="https://github.com/salmiah-ls/ExcelCSV-to-HL7FHIR-converter-with-Python/blob/main/images/aws-pipeline.png" width="600"></img><br/>
1. Upload laboratory CSV files to Amazon S3.
2. Send conversion requests through Amazon SQS.
3. AWS Lambda processes queued jobs.
4. Python transforms laboratory records into FHIR Observation resources.
5. Validate and store generated FHIR JSON in Amazon S3.

This project explores real-world challenges in healthcare interoperability and data engineering, including raw data handling, terminology mapping, FHIR validation, asynchronous processing, and scalable serverless architecture.

<b>Reference:</b>
SATUSEHAT FHIR documentation:
https://satusehat.kemkes.go.id/platform/docs/id/fhir/
