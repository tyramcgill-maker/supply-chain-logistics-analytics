import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

dashboard = Path(__file__).resolve().parent
project = dashboard.parent

database = project / "02 Processed Data" / "supply_chain.db"

# Reuse our saved SQL query
query = (
    project / "05 SQL Queries" /
    "08_customer_satisfaction.sql"
).read_text()

with sqlite3.connect(database) as connection:
    data = pd.read_sql_query(query, connection)

# Customize chart
plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(8, 5))
fig.set_facecolor("#15121C")
ax.set_facecolor("#251A35")

colors = [
    "#FF69B4" if label == "Late Delivery"
    else "#B693F5"
    for label in data["delivery_performance"]
]

bars = ax.bar(
    data["delivery_performance"],
    data["average_rating"],
    color=colors,
    width=0.5
)

ax.bar_label(bars, fmt="%.2f", padding=5)
ax.set_ylim(0, 5.5)
ax.set_ylabel("Average Customer Rating")
ax.set_title("Customer Satisfaction by Delivery Performance")

plt.savefig(
    dashboard / "customer_satisfaction.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print(data)
print("Customer satisfaction chart created!")