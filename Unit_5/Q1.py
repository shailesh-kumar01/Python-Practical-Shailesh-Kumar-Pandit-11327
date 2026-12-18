# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-02", "South", "Books", "Python Book", 2, 400],
    [1003, "2026-01-03", "East", "Clothing", "T-Shirt", 5, 300],
    [1004, "2026-01-04", "West", "Electronics", "Keyboard", 2, 900],
    [1005, "2026-01-05", "North", "Books", "Data Book", np.nan, 600],
    [1006, "2026-01-06", "South", "Clothing", "Jeans", 2, np.nan],
    [1007, "2026-01-07", "East", "Electronics", "USB Drive", 4, 250],
    [1008, "2026-01-08", "West", "Books", "AI Book", 1, 700],
    [1009, "2026-01-09", "North", "Clothing", "Shirt", 3, 450],
    [1010, "2026-01-10", "South", "Electronics", "Headphones", 2, 1200],
    [1011, "2026-01-11", "East", "Books", "Python Notes", 4, 200],
    [1012, "2026-01-12", "West", "Clothing", "Jacket", 1, 1500],
    [1013, "2026-01-13", "North", "Electronics", "Mouse", 3, 500],
    [1014, "2026-01-14", "South", "Books", "SQL Book", 2, 550],
    [1015, "2026-01-15", "East", "Clothing", "Shoes", 2, 1000],
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-02", "South", "Books", "Python Book", 2, 400]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
print("Original data:\n", df)
print("\nMissing values before cleaning:\n", df.isna().sum())

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

units = df["Units_Sold"].rename("Units_Sold")
price = df["Unit_Price"].rename("Unit_Price")
df["Total_Sales"] = units * price

print("\nCleaned data:\n", df)
print("\nUsing loc:\n", df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])
print("\nUsing iloc:\n", df.iloc[:5, :])
print("\nRegion summary:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
