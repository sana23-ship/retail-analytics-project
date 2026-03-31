```markdown
# SQL Retail Analytics: Business Intelligence Query Library

A comprehensive collection of 25+ SQL queries demonstrating business intelligence
and data analysis skills for retail analytics.

## 🎯 Project Goal

Designed to solve real-world retail business problems using SQL-driven analytics. This project
simulates real-world analyst work: answering business questions about customers,
sales, products, and inventory using PostgreSQL.

## 📊 Database Schema

**5 Tables, 116,000+ Records:**
- `customers` (10,000 records) - Customer demographic and signup data
- `products` (500 records) - Product catalog with pricing and costs
- `orders` (30,000 records) - Order transactions
- `order_items` (75,000+ records) - Line items per order
- `inventory` (500 records) - Stock levels per product

**Entity Relationship:**
```
customers → orders → order_items → products → inventory
```

## 🛠️ Tech Stack

- **Database:** PostgreSQL 14+
- **Data Generation:** Python (Faker, Pandas)
- **Analysis:** SQL (CTEs, window functions, complex joins)
- **Tools:** psql, DBeaver, DataGrip (any SQL client)

## 📁 Repository Structure

```
sql-retail-analytics/
├── README.md                    # Project overview (you're here!)
├── data/                        # Generated CSV files (backup)
├── scripts/
│   ├── generate_data.py         # Python script to create synthetic data
│   └── create_tables.sql        # SQL to initialize database schema
├── queries/
│   ├── business_questions.md    # 25+ annotated SQL queries
│   ├── 01_basic_aggregations.sql
│   ├── 02_joins_groupby.sql
│   ├── 03_window_functions.sql
│   └── 04_advanced_analytics.sql
└── results/                     # Query output screenshots
```

## 🚀 Quick Start

### Prerequisites
- PostgreSQL 14+
- Python 3.8+
- pip packages: `faker`, `pandas`, `psycopg2-binary`, `sqlalchemy`

### Setup Instructions

1. **Clone repository:**
```bash
git clone https://github.com/sana23-ship/sql-retail-analytics.git
cd sql-retail-analytics
```

2. **Create database:**
```bash
sudo -u postgres psql
CREATE DATABASE retail_analytics;
\q
```

3. **Run table creation script:**
```bash
psql -U postgres -d retail_analytics -f scripts/create_tables.sql
```

4. **Generate and load data:**
```bash
python scripts/generate_data.py
```

5. **Start querying:**
```bash
psql -U postgres -d retail_analytics
```

## 📈 Query Categories

### Basic (Queries 1-7)
- Total sales revenue
- Top customers by spending
- Sales by product category
- Monthly sales trends
- Customer lifetime value
- Product profitability
- Customer retention rate

### Intermediate (Queries 8-17)
- Month-over-month growth
- Running total revenue
- Cohort analysis
- RFM segmentation
- Out-of-stock products
- Day-of-week sales patterns
- Geographic distribution

### Advanced (Queries 18-25)
- Year-over-year comparisons
- Product pairs (market basket analysis)
- Customer churn risk scoring
- Seasonality analysis
- Time between orders
- Supplier performance
- Return rate analysis

See `queries/business_questions.md` for full queries with explanations.

## 💡 Key SQL Concepts Demonstrated

✅ Aggregations (COUNT, SUM, AVG, GROUP BY, HAVING)  
✅ Joins (INNER, LEFT, multiple table joins)  
✅ Subqueries (in SELECT, FROM, WHERE clauses)  
✅ CTEs (WITH clause, multiple CTEs, recursive CTEs)  
✅ Window Functions (ROW_NUMBER, RANK, LAG, LEAD, NTILE, SUM OVER)  
✅ Date/Time Functions (DATE_TRUNC, EXTRACT, INTERVAL, date arithmetic)  
✅ CASE statements (conditional logic)  
✅ String Functions (CONCAT, SUBSTRING, pattern matching)  
✅ NULL handling (COALESCE, IS NULL, NULLIF)  
✅ Performance (indexes, query optimization)  

## 📊 Key Insights

- 📈 **Total Revenue:** $3.81 Billion generated across all completed orders

- 🏆 **Customer Contribution:** Top 10 customers contributed approximately $525K in revenue, representing a relatively small share of total revenue, indicating a well-distributed customer base

- 📅 **Seasonality:** Sales peak observed during **October–December (winter season)**, suggesting strong seasonal demand

- 📉 **Growth Trends:** Month-over-month growth fluctuates significantly, ranging from **+629% to -14%**, indicating volatility (early data spikes due to low base effect)

- ⚠️ **Churn Risk:** Over **1,000+ customers** have not placed orders in the last 6 months, highlighting potential retention issues

- 🛍️ **Top Product Categories:** Books, Clothing, Electronics, and Home products contribute the highest sales volume

- 🔁 **Returns Analysis:** Highest return rate observed in the **Home category**, indicating potential product quality or expectation mismatch

> ⚠️ Note: This dataset is synthetically generated for analysis practice; patterns may not fully reflect real-world behavior.

 ## 🎓 Learning Outcomes

After completing this project, I can:
- Write complex SQL queries to answer business questions
- Design normalized database schemas
- Optimize queries for performance
- Translate business requirements into SQL logic
- Present query results to stakeholders
- Handle real-world data scenarios (NULL values, date ranges, aggregations)

## 💼 Business Value

This analysis helps:
- Identify high-value customers for targeted marketing
- Detect churn risks and improve retention strategies
- Optimize inventory management
- Understand sales trends and seasonality
- Improve product profitability decisions

## 📝 Interview Prep

This project prepares for common SQL interview questions:
- "Find the top N per group" (window functions)
- "Calculate running totals" (SUM OVER)
- "Identify gaps in sequences" (LAG/LEAD)
- "Cohort analysis" (self-joins, CTEs)
- "Explain this query's execution plan" (performance)

## 🔗 Connect

**GitHub:** [sana23-ship](https://github.com/sana23-ship)  
**LinkedIn:** [sahana-l](https://linkedin.com/in/sahana-l-37543a323)  
**Email:** sahanal4455@gmail.com  

---

Built with 💻 by Sahana L | Data Analyst Portfolio Project
```

---
