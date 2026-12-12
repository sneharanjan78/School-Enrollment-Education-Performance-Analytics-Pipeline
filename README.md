# School Enrollment & Education Performance Analytics Pipeline

A learning project that processes school enrollment data with Python, Pandas and PySpark. The repository version intentionally excludes the Power BI dashboard and visualization/export components.

## What it does

1. **Pandas Medallion ETL** (`medallion_pandas.py`)
   - Bronze: reads the source CSV and stores it as Parquet.
   - Silver: filters invalid records, standardizes text fields and adds a high-performer flag.
   - Gold: creates enrollment trends, school-performance summaries and demographic aggregates.
2. **PySpark analytics** (`spark_analytics.py`)
   - Reads the same CSV with an explicit schema.
   - Applies data-quality filters and standardization.
   - Uses Spark SQL, group-by aggregations and a window `lag()` calculation for year-over-year enrollment growth.
   - Writes trend and school-performance CSV outputs to `spark_analytics/`.
3. **Optional scheduler** (`pipeline_scheduler.py`)
   - Uses the Python `schedule` package to run the Pandas pipeline daily at 06:00 while the scheduler process remains running.

## Technology stack

- Python, Pandas, NumPy
- Apache Spark / PySpark
- Parquet (PyArrow) and CSV
- Python `schedule` package for a simple local scheduler
- Git / GitHub for version control

> This repository does not contain an implemented Airflow DAG, Databricks notebook, AWS deployment, or Power BI dashboard. The scheduler is a simple Python scheduler, not Airflow.

## Project structure

```text
education_analytics/
├── data/
│   └── raw/
│       └── school_enrollment.csv
├── medallion_pandas.py
├── spark_analytics.py
├── pipeline_scheduler.py
├── run_demo.py
├── requirements.txt
├── README.md
└── .gitignore
```

Generated output folders (`medallion_architecture/` and `spark_analytics/`) are created when scripts run.

## Setup (VS Code / terminal)

Use Python 3.9–3.11 and a compatible Java installation for the selected PySpark version. From the project root:

```bash
python -m venv .venv
```

Activate the environment:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

Run both processing components sequentially:

```bash
python run_demo.py
```

Or run them individually:

```bash
python medallion_pandas.py
python spark_analytics.py
```

To start the optional daily scheduler (it also runs the pipeline once immediately):

```bash
python pipeline_scheduler.py
```

Press `Ctrl+C` to stop the scheduler.

## Source data columns

`school_name`, `region`, `academic_year`, `grade`, `gender`, `enrollment_count`, `performance_score`, and `attendance_rate`.

## Important notes

- Run commands from the repository root because the scripts use relative file paths.
- The raw CSV is included in `data/raw/`; the original ZIP's precomputed analytics and processed files are not included.
- The project scripts and data should be tested in your own environment before presenting results.
- If this is based on an existing project, retain the original creator's attribution and clearly describe your own modifications and learning.
