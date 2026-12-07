#1. The four charts make use of descriptive titles and two well-labeled axis to make their data easy to understand for an unfamiliar audience. The bar charts make comparisons clear, the line chart shows the trend, and the histogram shows the distribution. The titles and labels identify what is being measured.
#2.  - A. South generated $605,454.95, 28.61% above the average regional revenue of $470,758.98.
#    - B. December generated $199,684.11, 26.48% above average monthly revenue of $157,883.43.
#    - C. Mean order size was $409.32 and median was $144.99. The distribution is right-skewed, so the median better represents a typical order. (Sorry! Should've realized that the labs would've helped me with the capstone... thank you for the great semester Dr. Reed! Or to the poor, poor TA grading this...)
#3. The biggest issues were parsing dates before grouping, calculating the percentage above average, and being able to interpret the right-skewed order distribution. Choosing a custom question and chart type also required thinking about what would be useful to a manager.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "clean_sales.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

revenue_by_region = (
    df.groupby("region")["revenue"]
      .sum()
      .reset_index()
      .sort_values("revenue", ascending=False)
)

# This is the seaborn equivalent of the regional matplotlib bar chart.
plt.figure(figsize=(9, 5))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    hue="region",
    palette="viridis",
    legend=False
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig(CHART_DIR / "q1_revenue_by_region.png", dpi=300, bbox_inches="tight")
plt.close()

#The south was the top region, generating $605,454.95 in revenue.

df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.dropna(subset=["order_date"])
      .groupby("month")["revenue"]
      .sum()
      .reindex(range(1, 13), fill_value=0)
)

month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

plt.figure(figsize=(10, 5))
plt.plot(month_names, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(month_names)
plt.tight_layout()
plt.savefig(CHART_DIR / "q2_monthly_trend.png", dpi=300, bbox_inches="tight")
plt.close()

peak_month_number = int(monthly_revenue.idxmax())
peak_month = month_names[peak_month_number - 1]
peak_revenue = monthly_revenue.max()
average_monthly_revenue = monthly_revenue.mean()
percent_above_average = (
    (peak_revenue - average_monthly_revenue) / average_monthly_revenue
) * 100

#The peak month was December, with $199,684.11 in revenue. This was 26.48% above the average monthly revenue.

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"].dropna(), bins=20)
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHART_DIR / "q3_order_distribution.png", dpi=300, bbox_inches="tight")
plt.close()

mean_order_size = df["revenue"].mean()
median_order_size = df["revenue"].median()
print(f"Mean order size: ${mean_order_size:,.2f}")
print(f"Median order size: ${median_order_size:,.2f}")

#The distribution is right-skewed because a smaller number of high-value orders pull the mean above the median, and a business analyst should generally use the median to describe a typical order because it is less easily skewed by outliers.

#Business question: Which product categories generate the most revenue?
#A horizontal bar chart is appropriate because it would be the most organized and readable option.

revenue_by_category = (
    df.groupby("product_category")["revenue"]
      .sum()
      .sort_values(ascending=True)
)

plt.figure(figsize=(10, 6))
plt.barh(revenue_by_category.index, revenue_by_category.values)
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(CHART_DIR / "q4_custom.png", dpi=300, bbox_inches="tight")
plt.close()

region_summary = (
    df.groupby("region")
      .agg(
          total_revenue=("revenue", "sum"),
          order_count=("order_id", "count")
      )
      .reset_index()
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRevenue and order count by region:")
print(region_summary.to_string(index=False))

#South has the most orders (1,465), and the north has the highest average order value at $454.