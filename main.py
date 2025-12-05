import pandas as pd

#import os
#print(os.getcwd())

#STEP 1 — Extract (Load CSV into Pandas)

df = pd.read_csv("sales.csv")
#print(df.head())
print(df.to_string()) 

#STEP 2 — Clean the Data

# calculate category wise sum of prices
category_sales = df.groupby("category")["price"].sum()
print(category_sales)

# Handle Missing Prices -Fill category-wise average price:
df["price"] = df.groupby("category")["price"].transform(
    lambda x: x.fillna(x.mean())
)


# Replace missing quantity with median
df["quantity"] = df["quantity"].fillna(df["quantity"].median())

# Remove duplicates
df.drop_duplicates(inplace=True)

#Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

#print(df.to_string()) 


#STEP 3 — Transform the Data

#Create new column: total_amount

df["total_amount"] = df["price"] * df["quantity"]

#Add category-wise average price
df["category_avg"] = df.groupby("category")["price"].transform("mean")

#Monthly sales summary
monthly_sales = df.groupby(df["order_date"].dt.to_period("M"))["total_amount"].sum()
print(monthly_sales)

#Region-wise total sales
region_sales = df.groupby("region")["total_amount"].sum()
print(region_sales)

print(df.to_string()) 

#STEP 4 — Load to MySQL

#using pymysql method
from load_transformed import load_to_mysql
load_to_mysql(df)


#using SQLAlchemy+PYMYSQL method
# from load_tranformedsqlalchemy import load_to_mysql
# load_to_mysql(df)

