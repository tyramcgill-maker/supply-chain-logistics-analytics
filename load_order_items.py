import pandas as pd
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent

raw_data = project / "01 Raw Data"
database = project / "02 Processed Data" / "supply_chain.db"

if not database.is_file():
    raise FileNotFoundError(database)

items = pd.read_csv(
    raw_data / "olist_order_items_dataset.csv"
)

with sqlite3.connect(database) as connection:
    items.to_sql("order_items", connection,
                 if_exists="fail", index=False)

print("Order items successfully imported!")
print("Total order items:", len(items))