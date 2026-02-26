# ETL Workshop – Data Warehouse Implementation

## 1. Project Overview

This project implements a complete ETL (Extract, Transform, Load) pipeline to build a Data Warehouse using a Star Schema model.

The objective is to transform raw candidate application data into an analytical model optimized for reporting and business intelligence queries.

The system processes raw CSV data, applies transformations, generates dimension tables, and loads a fact table into a PostgreSQL database.

---

## 2. Architecture

The project follows a structured ETL architecture:

Raw Data → Transformations → Dimension Tables → Fact Table → PostgreSQL Data Warehouse

Data Flow:

- Extract raw data from CSV file
- Clean and transform dataset
- Generate dimension tables
- Build fact table with surrogate keys
- Load everything into PostgreSQL
- Enable analytical queries

---

## 3. Data Model – Star Schema

The Data Warehouse is designed using a Star Schema model.

Fact Table:
- fact_applications

Dimension Tables:
- dim_date
- dim_country
- dim_seniority
- dim_technology

Star Schema Diagram:

![Star Schema](diagrams/star_schema.png)

The fact table stores measurable events (candidate applications), while dimension tables provide descriptive attributes for analysis.

---

## 4. ETL Process

### Extract
- Load raw CSV file from `data/raw/candidates.csv`

### Transform
- Data cleaning
- Date parsing
- Generation of dimension tables
- Surrogate key mapping
- Processed dataset stored in:
  `data/processed/clean_candidates.csv`

### Load
- Tables are created using `sql/create_tables.sql`
- Existing tables are truncated before loading (idempotent process)
- Data is inserted into dimension tables
- Fact table is populated with foreign keys

The ETL is reproducible and can be executed multiple times without duplication errors.

---

## 5. Technologies Used

- Python 3.9
- Pandas
- SQLAlchemy
- PostgreSQL
- pgAdmin 4
- Git

---

## 6. Project Structure
workshop/
│
├── data/
│ ├── raw/
│ │ └── candidates.csv
│ └── processed/
│ └── clean_candidates.csv
│
├── diagrams/
│ └── star_schema.png
│
├── sql/
│ └── create_tables.sql
│
├── src/
│ ├── extract.py
│ ├── transform.py
│ ├── load.py
│ └── main.py
│
├── requirements.txt
├── .gitignore
└── README.md

---

## 7. How to Run the Project

### 1. Create PostgreSQL Database

## ```sql
## CREATE DATABASE etl_workshop;

### 2. Run Table Creation Script    
# Execute: sql/create_tables.sql

### 3. Create Virtual Environment
# python -m venv venv
# source venv/bin/activate
# pip install -r requirements.txt

### 4. Run ETL Pipeline 
# python src/main.py

# After execution:

# Dimension tables will be populated.
# Fact table will be loaded.
# Processed data will be stored in data/processed/.

### 8. Example Analytical Query
# Applications by Year:
# SELECT d.year, COUNT(*)
# FROM fact_applications f
# JOIN dim_date d ON f.date_id = d.date_id
# GROUP BY d.year
# ORDER BY d.year;

### 9. Key Features
- Star Schema Data Warehouse

- Surrogate key implementation

- Idempotent ETL execution

- Clean project structure

- Reproducible data pipeline

- Analytical-ready schema design

### 10. Author°
Cristian Colorado
Data Engineering Student
ETL & Data Warehouse Implementation Project