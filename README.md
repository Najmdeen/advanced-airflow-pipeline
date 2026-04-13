# Airflow 101 - Pipeline Best Practices & Task Groups

This project demonstrates how to build robust, scalable, and professional Data Engineering pipelines using **Apache Airflow**. It focuses on implementing industry best practices such as Idempotency, Airflow Variables, Templating, XCOMs, and organizing tasks logically with Task Groups.

## Project Architecture

The pipeline is designed to extract raw data from a relational database (mocked via data exports or RDS), load it into an AWS S3 bucket as a data lake, and clean the data.

### DAGs Included
1. **`simple_dag.py`**: A streamlined pipeline showing basic extraction and transformation.
2. **`grouped_tasks_dag.py`**: A more advanced DAG utilizing **TaskGroups** to logically categorize and collapse tasks in the Airflow UI, improving readability and monitoring for complex workflows.

### Pipeline Workflow:
- **Extract**: Uses `SqlToS3Operator` (or equivalent methods) to extract tables (`payments`, `customers`, `products`) from the database.
- **Transform**: Uses `PythonOperator` with the `pandas` library to drop NaNs, remove duplicates, and clean the raw CSV files.
- **Load**: Moves the transformed data into the target S3 bucket location, communicating object paths between tasks using Airflow **XCOMs**.

## Technology Stack

- **Orchestration**: Apache Airflow
- **Language**: Python 3
- **Data Transformation**: Pandas
- **Cloud Storage**: AWS S3 (via Boto3 & Airflow AWS Providers)

## Repository Structure

- `src/simple_dag.py`: The basic DAG implementation.
- `src/grouped_tasks_dag.py`: The advanced DAG utilizing Task Groups.
- `classicmodels/`: Contains sample CSV datasets (`customers`, `orders`, `payments`, etc.) that simulate the extracted raw data.
- `scripts/restart_airflow.sh`: A shell script utility to easily restart the Airflow services.
- `export_tables.py` & `export_tables.sh`: Scripts used for simulating data extraction if a direct DB connection isn't available.

## Setup Instructions

1. **Prerequisites**: Ensure you have Docker, Python, Apache Airflow, and the required Python providers (`apache-airflow-providers-amazon`) installed.
2. **Variables**: Set up the required Airflow Variables (`source_bucket`, `target_bucket`) in the Airflow UI (Admin -> Variables).
3. **Connections**: Configure your AWS connection string in Airflow to allow the `SqlToS3Operator` to write to S3.
4. **Deploy DAGs**: Copy the files from the `src/` folder into your Airflow `dags/` folder.
5. **Run**: Unpause the DAGs in the Airflow UI to begin the scheduled runs.

## Key Features Demonstrated
- **Templating**: Passing dynamic execution dates to task arguments.
- **XCOMs**: Passing metadata (like S3 keys) between the extraction and transformation tasks.
- **TaskGroups**: Grouping extraction and transformation tasks in the Airflow Graph View.

## Screenshots

*(See `images/` directory for visual representations of the DAG graph and UI).*
