# Supply Chain & Logistics Analytics

**Developed by Tyra McGill | Data Analytics & Engineering Portfolio**

## Project Overview

An end-to-end data analytics and engineering project analyzing historical Brazilian e-commerce data from Olist to evaluate logistics efficiency, delivery performance, shipping costs, seller activity, and customer satisfaction.

## Tools & Technologies

- Python
- SQL
- SQLite
- Pandas
- Matplotlib
- Visual Studio Code

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 |
| Delivery completion rate | 97.02% |
| Average delivery time | 12.56 days |
| Cancellation rate | 0.63% |
| Late delivery rate | 6.77% |
| On-time delivery rate | 93.23% |

## Data Engineering Process

- Extracted four raw CSV datasets.
- Loaded structured data into a relational SQLite database.
- Developed 11 reusable SQL queries.
- Performed data quality validation.
- Created an on-demand automated data pipeline with staging and database backups.
- Generated customized visualizations and a consolidated KPI dashboard.

## Data Quality Findings

Identified eight orders marked as delivered without recorded customer delivery dates. These records were retained for order-volume analysis but excluded from delivery-time calculations.

## Business Objectives

- Identify opportunities to improve delivery efficiency.
- Evaluate regional logistics performance.
- Analyze the relationship between delivery delays and customer satisfaction.
- Identify high-volume sellers.
- Monitor shipping costs and operational performance.

## Dashboard

The dashboard is generated programmatically using Python and SQL, allowing performance metrics to be recalculated when the source data is refreshed.
![Supply Chain Dashboard](03%20Dashboard/main_dashboard.png)
## Future Enhancements

- Interactive business intelligence dashboard.
- Cloud-based data storage.
- Scheduled pipeline execution.
- Integration with additional data sources.

## Data Source

Olist Brazilian E-Commerce Public Dataset.
## How to Run This Project

1. Clone or download this repository.
2. Download the Olist Brazilian E-Commerce dataset:
   https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
3. Create a folder named `01 Raw Data` and place the CSV files inside.
4. Open the project in Visual Studio Code.
5. Create and activate a Python virtual environment.
6. Install the required Python libraries:

   `python -m pip install -r requirements.txt`

7. Run the automated pipeline:

   `python run_pipeline.py`

The pipeline refreshes the SQLite database, performs data quality validation, creates a database backup, and generates the dashboard automatically.

## Project Architecture

Raw CSV Data → Python Ingestion → SQLite Database → Data Validation → SQL Analysis → Dashboard

## Reproducibility

Raw datasets, local databases, and virtual environments are excluded from this repository. The pipeline generates the database and dashboard locally.

Tested on macOS using Python 3.15.3.