import pandas as pd
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent

raw_data = project / "01 Raw Data"
database = project / "02 Processed Data" / "supply_chain.db"

if not database.is_file():
    raise FileNotFoundError(database)

reviews = pd.read_csv(
    raw_data / "olist_order_reviews_dataset.csv"
)

with sqlite3.connect(database) as connection:
    reviews.to_sql("order_reviews", connection,
                   if_exists="fail", index=False)

print("Customer reviews successfully imported!")
print("Total reviews:", len(reviews))