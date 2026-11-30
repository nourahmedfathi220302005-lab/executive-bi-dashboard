import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/retail_sales.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df


df = load_data()

st.title("Retail Sales BI Dashboard")
st.write("Interactive dashboard using Streamlit, Plotly, and OLAP operations.")

# Sidebar filters (Slice & Dice)
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique()),
)

categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique()),
)

min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()
date_range = st.sidebar.date_input("Date Range", value=(min_date, max_date))

# Apply filters
filtered = df.copy()
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
else:
    filtered = filtered.iloc[0:0]

if categories:
    filtered = filtered[filtered["Category"].isin(categories)]
else:
    filtered = filtered.iloc[0:0]

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (filtered["Order_Date"].dt.date >= start_date)
        & (filtered["Order_Date"].dt.date <= end_date)
    ]

# Empty-state check
if filtered.empty:
    st.warning("No data matches the selected filters. Please change your filter selection.")
    st.stop()

# KPIs with deltas / target comparison
total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
total_qty = filtered["Quantity"].sum()
margin = (total_profit / total_sales * 100) if total_sales > 0 else 0

avg_sales_all = df["Sales"].sum() / max(df["Month"].nunique(), 1)
target_margin = 20.0

c1, c2, c3, c4 = st.columns(4)
c1.metric(
    "Total Sales",
    f"${total_sales:,.0f}",
    delta=f"{total_sales - avg_sales_all:+,.0f} vs avg monthly",
)
c2.metric(
    "Total Profit",
    f"${total_profit:,.0f}",
    delta=f"{margin:.1f}% margin",
)
c3.metric(
    "Profit Margin",
    f"{margin:.1f}%",
    delta=f"{margin - target_margin:+.1f}% vs 20% target",
)
c4.metric(
    "Quantity Sold",
    f"{total_qty:,}",
    delta=f"{len(filtered)} orders",
)

# Automated insight
top_cat = filtered.groupby("Category")["Sales"].sum().idxmax()
top_reg = filtered.groupby("Region")["Sales"].sum().idxmax()
st.info(f"Insight: Top category is **{top_cat}** and top region is **{top_reg}** in the current view.")

# Visual 1: Trend (Roll-up by Month)
trend_df = filtered.groupby("Month", as_index=False)["Sales"].sum().sort_values("Month")
fig_trend = px.line(trend_df, x="Month", y="Sales", markers=True, title="Sales Trend by Month")
st.plotly_chart(fig_trend, width="stretch")

col1, col2 = st.columns(2)

# Visual 2: Comparison by Category
with col1:
    cat_df = filtered.groupby("Category", as_index=False)["Sales"].sum()
    fig_cat = px.bar(cat_df, x="Category", y="Sales", color="Category", title="Sales by Category")
    st.plotly_chart(fig_cat, width="stretch")

# Visual 3: Relationship (Sales vs Profit) & Drilldown by Product
with col2:
    fig_rel = px.scatter(
        filtered,
        x="Sales",
        y="Profit",
        color="Category",
        size="Quantity",
        hover_name="Product",
        title="Sales vs Profit by Product",
    )
    st.plotly_chart(fig_rel, width="stretch")

# Filtered table + CSV download
st.subheader("Filtered Data")
st.dataframe(filtered, width="stretch")

st.download_button(
    label="Download Filtered CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_retail_sales.csv",
    mime="text/csv",
)