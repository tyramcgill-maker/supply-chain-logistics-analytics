import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

dashboard = Path(__file__).resolve().parent
project = dashboard.parent

database = project / "02 Processed Data " / "supply_chain.db"

query = (
    project / "05 SQL Queries" /
    "09_geographic_performance.sql"
).read_text()

with sqlite3.connect(database) as connection:
    data = pd.read_sql_query(query, connection)

# Select the 10 states with the longest delivery times
data = data.nlargest(10, "average_delivery_days")
data = data.sort_values("average_delivery_days")

# Customize visualization
plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(9, 6))
fig.set_facecolor("#15121C")
ax.set_facecolor("#251A35")

bars = ax.barh(
    data["state"],
    data["average_delivery_days"],
    color="#B693F5"
)

bars[-1].set_color("#FF69B4")

ax.bar_label(bars, fmt="%.2f", padding=5)
ax.set_xlim(0, data["average_delivery_days"].max() * 1.2)
ax.set_xlabel("Average Delivery Days")
ax.set_ylabel("Brazilian State")
ax.set_title("Top 10 States With Longest Delivery Times")

plt.savefig(
    dashboard / "geographic_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print(data)
print("Geographic performance chart created!")