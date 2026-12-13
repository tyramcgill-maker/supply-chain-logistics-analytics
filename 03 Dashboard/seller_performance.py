import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

dashboard = Path(__file__).resolve().parent
project = dashboard.parent

database = project / "02 Processed Data" / "supply_chain.db"

# Retrieve saved SQL query
query = (
    project / "05 SQL Queries" /
    "07_seller_performance.sql"
).read_text()

with sqlite3.connect(database) as connection:
    data = pd.read_sql_query(query, connection)

# Shorten seller IDs for readability
data["seller"] = data["seller_id"].str[:10] + "..."

data = data.sort_values("delivered_orders")

# Customize chart
plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(10, 6))
fig.set_facecolor("#15121C")
ax.set_facecolor("#251A35")

bars = ax.barh(
    data["seller"],
    data["delivered_orders"],
    color="#B693F5"
)

bars[-1].set_color("#FF69B4")

ax.bar_label(bars, padding=5)
ax.set_xlim(0, data["delivered_orders"].max() * 1.2)
ax.set_xlabel("Delivered Orders")
ax.set_ylabel("Seller ID")
ax.set_title("Top 10 Sellers by Delivered Orders")

plt.savefig(
    dashboard / "seller_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print(data)
print("Seller performance chart created!")