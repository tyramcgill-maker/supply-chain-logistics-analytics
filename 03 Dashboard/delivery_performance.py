import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

dashboard = Path(__file__).resolve().parent
project = dashboard.parent

database = project / "02 Processed Data" / "supply_chain.db"

if not database.is_file():
    raise FileNotFoundError(database)

# Retrieve delivery performance data
with sqlite3.connect(database) as connection:
    data = pd.read_sql_query("""
        SELECT
            CASE
                WHEN DATE(order_delivered_customer_date) >
                     DATE(order_estimated_delivery_date)
                THEN 'Late'
                ELSE 'On Time'
            END AS performance,
            COUNT(*) AS total
        FROM orders
        WHERE order_status = 'delivered'
        AND DATE(order_delivered_customer_date) IS NOT NULL
        AND DATE(order_estimated_delivery_date) IS NOT NULL
        GROUP BY performance
        ORDER BY performance DESC
    """, connection)

# Create a customized chart
plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(8, 5))
fig.set_facecolor("#15121C")
ax.set_facecolor("#251A35")

ax.pie(
    data["total"],
    labels=data["performance"],
    colors=["#B693F5", "#FF69B4"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.35}
)

ax.set_title(
    "Delivery Performance",
    color="#F5E9FF",
    fontsize=18
)

plt.savefig(
    dashboard / "delivery_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()
print(data)
print("Chart successfully created!")