
import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import load_sales_data


# Page configuration
st.set_page_config(
    page_title="Shoplytics-E-commerce Sales Analytics",
    page_icon="🛒",
    layout="wide"
)


# Load data
try:
    df = load_sales_data()

except Exception as error:
    st.error("Unable to load data from MySQL.")
    st.exception(error)
    st.stop()


# Prepare data
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Revenue from completed sales
sales_df = df[df["TransactionType"] == "Sale"].copy()

total_revenue = sales_df["Revenue"].sum()
total_orders = sales_df["InvoiceNo"].nunique()
total_customers = sales_df["CustomerID"].nunique()
total_products = sales_df["StockCode"].nunique()


# Sidebar
st.sidebar.title("E-commerce Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Sales Overview",
        "Product Analysis",
        "Customer Analysis",
        "Country Analysis"
    ]
)


# Dashboard title
st.title("🛒 Shoplytics -- E-commerce Sales Analytics")

st.write(
    "Analyze sales performance, products, customers, "
    "and country-wise revenue."
)


# KPI cards
st.subheader("Business KPIs")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Total Products",
    f"{total_products:,}"
)


# Monthly revenue chart
st.subheader("Monthly Revenue")

monthly_revenue = (
    sales_df.groupby("YearMonth", as_index=False)["Revenue"]
    .sum()
    .sort_values("YearMonth")
)

monthly_chart = px.line(
    monthly_revenue,
    x="YearMonth",
    y="Revenue",
    markers=True,
    title="Revenue by Month"
)

monthly_chart.update_layout(
    xaxis_title="Month",
    yaxis_title="Revenue",
    hovermode="x unified"
)

st.plotly_chart(
    monthly_chart,
    use_container_width=True
)


# Top 10 products chart
st.subheader("Top 10 Products by Revenue")

product_revenue = (
    sales_df.groupby("Description", as_index=False)["Revenue"]
    .sum()
    .sort_values("Revenue", ascending=False)
    .head(10)
    .sort_values("Revenue")
)

product_chart = px.bar(
    product_revenue,
    x="Revenue",
    y="Description",
    orientation="h",
    title="Top 10 Products"
)

product_chart.update_layout(
    xaxis_title="Revenue",
    yaxis_title="Product"
)

st.plotly_chart(
    product_chart,
    use_container_width=True
)


# Dataset preview
with st.expander("View Sales Dataset"):
    st.dataframe(
        df,
        use_container_width=True
    )
