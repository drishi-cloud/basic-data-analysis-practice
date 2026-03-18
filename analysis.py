# -*- coding: utf-8 -*-
"""
Created on Wed Mar 18 11:05:21 2026

@author: Drishi
"""

import pandas as pd


df = pd.read_csv("sales_data.csv")

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())

# Basic info
print("\nDataset info:")
print(df.info())

# Basic statistics
print("\nSummary statistics:")
print(df.describe())

# Group by category and calculate total sales
if 'Category' in df.columns and 'Sales' in df.columns:
    category_sales = df.groupby('Category')['Sales'].sum()
    print("\nSales by Category:")
    print(category_sales)

# Find top 5 entries based on Sales
if 'Sales' in df.columns:
    top_sales = df.sort_values(by='Sales', ascending=False).head(5)
    print("\nTop 5 Sales:")
    print(top_sales)

print("\nBasic data analysis completed.")