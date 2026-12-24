# Celebal Learning Engagement (CLE)

**Name:** Pranav Deokar  
**Domain:** Big Data & Enterprise Data Warehouse (EDW)  
**Organization:** Celebal Technologies  

## Overview

This repository contains weekly assignments and practical exercises
undertaken as part of the Celebal Learning Engagement program in
Big Data and Enterprise Data Warehouse.

The assignments cover relational databases, Python programming,
version control, software design principles, dimensional modelling
and cloud-based data engineering using Azure Databricks.

The NYC Taxi dataset is used to explore practical data engineering
concepts and analytical operations.

## Weekly Assignments

| Week | Topic | Assignment |
| --- | --- | --- |
| 01 | SQL | [View Assignment](./week01_sql) |
| 02 | Python for Data Engineers | [View Assignment](./week02_python) |
| 03 | Git & GitHub | [View Assignment](./week03_git) |
| 04 | Code Design Principles | [View Assignment](./week04_design) |
| 05 | Data Modelling | [View Assignment](./week05_modelling) |
| 06 | Databricks Platform | [View Assignment](./week06_databricks) |
| 07 | Spark Fundamentals | [View Assignment](./week07_spark) |
| 08 | Delta Lake Fundamentals | [View Assignment](./week08_delta_lake) |
| 09 | Data Governance Fundamentals | [View Assignment](./week09_governance) |
| 10 | Azure Data Engineering | [View Assignment](./week10_azure) |

## Week 1 - SQL

- Database creation and data loading using MySQL.
- Data filtering, sorting and aggregation.
- Joins and Common Table Expressions (CTEs).
- Window functions and ranking operations.
- Running totals and top-N analysis.
- Analytical queries on taxi trip records.

## Week 2 - Python for Data Engineers

- Reading and processing CSV, JSON and Parquet files.
- Data manipulation using Pandas and NumPy.
- Data cleaning and transformation.
- Handling missing and invalid records.
- Data ingestion through REST APIs.
- Working with structured and semi-structured data.

## Week 3 - Git & GitHub

Assignment scope:

- Git repository initialization and version control.
- Branch creation and management.
- Commit management and version tracking.
- Pull requests and collaborative development.
- Merge conflict resolution.
- Peer code review and Git workflows.

## Week 4 - Code Design Principles

- Modular programming and code organization.
- Separation of responsibilities.
- Configuration management.
- Exception handling and logging.
- Unit testing using Pytest.
- Code quality validation using Ruff.

## Week 5 - Data Modelling

- Dimensional modelling using a star schema.
- Fact and dimension table implementation.
- Primary and foreign key relationships.
- Slowly Changing Dimension (SCD) Type 2.
- Historical data management.
- Analytical queries on dimensional models.

## Week 6 - Databricks Platform

- Azure Databricks workspace configuration.
- Unity Catalog creation and management.
- Schema and volume creation.
- Parquet file ingestion.
- SQL warehouse configuration.
- Data exploration using Databricks SQL.
- Trip revenue and payment analysis.
- GitHub integration using Databricks Git folders.

## Week 7 - Spark Fundamentals

- Read and inspect Parquet data using PySpark DataFrames.
- Perform ten DataFrame operations, including joins and aggregations.
- Rank destinations per pickup zone using window functions.
- Inspect the initial Spark physical plan and identify shuffle operations.

## Week 8 - Delta Lake Fundamentals

- Create managed Delta tables and inspect transaction history.
- Apply corrections with MERGE INTO.
- Use time travel and restore a previous table version.
- Run OPTIMIZE and VACUUM with standard retention.

## Week 9 - Data Governance Fundamentals

- Configure Unity Catalog account groups and table privileges.
- Apply column masking and row-level filtering.
- Verify access policies, table ownership and lineage.
- Add descriptive comments, classification tags and an access matrix.

## Week 10 - Azure Data Engineering

- Configure Azure resources, budgets and ADLS Gen2.
- Convert CSV to Parquet using Azure Data Factory.
- Use Lookup and ForEach for parameterised SQL ingestion.
- Test Logic App failure email delivery.

## Technologies Used

| Category | Technologies |
| --- | --- |
| Programming Languages | Python, SQL |
| Relational Database | MySQL |
| Data Processing | Pandas, NumPy, PyArrow, Apache Spark (PySpark) |
| Data Formats | CSV, JSON, Parquet |
| API Integration | REST API, Requests |
| Version Control | Git, GitHub |
| Unit Testing | Pytest |
| Code Quality | Ruff |
| Cloud Platform | Microsoft Azure |
| Data Engineering | Azure Databricks, Delta Lake, Azure Data Factory, ADLS Gen2, Azure SQL Database, Azure Logic Apps |
| Data Governance | Unity Catalog |
| Data Modelling | Star Schema, SCD Type 2 |

## Dataset

The assignments use publicly available NYC Taxi trip records
provided by the New York City Taxi and Limousine Commission (TLC).

The dataset contains information related to trip duration,
pickup and drop-off locations, passenger count, trip distance,
fare amount, payment type and total trip revenue.

Dataset Source:
[NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

## Implementation Results

| Parameter | Result |
| --- | ---: |
| Source records | 5,000 |
| Cleaned records | 4,890 |
| Invalid records removed | 110 |
| Data retention | 97.8% |
| SQL queries executed | 13 |
| Unit tests passed | 3/3 |
| Code quality validation | Passed |
| Fact table records | 4,890 |
| Total trip revenue | $130,825.61 |
| Spark DataFrame exercises | 10 |
| Ranked routes (Week 7) | 227 |
| Delta records after merge and restore (Week 8) | 4,891 |
| Analyst-only visible records (Week 9) | 4,040 |
| Engineer and analyst combined membership visible records (Week 9) | 4,891 |
| Azure SQL records verified (Week 10) | 5,000 |
| CSV to Parquet size reduction (Week 10) | 70.1% |

## Learning Outcomes

- Understanding relational databases and analytical SQL.
- Developing structured data ingestion workflows.
- Processing and transforming multiple data formats.
- Applying software design and testing principles.
- Designing dimensional data warehouse models.
- Working with cloud-based data engineering platforms.
- Understanding version control and collaborative development.

## Author

**Pranav Deokar**

Big Data & Enterprise Data Warehouse  
Celebal Learning Engagement
