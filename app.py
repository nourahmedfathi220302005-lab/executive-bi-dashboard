import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Retail Sales BI Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("retail_sales_dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    df["Age Group"] = pd.cut(
        df["Age"],
        bins=[0, 24, 34, 44, 54, 120],
        labels=["18-24", "25-34", "35-44", "45-54", "55+"],
        include_lowest=True,
    ).astype(str)
    return df

df = load_data()

st.title("Retail Sales BI Dashboard (OLAP + Plotly + Streamlit)")
st.caption("Interactive BI dashboard analyzing retail sales from Kaggle across product categories, customer demographics, and time.")

# --- Sidebar OLAP Filters (Slice & Dice) ---
st.sidebar.header("OLAP Filters")

categories = sorted(df["Product Category"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Product Category", options=categories, default=categories
)

genders = sorted(df["Gender"].dropna().unique().tolist())
selected_genders = st.sidebar.multiselect(
    "Gender", options=genders, default=genders
)

age_groups = ["18-24", "25-34", "35-44", "45-54", "55+"]
available_ages = [g for g in age_groups if g in df["Age Group"].unique()]
selected_ages = st.sidebar.multiselect(
    "Age Group", options=available_ages, default=available_ages
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()
date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
else:
    start_date, end_date = pd.to_datetime(min_date), pd.to_datetime(max_date)

filtered_df = df[
    (df["Product Category"].isin(selected_categories))
    & (df["Gender"].isin(selected_genders))
    & (df["Age Group"].isin(selected_ages))
    & (df["Date"] >= start_date)
    & (df["Date"] <= end_date)
].copy()

if filtered_df.empty:
    st.warning("No records match the selected filters. Please adjust your filter selection.")
    st.stop()

# --- KPI Cards ---
total_sales = filtered_df["Total Amount"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_transactions = filtered_df["Transaction ID"].nunique()
avg_order_value = total_sales / total_transactions if total_transactions else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Quantity", f"{total_quantity:,}")
col3.metric("Avg Order Value", f"${avg_order_value:,.2f}")
col4.metric("Transactions", f"{total_transactions:,}")

# --- Dynamic Executive Insight ---
top_cat_series = filtered_df.groupby("Product Category")["Total Amount"].sum().sort_values(ascending=False)
top_gender_series = filtered_df.groupby("Gender")["Total Amount"].sum().sort_values(ascending=False)
top_category = top_cat_series.index[0] if not top_cat_series.empty else "N/A"
top_gender = top_gender_series.index[0] if not top_gender_series.empty else "N/A"

st.info(
    f"**Executive Insight:** **{top_category}** leads total sales in the current view, "
    f"with **{top_gender}** customers contributing the highest spending volume."
)

# --- Charts (Roll-up / Drill-down & Multi-dimensional Analysis) ---
c1, c2 = st.columns(2)

with c1:
    monthly_sales = (
        filtered_df.groupby("Month", as_index=False)["Total Amount"]
        .sum()
        .sort_values("Month")
    )
    fig_trend = px.line(
        monthly_sales,
        x="Month",
        y="Total Amount",
        markers=True,
        title="Monthly Sales Trend (Time Roll-up)",
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    cat_sales = (
        filtered_df.groupby("Product Category", as_index=False)["Total Amount"]
        .sum()
        .sort_values("Total Amount", ascending=False)
    )
    fig_cat = px.bar(
        cat_sales,
        x="Product Category",
        y="Total Amount",
        color="Product Category",
        title="Sales by Product Category",
    )
    st.plotly_chart(fig_cat, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    demo_sales = (
        filtered_df.groupby(["Age Group", "Gender"], as_index=False)["Total Amount"]
        .sum()
    )
    fig_demo = px.bar(
        demo_sales,
        x="Age Group",
        y="Total Amount",
        color="Gender",
        barmode="group",
        title="Sales by Age Group & Gender",
    )
    st.plotly_chart(fig_demo, use_container_width=True)

with c4:
    fig_scatter = px.scatter(
        filtered_df,
        x="Price per Unit",
        y="Total Amount",
        color="Product Category",
        size="Quantity",
        hover_data=["Transaction ID", "Gender", "Age", "Date"],
        title="Price per Unit vs. Total Amount",
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# --- Drill-down Data Table & CSV Export ---
st.subheader("Transaction Details (Drill-down View)")
st.dataframe(filtered_df.drop(columns=["Month", "Age Group"]), use_container_width=True)

csv_data = filtered_df.drop(columns=["Month", "Age Group"]).to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="filtered_retail_sales.csv",
    mime="text/csv",
)
