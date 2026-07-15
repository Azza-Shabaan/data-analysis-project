import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

df= pd.read_excel("new_mysales.xlsx")
pd.set_option("display.max_rows",None)
pd.set_option("display.max_columns",None)
pd.set_option("display.width",None)
# print(df)

# print(df.shape)
# print(df.info())
# print(df.describe(include= "all").T)

df.columns = df.columns.str.strip().str.replace(" ","_").str.title()
# print(df.columns)
text_columns= ('Order_Id', 'Customer_Id', 'Category', 'Product', 'Region', 'City', 'Payment_Method')
for column in text_columns:
    df[column]= df[column].astype(str).str.strip()
    df[column]= df[column].replace("nan", np.nan)
    df[column]= df[column].str.title()
# print(df)

df["Order_Date"]= pd.to_datetime(df["Order_Date"], errors= "coerce")
df["Quantity"]= pd.to_numeric(df["Quantity"], errors= "coerce").astype("Int64")
df["Price"]= pd.to_numeric(df["Price"], errors= "coerce")
# print(df)

df["Price"]= df.groupby("Product")["Price"].transform(lambda x:x.fillna(x.median()))
# print(df["Price"])
df["Price"]= df["Price"].fillna(df["Price"].median())
# print(df["Price"])
df = df.dropna(subset= ["Order_Date", "Quantity"])
# print(df)

dup_order_id= df[df.duplicated(subset= ["Order_Id"])]
# print(dup_order_id)
 
df= df.drop_duplicates(subset= ["Order_Id"],keep= "first")
# print(df[df.duplicated()])
df["Total"]= df["Price"] * df["Quantity"]
# print(df)
df["Order_Year"]= df["Order_Date"].dt.year
# print(df["Order_Year"])
df["Order_Month"]= df["Order_Date"].dt.to_period("M")
# print(df)
cat_rev= df.groupby("Category").agg(revenue= ("Total", "sum"), items= ("Quantity", "sum")).sort_values("revenue", ascending= False).reset_index()
# print(cat_rev)

prod_rev= df.groupby("Product").agg(revenue= ("Total", "sum"), items= ("Quantity", "sum")).sort_values("revenue", ascending= True).reset_index()
# print(Prod_rev.head(7))
mon_rev= df.groupby("Order_Month").agg(Sales= ("Total", "sum"), Sales_Quantity= ("Quantity", "sum")).sort_values("Sales", ascending= False).reset_index()
# print(mon_rev)
daily_rev= df.groupby("Order_Date").agg(Sales= ("Total", "sum")).reset_index()
# print(daily_rev)

pay_counts= df["Payment_Method"].value_counts().reset_index()
# print(pay_counts)

plt.figure(figsize= (5,7))
plt.bar(cat_rev["Category"], cat_rev["revenue"])
plt.title("REVENUE BY CATEGORY")
plt.xlabel("CATEGORY")
plt.ylabel("REVENUE")
plt.xticks(rotation= 45)
plt.tight_layout()
plt.show()

plt.figure(figsize= (10,5))
plt.plot(daily_rev["Order_Date"], daily_rev["Sales"], marker= "o")
plt.xticks(rotation= 40)
plt.xlabel("Order_Date")
plt.ylabel("Sales")
plt.tight_layout()
plt.title("DAILY REVENUE")
plt.show()

# df.to_excel("new_mysales_cleaned.xlsx",index= False)
# cat_rev.to_csv("report_of_category_revenue.csv")