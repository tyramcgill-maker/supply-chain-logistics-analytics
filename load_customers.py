import pandas as pd
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent

raw_data = project / "01 Raw Data"
database = project / "02 Processed Data" / "supply_chain.db"

if not database.is_file():
    raise FileNotFoundError(database)

customers = pd.read_csv(
    raw_data / "olist_customers_dataset.csv"
)

with sqlite3.connect(database) as connection:
    customers.to_sql("customers", connection,
                     if_exists="fail", index=False)

print("Customers successfully imported!")
print("Total customers:", len(customers))