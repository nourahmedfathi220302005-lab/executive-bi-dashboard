# Retail Sales BI Dashboard (OLAP + Plotly + Streamlit)

An interactive Executive Business Intelligence dashboard built with **Streamlit** and **Plotly** using the **Kaggle Retail Sales Dataset** (`retail_sales_dataset.csv`) to explore sales performance, customer demographics, and OLAP multidimensional views (*Slice & Dice* and *Roll-up / Drill-down*).

## Live Links
- **Live Deployment URL:** `https://executive-bi-dashboard-ep5ewqhygysio66rk5ivmt.streamlit.app`
- **GitHub Repository:** `https://github.com/nourahmedfathi220302005-lab/executive-bi-dashboard`

## Key Features
- **Interactive OLAP Sidebar Filters:** Slice & Dice by **Product Category** (*Electronics, Clothing, Beauty*), **Gender**, **Age Group**, and **Date Range**, with empty-state handling.
- **Executive KPI Cards & Dynamic Insight:** Tracks **Total Sales**, **Total Quantity**, **Average Order Value (AOV)**, and **Transactions**, paired with an automated insight callout.
- **Interactive Plotly Visuals:**
  - *Monthly Sales Trend (Time Roll-up)*
  - *Sales by Product Category*
  - *Sales by Age Group & Gender*
  - *Price per Unit vs. Total Amount Scatter Analysis*
- **Drill-down Table & CSV Export:** Inspect filtered transaction records and download them directly as CSV.

## Actionable Business Recommendations
1. **Optimize Inventory & Promotions Around Peak Months:** Align stock replenishment and targeted campaigns ahead of high-performing months (such as May and Q4) identified in the monthly trend view to maximize revenue capture.
2. **Focus Cross-Selling on Core Revenue Categories:** Prioritize bundle offers and loyalty incentives in top-performing categories (**Electronics** and **Clothing**) while introducing targeted seasonal promotions to lift **Beauty** basket sizes.
3. **Tailor Demographic Marketing by Age & Gender:** Customize digital ad targeting and product recommendations for the highest-spending age brackets and gender segments revealed in the demographic breakdown to improve conversion and Average Order Value.
