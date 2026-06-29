import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales & Revenue Analysis Dashboard")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file:

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    else:
        df = pd.read_excel(uploaded_file)

else:
    df = pd.read_csv("sales_data.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

df["Date"] = pd.to_datetime(df["Date"])

st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

filtered = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

total_sales = filtered["Quantity"].sum()
total_revenue = filtered["Revenue"].sum()
total_products = filtered["Product"].nunique()

col1,col2,col3 = st.columns(3)

col1.metric("Total Sales", total_sales)
col2.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col3.metric("Products", total_products)

st.divider()

st.subheader("Revenue Trend")

trend = filtered.groupby("Date")["Revenue"].sum().reset_index()

fig = px.line(
    trend,
    x="Date",
    y="Revenue",
    markers=True
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Products")

top = filtered.groupby("Product")["Revenue"].sum().reset_index()

fig2 = px.bar(
    top,
    x="Product",
    y="Revenue",
    color="Revenue"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Sales by Region")

region_sales = filtered.groupby("Region")["Revenue"].sum().reset_index()

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Revenue"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Dataset")

st.dataframe(filtered)