import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Sales Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Sales Analysis Dashboard")
st.write("Interactive Sales Analysis using Streamlit")

# Load Excel file
@st.cache_data
def load_data():
    return pd.read_excel("Sales_Data-1.xlsx", sheet_name="Sales")

df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")

# Region filter
if "Region" in df.columns:
    regions = df["Region"].dropna().unique()
    selected_region = st.sidebar.multiselect(
        "Select Region",
        regions,
        default=list(regions)
    )
    df = df[df["Region"].isin(selected_region)]

# Category filter
if "Category" in df.columns:
    categories = df["Category"].dropna().unique()
    selected_category = st.sidebar.multiselect(
        "Select Category",
        categories,
        default=list(categories)
    )
    df = df[df["Category"].isin(selected_category)]

# KPI calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
total_orders = df["Order ID"].nunique()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹{total_sales:,.2f}")
col2.metric("📈 Total Profit", f"₹{total_profit:,.2f}")
col3.metric("📦 Total Quantity", f"{total_quantity:,.0f}")
col4.metric("🧾 Total Orders", f"{total_orders:,}")

# Profit Margin
profit_margin = (total_profit / total_sales * 100) if total_sales != 0 else 0

st.metric("📊 Profit Margin", f"{profit_margin:.2f}%")

# Sales by Region
st.subheader("🌍 Sales by Region")

if "Region" in df.columns:
    region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    st.bar_chart(region_sales)

# Sales by Category
st.subheader("🏷️ Sales by Category")

if "Category" in df.columns:
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    st.bar_chart(category_sales)

# Top Products
st.subheader("🏆 Top 10 Products")

if "Product" in df.columns:
    product_sales = (
        df.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    st.bar_chart(product_sales)

# Show data
st.subheader("📋 Sales Data")

st.dataframe(df, use_container_width=True)

# Footer
st.write("---")
st.write("Created using Python, Pandas and Streamlit")
