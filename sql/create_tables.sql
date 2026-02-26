CREATE TABLE dim_date (
    date_id SERIAL PRIMARY KEY,
    full_date DATE UNIQUE,
    year INT,
    month INT,
    day INT
);

CREATE TABLE dim_country (
    country_id SERIAL PRIMARY KEY,
    country_name VARCHAR(100) UNIQUE
);

CREATE TABLE dim_seniority (
    seniority_id SERIAL PRIMARY KEY,
    seniority_name VARCHAR(100) UNIQUE
);

CREATE TABLE dim_technology (
    technology_id SERIAL PRIMARY KEY,
    technology_name VARCHAR(100) UNIQUE
);

CREATE TABLE fact_applications (
    application_id SERIAL PRIMARY KEY,
    date_id INT REFERENCES dim_date(date_id),
    country_id INT REFERENCES dim_country(country_id),
    seniority_id INT REFERENCES dim_seniority(seniority_id),
    technology_id INT REFERENCES dim_technology(technology_id),
    yoe INT,
    code_challenge_score FLOAT,
    technical_interview_score FLOAT,
    hired_flag INT
);