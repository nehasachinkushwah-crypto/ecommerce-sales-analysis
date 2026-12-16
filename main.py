"""
E-commerce Sales Analysis
Beginner-friendly Python project using pandas and matplotlib.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def load_data():
    df = pd.read_csv(DATA_FILE)
    df["Date"] = pd.to_datetime(df["Date"])
    df["Revenue"] = df["Unit_Price"] * df["Quantity"]
    return df

def analyze_sales(df):
    print("\n===== E-COMMERCE SALES SUMMARY =====")
    print(f"Total orders: {len(df)}")
    print(f"Total units sold: {df['Quantity'].sum()}")
    print(f"Total revenue: Rs. {df['Revenue'].sum():,.2f}")
    print(f"Average order revenue: Rs. {df['Revenue'].mean():,.2f}")

    print("\nRevenue by category:")
    print(df.groupby("Category")["Revenue"].sum().sort_values(ascending=False))

    print("\nTop 5 products by revenue:")
    print(df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(5))

    print("\nRevenue by city:")
    print(df.groupby("City")["Revenue"].sum().sort_values(ascending=False))

def create_charts(df):
    category_sales = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
    category_sales.plot(kind="bar", title="Revenue by Category", xlabel="Category",
                        ylabel="Revenue (Rs.)", rot=25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_category.png")
    plt.close()

    monthly_sales = df.set_index("Date").resample("ME")["Revenue"].sum()
    monthly_sales.plot(kind="line", marker="o", title="Monthly Revenue",
                       xlabel="Month", ylabel="Revenue (Rs.)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_revenue.png")
    plt.close()

    city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
    city_sales.plot(kind="bar", title="Revenue by City", xlabel="City",
                    ylabel="Revenue (Rs.)", rot=0)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_city.png")
    plt.close()

    print(f"\nCharts saved in: {OUTPUT_DIR}")

def main():
    df = load_data()
    analyze_sales(df)
    create_charts(df)

if __name__ == "__main__":
    main()
