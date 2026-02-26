from sqlalchemy import create_engine, text
import pandas as pd
    
def get_engine():
    engine = create_engine(
        "postgresql+psycopg2://cristiancolorado@localhost:5432/etl_workshop"
    )
    return engine



def load_dimensions(engine, dim_date, dim_country, dim_seniority, dim_technology):

    with engine.connect() as conn:
        conn.execute(text("TRUNCATE TABLE fact_applications RESTART IDENTITY CASCADE;"))
        conn.execute(text("TRUNCATE TABLE dim_date RESTART IDENTITY CASCADE;"))
        conn.execute(text("TRUNCATE TABLE dim_country RESTART IDENTITY CASCADE;"))
        conn.execute(text("TRUNCATE TABLE dim_seniority RESTART IDENTITY CASCADE;"))
        conn.execute(text("TRUNCATE TABLE dim_technology RESTART IDENTITY CASCADE;"))
        conn.commit()

    dim_date.to_sql("dim_date", engine, if_exists="append", index=False)
    dim_country.to_sql("dim_country", engine, if_exists="append", index=False)
    dim_seniority.to_sql("dim_seniority", engine, if_exists="append", index=False)
    dim_technology.to_sql("dim_technology", engine, if_exists="append", index=False)

    print("Dimensions loaded successfully.")

def build_fact_table(engine, df):

    dim_date = pd.read_sql("SELECT * FROM dim_date", engine)
    dim_date["full_date"] = pd.to_datetime(dim_date["full_date"]) #Esto debido a un error ValueError: You are trying to merge on datetime64[ns] and object columns 
    dim_country = pd.read_sql("SELECT * FROM dim_country", engine)
    dim_seniority = pd.read_sql("SELECT * FROM dim_seniority", engine)
    dim_technology = pd.read_sql("SELECT * FROM dim_technology", engine)

    df = df.merge(
        dim_date,
        left_on="Application Date",
        right_on="full_date",
        how="left"
    )

    df = df.merge(
        dim_country,
        left_on="Country",
        right_on="country_name",
        how="left"
    )

    df = df.merge(
        dim_seniority,
        left_on="Seniority",
        right_on="seniority_name",
        how="left"
    )

    df = df.merge(
        dim_technology,
        left_on="Technology",
        right_on="technology_name",
        how="left"
    )

    fact_table = df[[
        "date_id",
        "country_id",
        "seniority_id",
        "technology_id",
        "YOE",
        "Code Challenge Score",
        "Technical Interview Score",
        "hired_flag"
    ]].copy()

    fact_table = fact_table.rename(columns={
        "Yoe": "yoe",
        "Code Challenge Score": "code_challenge_score",
        "Technical Interview Score": "technical_interview_score"
    })

    fact_table = fact_table.rename(columns={
    "YOE": "yoe",
    "Code Challenge Score": "code_challenge_score",
    "Technical Interview Score": "technical_interview_score"
})
    return fact_table


def load_fact(engine, fact_table):
    fact_table.to_sql("fact_applications", engine, if_exists="append", index=False)
    print("Fact table loaded successfully.")