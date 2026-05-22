import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Title
st.title("E-Commerce Sales Dashboard")

# Load Data
df = pd.read_csv("data/Cleaned_Superstore.csv")

# =========================
# KPIs
# =========================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()

# Display KPIs
st.metric("Total Sales", f"${total_sales:,.2f}")
st.metric("Total Profit", f"${total_profit:,.2f}")
st.metric("Total Orders", total_orders)

# =========================
# Monthly Sales
# =========================

df['Month'] = pd.to_datetime(df['Order Date']).dt.to_period('M')

monthly_sales = df.groupby('Month')['Sales'].sum()

fig, ax = plt.subplots()

monthly_sales.plot(ax=ax)

plt.title("Monthly Revenue Trend")

st.pyplot(fig)

# =========================
# Top Products
# =========================

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

fig2, ax2 = plt.subplots()

top_products.plot(kind='bar', ax=ax2)

plt.title("Top Products")

st.pyplot(fig2)

# =========================
# Raw Data
# =========================

st.subheader("Dataset Preview")

st.dataframe(df.head())

st.sidebar.header("Filters")

region = st.sidebar.selectbox(
    "Select Region",
    df['Region'].unique()
)

filtered_df = df[df['Region'] == region]

filtered_df.to_csv("reports/filtered_report.csv", index=False)

st.success("Report Exported Successfully")


csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Report",
    data=csv,
    file_name='sales_report.csv',
    mime='text/csv'
)