GenAI-Powered AWS Data Lake Analytics Platform

Serverless Data Engineering | AWS Glue | Amazon S3 | Amazon Athena | Generative AI

Project Overview

This project demonstrates an end-to-end serverless data engineering platform built on AWS, integrating traditional data lake architecture with Generative AI capabilities.

The platform processes retail transaction data through AWS Glue ETL pipelines, stores curated datasets in Amazon S3, and enables analytical querying through Amazon Athena.

A Generative AI layer is designed to allow business users to interact with the data using natural language, translating business questions into SQL queries for Athena.

Business Problem

Business users often depend on data engineering teams to write SQL queries and extract insights from large datasets.

This creates challenges such as:

Dependency on technical teams for routine analytics.
Time-consuming SQL development.
Difficulty exploring large datasets.
Limited accessibility for non-technical users.

This project explores how Generative AI can simplify data exploration while maintaining a structured and governed AWS data lake.

Solution Architectures

The solution consists of two main layers:

1. Data Engineering Layer
Amazon S3 for raw and curated data storage.
AWS Glue Crawlers for schema discovery.
AWS Glue Data Catalog for centralized metadata management.
AWS Glue ETL jobs for data cleansing and transformation.
Amazon Athena for serverless SQL analytics.
Parquet format for optimized analytical storage.
2. Generative AI Layer
Natural language question input.
Metadata retrieval from the Glue Data Catalog.
LLM-based SQL generation using Amazon Bedrock.
SQL validation before execution.
Athena query execution.
Natural language explanation of analytical results.
Data Pipeline
Ingest raw customer, product and transaction datasets into Amazon S3.
Use AWS Glue Crawlers to discover schemas.
Register datasets in the Glue Data Catalog.
Develop Glue ETL jobs to clean and transform the datasets.
Store curated data in Parquet format.
Query curated datasets using Amazon Athena.
Integrate the GenAI layer to translate natural language questions into SQL.
Validate generated SQL and execute approved queries.
Return analytical results with AI-generated explanations.
Example Business Questions

The GenAI interface is designed to support questions such as:

Which five countries generated the highest sales?
What is the monthly revenue trend?
Which products generate the highest revenue?
Who are the top 10 customers by purchase value?
What is the average transaction value by country?
Technology Stack
Technology	Purpose
Amazon S3	Data lake storage
AWS Glue	ETL processing
Glue Data Catalog	Metadata management
AWS Glue Crawlers	Schema discovery
Amazon Athena	Serverless SQL analytics
Amazon Bedrock	Generative AI integration
Python	Data processing and application logic
SQL	Analytical queries
GitHub	Version control
Repository Structure
text
genai-aws-data-lake-analytics/
├── architecture/
├── data/
├── glue/
├── athena/
├── genai/
├── config/
├── tests/
├── scripts/
├── requirements.txt
└── README.md

Data Quality and Governance

The project incorporates data engineering best practices:

Duplicate record detection.
Null value validation.
Schema consistency checks.
Data type standardization.
SQL query validation.
Restricted query execution.
Separation of raw and curated datasets.
Generative AI and Responsible Query Execution

Generated SQL should not be executed without validation.

The application is designed to:

Restrict queries to approved datasets.
Allow read-only analytical queries.
Reject destructive SQL operations.
Validate table and column references.
Apply query execution limits.
Use least-privilege AWS IAM permissions.
Learning Objectives

This project demonstrates practical knowledge of:

Serverless AWS data lake architecture.
ETL pipeline development using AWS Glue.
Metadata management using Glue Data Catalog.
Analytical querying using Amazon Athena.
Natural language to SQL using Generative AI.
Integrating LLMs into data engineering workflows.
Data quality, governance and secure query execution.
Project Status

Portfolio project developed to demonstrate the integration of AWS data engineering services and Generative AI concepts.

Implementation progress, architecture diagrams, code samples and execution evidence will be maintained in this repository.

Author

Data Engineering | AWS | Python | SQL | Generative AI
