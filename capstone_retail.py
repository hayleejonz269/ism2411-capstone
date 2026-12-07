"""
ISM2411 Capstone - Retail Store Sales Analysis
Author: Haylee Jones
Date: 12/04/2026

Business Questions:
1. Which product category generates the most revenue?
2. Which months have the highest and lowest sales revenue?
3. Which region generates the highest average revenue per sales record?

AI: Disclosure: Used AI to help understanding project, and re-explain some code
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load

DATA_FILE = "data/capstone_retail.csv"
df = pd.read_csv(DATA_FILE)

print("Raw shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nDATA information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\n Descriptive statistics:")
print(df.describe())


# Cleaning Plan: 
# The original dataset contains 5000 rows and 6 columns.
# Column names have spaces and capital letters.
# There are 17 missing order dates.
# There are 134 missing regions.
# There are 107 missing quantities.
# Unit prices are stored as text with dollar signs.
# Order dates need to be converted to dates.
# The maximum quantity of 9999 appears unrealistic.
# Need to check for any duplicates, negative prices,
# invalid dates, and category spelling errors.

# 2. CLEAN

# Standardize column names to make them easier to use.
df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nStandardized column names:")
print(df.columns.tolist())

# Check for duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Check product categories for spelling errors.
print("\nProduct categories:")
print(df["product_category"].value_counts())

# Check region names.
print("\nRegions:")
print(df["region"].value_counts())

# Check customer segments.
print("\nCustomer segments:")
print(df["customer_segment"].value_counts())

# Remove duplicate rows to avoid counting the sales twice.
df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

# Remove extra spaces and standardize capitalization.
df["product_category"] = df["product_category"].str.strip().str.title()

# Correct misspleled product categories.
df["product_category"] = df["product_category"].replace(
    {"Electronix": "Electronics", "Furnitu Re": "Furniture"}
)

print("\nCleaned product categories:")
print(df["product_category"].value_counts())

# Replace missing regions with Unknown to keep sales data.
df["region"] = df["region"].fillna("Unknown")

print("\nUpdated regions:")
print(df["region"].value_counts())

# Convert order dates from text to datetime.
# Mixed format allows different valid date formats.
df["order_date"] = pd.to_datetime(
    df["order_date"], format="mixed", errors="coerce"
)

print("\nMissing and invalid dates:")
print(df["order_date"].isnull().sum())

# Remove rows without valid dates because we need
# accurate dates to analyze monthly sales.
df = df.dropna(subset=["order_date"])

print("\nShape after fixing dates:")
print(df.shape)

# Remove dollar signs and commas so prices can
# be used in mathematical calculations.
df["unit_price"] = df["unit_price"].str.replace(
    "$", "", regex=False
)

df["unit_price"] = df["unit_price"].str.replace(
    ",", "", regex=False
).astype(float)

print("\nUnit price statistics:")
print(df["unit_price"].describe())

# Check negative prices, which represent returns.
print("\nNumber of returns:")
print((df["unit_price"] < 0).sum())

# Inspect quantities for unrealisitc values.
print("\nQuantity statistics:")
print(df["quantity_sold"].describe())

print("\nQuantity counts:")
print(df["quantity_sold"].value_counts().sort_index())

print(df["quantity_sold"].value_counts().sort_index())

# Exclude returns because the analysis focuses on sales.
df = df[df["unit_price"] >= 0]

print("\nShape after removing returns:")
print(df.shape)

# Remove unrealistic quantities of 9999.
df = df[df["quantity_sold"] != 9999]

# Remove zero quantities because no products were sold.
df = df[df["quantity_sold"] != 0]

print("\nShape after removing unrealistic quantities:")
print(df.shape)

# Removing missing quantities with the median to keep sales records.
df["quantity_sold"] = df["quantity_sold"].fillna(
df["quantity_sold"].median()
)

# Convert quantities to whole numbers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Verify the cleaned dataset.
print("\nFinal clean shape:")
print(df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nRemaining duplicate rows:")
print(df.duplicated().sum())

print("\nCleaned data information:")
df.info()

print("\nCleaned descriptive statistics:")
print(df.describe())

# 3. DERIVED COLUMNS

# Calculate revenue.
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# Extract the month from the order date.
df["month"] = df["order_date"].dt.month

# Extract the quarter from the order date.
df["quarter"] = df["order_date"].dt.quarter

print("\nDerived columns:")
print(df.head())

print("\nUpdated shape:")
print(df.shape)

# 4. DESCRIPTIVE SUMMARY

# Calculate total sales revenue.
print("\nTotal revenue:")
print(round(df["revenue"].sum(), 2))

# Calculate total units sold.
print("\nTotal units sold:")
print(df["quantity_sold"].sum())

# Calculate average revenue per sales record.
print("\nAverage revenue per sales record:")
print(round(df["revenue"].mean(), 2))

# Summarize the numerical columns.
print("\nDescriptive summary:")
print(df[["unit_price", "quantity_sold", "revenue"]].describe().round(2))


# 5. BUSINESS QUESTION 1.
# Which product category generates the most revenue?

category_revenue = df.groupby("product_category")["revenue"].sum()

category_revenue = category_revenue.sort_values(ascending=False)

print("\nRevenue by product category:")
print(category_revenue.round(2))

# Create a bar chart showing revenue by product category.
plt.figure(figsize=(10, 6))

category_revenue.plot(kind="bar", color="steelblue")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

# Save the chart before showing it.
plt.savefig("charts/category_revenue.png")
plt.show()

# Interpretation: 
# Electronics generated the highest revenue at $830,518.13,
# making up about 41% of the total revenue.
# Toys generated the lowest revenue at $49,205.46
# The business should focus on keeping electronics in stock
# and consider ways to improve toy sales.

# 6. BUSINESS QUESTION 2
# Which months have the highest and lowest sales revenue?

monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nRevenue by month:")
print(monthly_revenue.round(2))

print("\nHighest revenue month:")
print(monthly_revenue.idxmax())

print("\nLowest revenue month:")
print(monthly_revenue.idxmin())

# Create a line graph showing monthly revenue.
plt.figure(figsize=(10, 6))

monthly_revenue.plot(kind="line", marker="o", color="green")

plt.title("Monthly Sales Revenue in 2025")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.tight_layout()

# Save chart before showing it.
plt.savefig("charts/monthly_revenue.png")
plt.show()

# Interpretation:
# December had the highest revenue at $216,243.15.
# January had the lowest revenue at $123,576.64.
# Revenue generally increased toward the end of the year.
# This might be related to holiday shopping.
# The business should prepare more inventory for the 
# end of the year and consider promotions in January.

# 7. BUSINESS QUESTION 3
# Which region generates the highest average revenue per sales record?

# Exclude unknown regions from the regional comparison.
known_regions = df[df["region"] != "Unknown"]

# Calculate average revenue for each region.
region_revenue = known_regions.groupby("region")["revenue"].mean()


region_revenue = region_revenue.sort_values(ascending=False)

print("\nAverage revenge by region:")
print(region_revenue.round(2))

print("\nHighest average revenue region:")
print(region_revenue.idxmax())

# Create a bar chart showing average revenue by region.
plt.figure(figsize=(8,5))

region_revenue.plot(kind="bar", color="purple")

plt.title("Average Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Average Revenue per Sales Record ($)")
plt.xticks(rotation=0)
plt.tight_layout()

# Save the chart before displaying it.
plt.savefig("charts/region_revenue.png")
plt.show()

# Interpretation:
# West had the highest average revenue $482.75.
# East had the lowest average revenue at #374.45
# West generated $108.30 more per sales record than East.
# The business should study what is working in the West
# and consider using similar sales strategies in the East.

# 8. SAVE CLEAN DATA

# Save the cleaned dataset as a new CSV file.
df.to_csv("data/clean_retail.csv", index=False)

print("\nClean CSV saved successfully!")

# Reload the cleaned dataset to verify it was saved.
clean_df = pd.read_csv("data/clean_retail.csv")

print("\nSaved dataset shape:")
print(clean_df.shape)

print("\nSaved dataset information:")
clean_df.info()