import pandas as pd


import pandas as pd
import os

def transform_data(df: pd.DataFrame):
    """
    Transform raw data into dimensions and fact table.
    """

    # Convert application date
    df["Application Date"] = pd.to_datetime(df["Application Date"])

    # Apply HIRED business rule
    df["hired_flag"] = (
        (df["Code Challenge Score"] >= 7) &
        (df["Technical Interview Score"] >= 7)
    ).astype(int)

    # Save clean file in processed
    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/clean_candidates.csv", index=False)

    # --------------------
    # DIM DATE
    # --------------------
    dim_date = df[["Application Date"]].drop_duplicates().copy()
    dim_date["year"] = dim_date["Application Date"].dt.year
    dim_date["month"] = dim_date["Application Date"].dt.month
    dim_date["day"] = dim_date["Application Date"].dt.day
    dim_date = dim_date.rename(columns={"Application Date": "full_date"})
    dim_date = dim_date.reset_index(drop=True)

    # --------------------
    # DIM COUNTRY
    # --------------------
    dim_country = df[["Country"]].drop_duplicates().copy()
    dim_country = dim_country.rename(columns={"Country": "country_name"})
    dim_country = dim_country.reset_index(drop=True)

    # --------------------
    # DIM SENIORITY
    # --------------------
    dim_seniority = df[["Seniority"]].drop_duplicates().copy()
    dim_seniority = dim_seniority.rename(columns={"Seniority": "seniority_name"})
    dim_seniority = dim_seniority.reset_index(drop=True)

    # --------------------
    # DIM TECHNOLOGY
    # --------------------
    dim_technology = df[["Technology"]].drop_duplicates().copy()
    dim_technology = dim_technology.rename(columns={"Technology": "technology_name"})
    dim_technology = dim_technology.reset_index(drop=True)

    return dim_date, dim_country, dim_seniority, dim_technology, df