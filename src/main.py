from extract import extract_data
from transform import transform_data
from load import get_engine, load_dimensions, build_fact_table, load_fact


def main():

    # Extract
    df = extract_data("data/raw/candidates.csv")

    # Transform
    dim_date, dim_country, dim_seniority, dim_technology, df_transformed = transform_data(df)

    # Load
    engine = get_engine()

    load_dimensions(engine, dim_date, dim_country, dim_seniority, dim_technology)

    fact_table = build_fact_table(engine, df_transformed)

    load_fact(engine, fact_table)


if __name__ == "__main__":
    main()