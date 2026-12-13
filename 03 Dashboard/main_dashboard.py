import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# Locate project files
dashboard = Path(__file__).resolve().parent
project = dashboard.parent
database = project / "02 Processed Data" / "supply_chain.db"
queries = project / "05 SQL Queries"

if not database.is_file():
    raise FileNotFoundError(database)

# Brand colors
BLACK = "#15121C"
PLUM = "#251A35"
PURPLE = "#7952A3"
LAVENDER = "#B693F5"
PINK = "#FF69B4"
WHITE = "#F5E9FF"

# Retrieve data from SQLite
with sqlite3.connect(database) as connection:

    kpi = pd.read_sql_query("""
        SELECT
            COUNT(*) AS total_orders,
            ROUND(100.0 * SUM(
                CASE WHEN order_status = 'delivered'
                THEN 1 ELSE 0 END
            ) / COUNT(*), 2) AS delivery_rate,

            ROUND(100.0 * SUM(
                CASE WHEN order_status = 'canceled'
                THEN 1 ELSE 0 END
            ) / COUNT(*), 2) AS cancellation_rate

        FROM orders
    """, connection).iloc[0]

    def get_data(filename):
        query = (queries / filename).read_text()
        return pd.read_sql_query(query, connection)

    delivery = get_data("03_average_delivery_time.sql")
    late = get_data("04_late_delivery_rate.sql")
    reviews = get_data("08_customer_satisfaction.sql")
    geography = get_data("09_geographic_performance.sql")
    sellers = get_data("07_seller_performance.sql")

# Prepare dashboard layout
plt.style.use("dark_background")

fig = plt.figure(figsize=(18, 12))
fig.set_facecolor(BLACK)

layout = fig.add_gridspec(
    3, 10,
    height_ratios=[0.65, 2, 2],
    hspace=0.45,
    wspace=0.8,
    top=0.86,
    bottom=0.09,
    left=0.07,
    right=0.96
)

# Dashboard header
fig.text(
    0.07, 0.95,
    "SUPPLY CHAIN & LOGISTICS ANALYTICS",
    fontsize=25, color=WHITE, weight="bold"
)

fig.text(
    0.07, 0.91,
    "Tyra McGill | Olist E-Commerce Performance Analysis",
    fontsize=13, color=LAVENDER
)

# KPI cards
metrics = [
    ("Total Orders", f"{int(kpi['total_orders']):,}"),
    ("Delivery Completion", f"{kpi['delivery_rate']:.2f}%"),
    ("Average Delivery", f"{delivery.iloc[0, 0]:.2f} days"),
    ("Cancellation Rate", f"{kpi['cancellation_rate']:.2f}%"),
    ("Late Delivery Rate", f"{late['late_delivery_rate'].iloc[0]:.2f}%")
]

for i, (label, value) in enumerate(metrics):
    ax = fig.add_subplot(layout[0, i*2:i*2+2])
    ax.set_facecolor(PLUM)
    ax.set_xticks([])
    ax.set_yticks([])

    ax.text(
        0.5, 0.72, label,
        ha="center", fontsize=12, color=WHITE
    )

    ax.text(
        0.5, 0.28, value,
        ha="center", fontsize=23,
        color=LAVENDER if i % 2 == 0 else PINK,
        weight="bold"
    )

    for spine in ax.spines.values():
        spine.set_visible(False)

# Chart 1: Delivery performance
ax1 = fig.add_subplot(layout[1, :5])
ax1.set_facecolor(PLUM)

late_count = int(late["late_deliveries"].iloc[0])
total = int(late["total_deliveries"].iloc[0])

ax1.pie(
    [total - late_count, late_count],
    labels=["On Time", "Late"],
    colors=[LAVENDER, PINK],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.35}
)

ax1.set_title("Delivery Performance", fontsize=16)

# Chart 2: Customer satisfaction
ax2 = fig.add_subplot(layout[1, 5:])
ax2.set_facecolor(PLUM)

colors = [
    PINK if x == "Late Delivery" else LAVENDER
    for x in reviews["delivery_performance"]
]

bars = ax2.bar(
    reviews["delivery_performance"],
    reviews["average_rating"],
    color=colors, width=0.5
)

ax2.bar_label(bars, fmt="%.2f", padding=5)
ax2.set_ylim(0, 5.5)
ax2.set_ylabel("Average Rating")
ax2.set_title("Customer Satisfaction", fontsize=16)

# Chart 3: Geographic performance
ax3 = fig.add_subplot(layout[2, :5])
ax3.set_facecolor(PLUM)

geo = geography.nlargest(
    10, "average_delivery_days"
).sort_values("average_delivery_days")

bars = ax3.barh(
    geo["state"],
    geo["average_delivery_days"],
    color=LAVENDER
)

bars[-1].set_color(PINK)
ax3.bar_label(bars, fmt="%.1f", padding=4)
ax3.set_xlim(0, geo["average_delivery_days"].max() * 1.2)
ax3.set_xlabel("Average Delivery Days")
ax3.set_title("States With Longest Delivery Times", fontsize=16)

# Chart 4: Seller performance
ax4 = fig.add_subplot(layout[2, 5:])
ax4.set_facecolor(PLUM)

sellers = sellers.sort_values("delivered_orders")
labels = sellers["seller_id"].str[:10] + "..."

bars = ax4.barh(
    labels,
    sellers["delivered_orders"],
    color=LAVENDER
)

bars[-1].set_color(PINK)
ax4.bar_label(bars, padding=4)
ax4.set_xlim(0, sellers["delivered_orders"].max() * 1.2)
ax4.set_xlabel("Delivered Orders")
ax4.set_title("Top 10 Sellers", fontsize=16)

# Dashboard footer
fig.text(
    0.07, 0.035,
    "SOURCE: OLIST BRAZILIAN E-COMMERCE DATASET",
    color=LAVENDER, fontsize=10
)

fig.text(
    0.96, 0.035,
    "BUILT WITH PYTHON | SQL | SQLITE",
    color=PINK, fontsize=10, ha="right"
)

# Export completed dashboard
plt.savefig(
    dashboard / "main_dashboard.png",
    dpi=300,
    facecolor=BLACK,
    bbox_inches="tight"
)

plt.close()

print("Supply Chain Dashboard successfully created!")