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

### Grain Definition

The grain of the fact table is:

One row per candidate application.

Each record represents a single application event submitted by a candidate on a specific date, for a specific technology, country, and seniority level.

This clear grain definition ensures analytical consistency and avoids ambiguity in aggregations.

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
  

### Business Rule Implementation

A candidate is considered HIRED if:

Code Challenge Score ≥ 7
AND
Technical Interview Score ≥ 7

This logic is implemented during the transformation phase and stored as a binary field (hired_flag) in the fact table.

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

 ```sql
 CREATE DATABASE etl_workshop;
```
### 2. Run Table Creation Script    
 Execute: sql/create_tables.sql

### 3. Create Virtual Environment
 python -m venv venv
 source venv/bin/activate
 pip install -r requirements.txt

### 4. Run ETL Pipeline 
 python src/main.py

# After execution:

# Dimension tables will be populated.
# Fact table will be loaded.
# Processed data will be stored in data/processed/.

### 8. Example Analytical Query
 Applications by Year:
 SELECT d.year, COUNT(*)
 FROM fact_applications f
 JOIN dim_date d ON f.date_id = d.date_id
 GROUP BY d.year
#ORDER BY d.year;

### 9. Key Features
- Star Schema Data Warehouse

- Surrogate key implementation

- Idempotent ETL execution

- Clean project structure

- Reproducible data pipeline

- Analytical-ready schema design


## 10. Data Quality Assumptions
No duplicate application records were found.

Date fields were successfully parsed into datetime format.

Numerical fields (scores, YOE) were validated as numeric types.

Null values were not present in critical analytical fields.

All transformations were performed before loading into the Data Warehouse, following ETL best practices.


### 11. KPIs & Business Insights
### 1.Hires by Technology
This KPI shows the total number of hired candidates per technology.
It helps identify which technologies have the highest hiring demand and recruitment success.
![Hires by Technology](diagrams/kpis/kpi_1_hires_by_technology.png)

### 2.Hires by Year
This analysis presents hiring trends over time.
It allows evaluation of recruitment growth and potential seasonal patterns.
![Hires by Year](diagrams/kpis/kpi_2_hires_by_year.png)

### 3.Hires by Seniority
This KPI evaluates hiring distribution across seniority levels.
It helps understand whether the company focuses more on junior, mid, or senior talent.
![Hires by Seniority](diagrams/kpis/kpi_3_hires_by_seniority.png)

### 4.Hires by Country (USA, Brazil, Colombia, Ecuador)
This report analyzes hiring evolution by country over the years.
It helps identify geographic growth patterns and regional recruitment performance.
![Hires by Country](diagrams/kpis/kpi_4_hires_by_country_over_years.png)

### 5.Overall Hiring Rate (%)
This KPI measures recruitment efficiency.
Hiring Rate = (Total Hires / Total Applications) × 100
It provides insight into the strictness of the selection process.
![Overall Hiring Rate](diagrams/kpis/kpi_5_overall_hiring_rate.png)

### 6.Average Scores of Hired Candidates
This metric evaluates the average technical performance of successful candidates.
It reflects the technical quality threshold required for hiring.
![Average Scores of Hired Candidates](diagrams/kpis/kpi_6_avg_scores_hired.png)

### 7.Hiring Rate by Technology
This advanced KPI identifies which technologies have higher success rates.
It helps detect whether certain technologies have more competitive selection processes.
![Hires Rate by Technology](diagrams/kpis/kpi_7_hiring_rate_by_technology.png)

### 8.Hiring Rate by Seniority
This KPI evaluates recruitment selectivity across seniority levels.
It can reveal if senior positions are more difficult to obtain.
![Hires Rate by Seniority](diagrams/kpis/kpi_8_hiring_rate_by_seniority.png)


### 12. Autor
Cristian Colorado
Data Engineering Student
ETL & Data Warehouse Implementation Project

This project demonstrates the implementation of dimensional modeling, ETL best practices, and analytical reporting using a structured Data Warehouse approach.