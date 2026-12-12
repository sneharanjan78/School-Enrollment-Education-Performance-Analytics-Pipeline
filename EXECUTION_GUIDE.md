# Execution Guide — Data Engineering Components

This guide covers only the non-visualization parts of the project.

## 1. Install dependencies

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
```

PySpark also requires a compatible Java installation.

## 2. Run the complete demo

From the project root:

```bash
python run_demo.py
```

The demo executes `medallion_pandas.py` followed by `spark_analytics.py` and prints a status summary.

## 3. Run components separately

```bash
python medallion_pandas.py
python spark_analytics.py
```

## 4. Optional local scheduling

```bash
python pipeline_scheduler.py
```

The scheduler runs the Pandas pipeline once immediately, then schedules it daily at 06:00 while the process is active. Stop it with `Ctrl+C`. It is not Apache Airflow.

## 5. Expected generated outputs

- `medallion_architecture/bronze/enrollment_data.parquet`
- `medallion_architecture/silver/enrollment_clean.parquet`
- `medallion_architecture/gold/enrollment_trends.parquet`
- `medallion_architecture/gold/school_performance.parquet`
- `medallion_architecture/gold/demographics.parquet`
- `spark_analytics/enrollment_trends_spark.csv`
- `spark_analytics/school_performance_spark.csv`

Power BI, dashboard creation, visualization exports, Airflow and Databricks are outside the scope of this repository version.
