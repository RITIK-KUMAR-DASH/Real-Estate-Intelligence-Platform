# 🏠 Real Estate Market Intelligence Platform

An end-to-end Data Engineering project that builds a complete Real Estate Market Intelligence system using Python, Apache Spark, Snowflake, SQL, and Streamlit.

---

## 🚀 Project Overview

This project demonstrates:

- ETL pipeline development using Python
- Batch processing using Apache Spark
- Cloud Data Warehouse implementation in Snowflake
- Advanced SQL analytics (CTE, Window Functions)
- Performance tuning & optimization
- Interactive dashboard using Streamlit
- Star Schema Data Warehouse design

---

## 🏗 Architecture
CSV Dataset
↓
Python ETL (Extract, Transform, Load)
↓
Apache Spark (Batch Processing)
↓
Snowflake Data Warehouse
↓
SQL Analytics
↓
Streamlit Dashboard


## 📂 Project Structure


real_estate_dw/
│
├── data/
│ └── real_estate.csv
│
├── etl/
│ ├── extract.py
│ ├── transform.py
│ └── load.py
│
├── spark/
│ └── spark_batch.py
│
├── warehouse/
│ └── schema.sql
│
├── dashboard/
│ └── app.py
│
├── config/
│ └── config.env
│
├── main.py
└── README.md


---

## 🛠 Technologies Used

| Layer | Technology |
|-------|------------|
| Programming | Python |
| ETL | Pandas |
| Big Data | Apache Spark |
| Data Warehouse | Snowflake |
| Query Language | SQL |
| Dashboard | Streamlit |
| IDE | VS Code |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/real_estate_dw.git
cd real_estate_dw

## Install Dependencies
python -m pip install pandas pyspark snowflake-connector-python python-dotenv streamlit sqlalchemy


config/config.env

SNOWFLAKE_USER=your_user
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_ACCOUNT=your_account
SNOWFLAKE_WAREHOUSE=COMPUTE_WH
SNOWFLAKE_DATABASE=REAL_ESTATE_DB
SNOWFLAKE_SCHEMA=PUBLIC

Create Snowflake Table

Run in Snowflake:

CREATE TABLE FACT_PROPERTY (
brokered_by STRING,
status STRING,
price FLOAT,
bed INT,
bath FLOAT,
acre_lot FLOAT,
street STRING,
city STRING,
state STRING,
zip_code STRING,
house_size FLOAT,
prev_sold_date DATE
);



▶️ Running the Project
Run ETL Pipeline
python main.py
Run Spark Processing
python spark/spark_batch.py
Run Dashboard
python -m streamlit run dashboard/app.py

Open:

http://localhost:8501
📈 Sample SQL Queries
Average Price by City (CTE)
WITH city_avg AS (
    SELECT city, AVG(price) AS avg_price
    FROM FACT_PROPERTY
    GROUP BY city
)
SELECT *
FROM city_avg
ORDER BY avg_price DESC;
Most Expensive Property per City (Window Function)
SELECT city, price,
RANK() OVER (PARTITION BY city ORDER BY price DESC) AS rank
FROM FACT_PROPERTY;
