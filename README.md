Celebal Learning Engagement (CLE)
Domain: Big Data & Enterprise Data Warehouse (EDW)
Participant: Pranav Deokar
Overview
This repository contains weekly assignments for the CLE learning roadmap, covering relational databases, Python data processing, code design, dimensional modelling and cloud data engineering. The exercises use a sample of the New York City (NYC) Yellow Taxi trip dataset to connect the concepts across different assignments.
Assignments
Week	Module	Work covered
1	[SQL](week01_sql/)	Database schema, filtering, joins, aggregation, common table expressions and window functions.
2	[Python for Data Engineers](week02_python/)	CSV, JSON and Parquet ingestion, REST API integration, data cleaning, logging and exception handling.
4	[Code Design Principles](week04_design/)	Modular Python pipeline, configuration management, reusable transformations, unit testing and code quality checks.
5	[Data Modelling](week05_modelling/)	Star schema, fact and dimension tables, data loading, Slowly Changing Dimension Type 2 and modelling comparison.
6	[Databricks Platform](week06_databricks/)	Unity Catalog, schemas, volumes, Parquet file analysis with Databricks SQL and GitHub integration.


Technologies Used
Python, Pandas, PyArrow, MySQL, SQL, REST APIs, pytest, Ruff, draw.io, Azure Databricks, Unity Catalog and GitHub.
Dataset
The assignments use a sample of 5,000 publicly available NYC Yellow Taxi trip records and the taxi zone lookup dataset. The data includes trip timestamps, pickup and drop-off locations, trip distance, passenger count, payment type and fare details.
- NYC Taxi & Limousine Commission – Trip Record Data
- NYC Open Data – Yellow Taxi Trip Data
Results
Metric	Result
Source records	5,000
Records after cleaning	4,890
SQL queries (Week 1)	13
Unit tests passed	3/3
Fact table records	4,890
Total trip revenue in the cleaned sample	$130,825.61


The cleaned sample was analysed in Azure Databricks using Unity Catalog and Databricks SQL. The trip count and total revenue matched the local database results.
