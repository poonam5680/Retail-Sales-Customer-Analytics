# Retail Sales & Customer Analytics Dashboard

## Project Overview

This project is an end-to-end Retail Sales Analytics solution that demonstrates the complete data analytics lifecycle—from raw data ingestion to business insights.

The objective is to transform raw retail transaction data into meaningful KPIs and visualizations that help business stakeholders understand sales performance, customer behavior, product performance, and regional trends.

The project combines Python, PostgreSQL, SQL, and data visualization techniques to build a scalable analytics pipeline. And an interactive Power BI dashboard built to analyze revenue, profitablity, sales performance, customer behavior, and product performance.

---

## Business Problem

Retail businesses generate thousands of transactions every day. Without proper analysis, it becomes difficult to answer questions such as:

* Which products generate the highest revenue?
* Which customer segments are the most valuable?
* Which regions perform best?
* How do discounts impact profitability?
* How long does shipping typically take?
* What are the key business KPIs?

This project addresses these questions by building a complete analytics solution.

---

## Project Architecture

```text
Raw CSV Dataset
        │
        ▼
Data Exploration (EDA)
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
PostgreSQL Database Design
        │
        ▼
Python ETL Pipeline
        │
        ▼
SQL Analysis
        │
        ▼
KPI Views
        │
        ▼
Python Visualizations
        │
        ▼
Power BI Dashboard
```

---

## Technology Stack

* Python
* Pandas
* NumPy
* PostgreSQL
* SQL
* Matplotlib
* Plotly
* Jupyter Notebook
* Git & GitHub
* Power BI
* DAX

---

## Project Structure

```text
Retail-Sales-Customer-Analytics/

├── data/
│   ├── raw/
│   ├── processed/
│   └── exports/
│
├── python/
│   ├── dataset_overview.py
│   ├── clean_data.py
│   ├── feature_engineering.py
│   ├── load_customers.py
│   ├── load_locations.py
│   ├── load_products.py
│   ├── load_orders.py
│   ├── load_sales.py
│   ├── load_to_postgres.py
│   ├── db_connection.py
│   ├── config.py
│   ├── kpi_analysis.py
│   └── eda.ipynb
│
├── sql/
│   ├── schema.sql
│   ├── analysis_queries.sql
│   ├── views.sql
│   └── kpi_views.sql
│
├── images/
│
├── reports/
│
├── powerbi/
│   ├── retail_sales_customer_analytics.pbix
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Database Design

The solution uses a relational PostgreSQL database designed using normalization principles.

Tables:

* customers
* products
* locations
* orders
* sales

Relationships:

```
Customers
     │
     ▼
Orders
     │
     ▼
Sales
     ▲
     │
Products

Orders
     │
     ▼
Locations
```

---

## ETL Pipeline

The ETL pipeline performs the following steps:

1. Read the raw CSV dataset.
2. Clean and validate the data.
3. Engineer business features.
4. Normalize the data.
5. Load data into PostgreSQL tables.
6. Verify record counts and data integrity.

---

## SQL Analysis

The project includes SQL analysis covering:

* Basic SQL Queries
* Aggregations
* Joins
* Common Table Expressions (CTEs)
* Window Functions
* SQL Views
* Business KPIs

---

## Business KPIs

The following KPIs have been implemented as SQL Views:

* Total Revenue
* Total Profit
* Profit Margin
* Average Order Value
* Total Orders
* Total Customers
* Repeat Customers
* Average Shipping Days
* Average Discount
* Top Performing Category
* Top Performing Region

---

## Python Analysis

Python is used to connect directly to PostgreSQL and generate business insights.

Visualizations include:

* Sales by Category
* Monthly Revenue Trend
* Monthly Profit Trend
* Top Products
* Sales by Region
* Customer Segments
* Discount vs Profit Analysis
* Correlation Analysis

---

## Sample Visualizations

Project charts are generated automatically and stored in the `images/` directory.

Examples include:

* Sales by Category
* Monthly Revenue Trend
* Profit Boxplot
* Customer Segment
* Sales by Region
* Discount Analysis
* Profit Distribution

### Sales by Category
![Sales by Category](images/sales_by_category.png)

### Profit Distribution
![Profit Distribution](images/Profit_distribution.png)

---

## Power BI Dashboard

An interactive power BI dashboard was created with four report pages:

### Executive Dashboard
* Total Revenue
* Total Profit
* Total Orders
* Profit Margin
* Monthly Revenue and Profit Trends
* Sales by Region and Category

![Executive Dashboard](images/executive_dashboard.jpg)

### Sales Analysis
* Sales by State and City
* Monthly and Quarterly Sales Trends
* Top 10 Products by Revenue

![Sales Analysis](images/sales_dashboard.jpg)

### Customer Analysis
* Top Customers by Revenue
* Revenue by Customer Segment
* Customer Sales Distribution
* Repeat Customers
* Average Order Value

![Customer Analysis](images/customer_dashboard.jpg)

### product & Profitability Analysis
* Top Products by Revenue
* Bottom Products by Profit
* Profit by Category
* Discount vs Profit Analysis
* Quantity Sold

![Product Analysis](images/product_dashboard.jpg)

### DAX

Created interactive KPI measures using DAX for:
* Total Revenue
* Total Profit
* Total Orders
* Profit Margin
* Average Order Value
* Repeat Customers
* Total Quantity Sold

---

## Current Status

Completed:

* Project Setup
* Dataset Collection
* Exploratory Data Analysis (EDA)
* Data Cleaning
* Feature Engineering
* PostgreSQL Database Design
* ETL Pipeline
* SQL Analysis
* KPI Creation
* Python Data Analysis
* Power BI Dashboard

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/poonam5680/Retail-Sales-Customer-Analytics.git
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment and install dependencies:

```bash
pip install -r requirements.txt
```

Update the PostgreSQL database configuration in `config.py`.

Run the ETL pipeline:

```bash
python python/load_to_postgres.py
```

Generate visualizations:

```bash
python python/kpi_analysis.py
```

---

## Author

**Poonam Patel**

Data Analyst | Python | SQL | PostgreSQL | Power BI | Data Visualization

This project was built to strengthen end-to-end data analytics skills and demonstrate practical experience in designing data pipelines, relational databases, SQL analytics, and business reporting.
