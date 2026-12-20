# End-to-End Sales Data Cleaning & Aggregation
import pandas as pd
import numpy as np

# 1. Create sales DataFrame
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 101, 105],
    "Date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04",
             "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08",
             "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12",
             "2026-01-13", "2026-01-14", "2026-01-15",
             "2026-01-01", "2026-01-05"],
    "Region": ["North", "South", "East", "West", "North", "South",
              "East", "West", "North", "South", np.nan, "West",
              "East", "North", "South", "North", "North"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing"],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Jacket", "Rice", "Mobile", "Jeans", np.nan,
                "Laptop", "Jeans"],
    "Units_Sold": [5, 10, 20, np.nan, 8, 15, 6, 12, 25,
                   4, 7, 18, 9, np.nan, 30, 5, 8],
    "Unit_Price": [50000, 800, 60, 15000, np.nan, 50, 20000,
                   1200, 45, 50000, 2500, 60, 15000, 900,
                   40, 50000, np.nan]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 3. Convert Date into datetime
df["Date"] = pd.to_datetime(df["Date"])

# 4. Handle missing values
# Numerical columns: median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Categorical columns: mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

print("\nAfter Handling Missing Values:")
print(df)

# 5. Calculate Total Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

# Demonstrate Series data alignment
sales_aligned = units * price
print("\nSeries Arithmetic Result:")
print(sales_aligned)

# 6. Filter using loc
print("\nUsing loc (North Region):")
print(df.loc[df["Region"] == "North",
             ["Order_ID", "Product", "Total_Sales"]])

# 7. Filter using iloc
print("\nUsing iloc (First 5 Rows):")
print(df.iloc[0:5, :])

# 8. Group by Region
print("\nRegion-wise Summary:")
print(df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# 9. Group by Category
print("\nCategory-wise Summary:")
print(df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
))

# 10. Describe numerical columns
print("\nDescriptive Statistics:")
print(df.describe())

print("\nProgram Executed Successfully!")
