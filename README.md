#  AdventureWorks Sales Analytics
### From SQL Server Data to Business Insights

An end-to-end data analytics project that integrates Microsoft SQL Server with Python to explore sales data, evaluate business performance, and extract meaningful insights through data analysis and visualization.

---

##  Project Overview

This project analyzes the AdventureWorksLT2025 sample database to understand sales performance across products, product categories, customers, and geographic locations.

The main objective is to demonstrate a practical analytics workflow, starting with SQL-based data extraction and ending with Python-driven analysis and business insights.

## Business Objectives

- Evaluate overall sales performance.
- Identify the highest-revenue products and product categories.
- Analyze customer revenue contribution and concentration.
- Explore geographic sales distribution.
- Assess data quality and identify inconsistencies.
- Translate analytical findings into business recommendations.

##  Tools & Technologies

| Technology | Purpose |
|---|---|
| Microsoft SQL Server | Database management and querying |
| SQL | Data exploration, joins, aggregations, and business queries |
| Python | Data integration and analysis |
| pyodbc | SQL Server connectivity |
| Pandas | Data manipulation and cleaning |
| Matplotlib | Data visualization |

##  Project Workflow

1. Database Exploration: Understanding database tables, columns, and relationships.
2. SQL Analysis: Writing business-focused queries using JOINs, GROUP BY, aggregate functions, and other SQL techniques.
3. Python Integration: Connecting Python to SQL Server using pyodbc.
4. Data Extraction: Executing SQL queries and retrieving results as Pandas DataFrames.
5. Data Quality Assessment: Checking missing values, duplicate records, and revenue inconsistencies.
6. Data Cleaning: Handling text formatting, empty values, and numerical data types.
7. Data Visualization: Creating business-focused visualizations using Matplotlib.

##  Business Questions & Key Findings

### 1. Overall Sales Performance

| KPI | Result |
|---|---:|
| Total Revenue | 708,690.15 |
| Total Orders | 32 |
| Unique Customers | 32 |
| Distinct Products Sold | 142 |
| Total Units Sold | 2,087 |
| Average Revenue per Order | 22,146.57 |

Revenue is calculated using `SalesOrderDetail.LineTotal`.

### 2. Product Performance

- Touring-1000 Blue, 60 recorded the highest revenue among the analyzed products.
- Road-350-W Yellow, 48 achieved the highest unit sales among the Top 10 products.

### 3. Product Category Performance

- Bikes contributed approximately 81.1% of total revenue.
- Components contributed approximately 15.7%.
- Clothing contributed approximately 2.3%.
- Accessories contributed approximately 1.0%.

Despite relatively high unit sales, Clothing generated a much smaller revenue contribution compared with Bikes.

### 4. Customer Revenue Analysis

The Top 10 customers accounted for approximately 85.1% of total revenue, indicating a high concentration of revenue among a small group of customers.

### 5. Geographic Sales Performance

- London, United Kingdom, recorded the highest revenue among the analyzed locations.
- The Top 10 locations included cities in both the United Kingdom and the United States.

##  Visualizations

The project includes:

- Top 10 Products by Revenue — Horizontal Bar Chart.
- Revenue by Product Category — Horizontal Bar Chart.
- Customer Revenue Concentration — Donut Chart.
- Individual Customer Revenue Contribution — Lollipop Chart.
- Top 10 Cities by Sales Revenue — Vertical Bar Chart.
- Overall Sales Performance — KPI Dashboard.

##  Data Quality Findings & Limitations

### Revenue Reconciliation

A discrepancy was identified between the sales order header totals and the sum of sales order details.

| Metric | Value |
|---|---:|
| Header SubTotal | 865,433.12 |
| Detail Revenue | 708,690.15 |
| Difference | 156,742.96 |

The analysis uses `SalesOrderDetail.LineTotal` as the revenue measure because the analysis focuses on product-level sales transactions.

The discrepancy was documented rather than manually modifying the original database.

### Date Limitation

All 32 recorded sales orders share the same order date: June 1, 2008.

Therefore, meaningful time-series analysis and sales growth comparisons were not performed.

### Data Quality Assessment

The five analytical DataFrames were checked and showed:

- Zero missing values.
- Zero duplicate rows.

Basic cleaning was applied to text values, empty strings, selected numerical columns, and missing geographic labels.

These checks apply to the extracted analytical datasets, not necessarily the entire original database.

##  Business Recommendations

Based on the findings, the following opportunities could be explored:

1. **Product Portfolio:** Investigate opportunities to diversify revenue sources and reduce dependence on Bikes.
2. **Customer Concentration:** Monitor revenue concentration and explore opportunities to broaden the customer base.
3. **Category Opportunities:** Further investigate the product mix and pricing of Clothing and Accessories.
4. **Data Improvement:** Improve sales record consistency and obtain transaction data across longer periods to support future trend analysis.

##  Project Structure

```text
AdventureWorks-Sales-Analytics/
│
├── visuals/
│   ├── top_products.png
│   ├── category_revenue.png
│   ├── customer_concentration.png
│   ├── customer_contribution.png
│   ├── geographic_sales.png
│   └── sales_kpi_dashboard.png
│
├── AdventureWorks_Analysis.py
├── AdventureWorks_Analysis.sql
├── AdventureWorks_Sales_Analytics_Presentation.pptx
├── requirements.txt
├── .gitignore
└── README.md
```

##  How to Run the Project

### Prerequisites

- Python installed.
- Microsoft SQL Server.
- AdventureWorksLT2025 database restored locally.
- ODBC Driver 18 for SQL Server.

### 1. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 2. Configure Database Connection

The Python script is configured to use:

- Server: `localhost`
- Database: `AdventureWorksLT2025`
- Authentication: Windows Authentication
- Driver: ODBC Driver 18 for SQL Server

Update the connection settings in the Python script if your local SQL Server configuration differs.

### 3. Run the Python Script

```bash
py AdventureWorks_Analysis.py
```

### 4. Explore the SQL Queries

Open `AdventureWorks_Analysis.sql` in SQL Server Management Studio and execute the analytical queries against the restored database.

---

##  Acknowledgment

Developed as part of my practical learning journey in Data Analytics with the National Telecommunication Institute (NTI).

