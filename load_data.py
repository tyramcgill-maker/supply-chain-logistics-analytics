import pandas as pd
import sqlite3
from pathlib import Path

# Locate project files
project = Path(__file__).resolve().parent
raw_data = project / "01 Raw Data"

# Locate the existing database
database = project / "02 Processed Data" / "supply_chain.db"

if not database.is_file():
    raise FileNotFoundError(database)

# Extract the orders dataset
orders = pd.read_csv(raw_data / "olist_orders_dataset.csv")

# Load data into SQLite
with sqlite3.connect(database) as connection:
    orders.to_sql("orders", connection,
                  if_exists="fail", index=False)

# Display results
print("Orders successfully imported!")
print("Total orders:", len(orders))
print(orders.head())