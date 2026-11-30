# Retail Sales BI Dashboard (OLAP + Plotly + Streamlit)

An interactive Business Intelligence dashboard built with **Streamlit** and **Plotly** to explore retail sales, profit margin, and OLAP multidimensional views (*Slice & Dice* and *Roll-up / Drill-down*).

## Live Links
- **Live Deployment URL:** `[https://executive-bi-dashboard-ep5ewqhygysio66rk5ivmt.streamlit.app]`
- **GitHub Repository:** `https://github.com/nourahmedfathi220302005-lab/executive-bi-dashboard`

## Key Features
- **Interactive OLAP Sidebar Filters:** Filter by **Region**, **Category**, and **Date Range**, with empty-state handling when no records match.
- **KPI Metric Cards:** Displays **Total Sales**, **Total Profit**, **Profit Margin** (with target comparison), and **Quantity Sold**.
- **Interactive Plotly Visuals:**
  - **Sales Trend by Month** (Line chart for monthly roll-up).
  - **Sales by Category** (Bar chart for category comparison).
  - **Sales vs Profit by Product** (Scatter chart showing relationship, volume, and product details).
- **Automated Insight & CSV Export:** Highlights top-performing category and region dynamically and allows downloading filtered records as CSV.

## Screenshots
> Add dashboard screenshots here once captured (for example: `![Dashboard Overview](dashboard.png)`).

## 3 Actionable Business Recommendations
1. **Prioritize High-Margin & High-Demand Products:** Focus inventory and promotional push on top-performing items and categories (such as **Electronics** and high-margin products) to maximize total profit.
2. **Tailor Campaigns to Top Regions:** Concentrate regional marketing and stock availability in leading markets (such as **Cairo** and **Alexandria**) while testing targeted offers in lower-volume regions.
3. **Monitor Monthly Dip Periods:** Track the monthly trend chart to spot slower months early and plan bundle promotions or seasonal discounts ahead of time.

## How to Run Locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
