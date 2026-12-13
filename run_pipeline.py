import pandas as pd
import sqlite3
import subprocess
import sys

from pathlib import Path
from datetime import datetime
from tempfile import TemporaryDirectory
from contextlib import closing

# Locate project files
project = Path(__file__).resolve().parent
raw_data = project / "01 Raw Data"
database = project / "02 Processed Data" / "supply_chain.db"
dashboard = project / "03 Dashboard"

# Create the database folder if it does not exist
database.parent.mkdir(parents=True, exist_ok=True)

# Define the datasets to import
datasets = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv"
}

print("SUPPLY CHAIN DATA PIPELINE")
print("Started:", datetime.now())
print("-" * 40)

# Refresh data in a temporary database first
with TemporaryDirectory() as temp:

    staging = Path(temp) / "staging.db"

    with closing(sqlite3.connect(database)) as live:
        with closing(sqlite3.connect(staging)) as connection:

            # Preserve existing database contents
            live.backup(connection)

            for table, filename in datasets.items():

                data = pd.read_csv(raw_data / filename)

                if data.empty:
                    raise ValueError(f"{filename} is empty")

                data.to_sql(
                    table,
                    connection,
                    if_exists="replace",
                    index=False
                )

                print(f"{table}: {len(data):,} records loaded")

            # Perform data quality checks
            query = (
                project / "05 SQL Queries" /
                "10_data_quality_check.sql"
            ).read_text()

            quality = pd.read_sql_query(query, connection)

            print("\nDATA QUALITY REPORT")
            print(quality.to_string(index=False))

            # Allow known missing delivery dates
            critical = quality[
                quality["quality_check"] != "Missing delivery dates"
            ]

            if (critical["issues"] > 0).any():
                raise ValueError("Data quality validation failed")

            # Back up the current database
            backup = database.with_name("supply_chain_backup.db")

            with closing(sqlite3.connect(backup)) as backup_db:
                live.backup(backup_db)

            # Publish validated data
            connection.backup(live)

print("\nDatabase successfully refreshed!")

# Regenerate the main dashboard
subprocess.run(
    [sys.executable, str(dashboard / "main_dashboard.py")],
    check=True
)

print("-" * 40)
print("PIPELINE COMPLETED SUCCESSFULLY")
print("Finished:", datetime.now())