import pandas as pd
import matplotlib.pyplot as plt

#Load Cleaned Data
df = pd.read_csv("data/Cleaned_Superstore.csv")


total_sales= df['Sales'].sum()
total_profit = df['Profit'].sum()
total_order= df['Order ID'].nunique()
average_order_value = total_sales/total_order

print("=====SALES KPI======")
print("Total Sales: ", total_sales)
print("Total Profit: ", total_profit)
print("Total Order: ", total_order)
print("Average Order Value: ", average_order_value)


#TOP Customers

top_customers= df.groupby('Customer Name') ['Sales'].sum().sort_values(ascending=False).head(10)
print("\n====Top Customers=====")
print(top_customers)

#TOP Products

top_products = df.groupby('Product Name').sum().sort_values(ascending=False).head(10)
print("\n====Top Products=====")
print(top_products)


#Monthly Sales

df['Month']= pd.to_datetime(df['Order Date']).dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()

print("\n====Monthly Sales=====")
print(monthly_sales)


#Visualisation

monthly_sales.plot(kind='line', figsize=(10,5))

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(True)
plt.show()

#Top Products Chart

top_products.plot(kind='bar', figsize=(12,5))

plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()

#Category Wise Sales

category_sales = df.groupby('Category')['Sales'].sum()
category_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Category Sales")
plt.ylabel("")

plt.show()

