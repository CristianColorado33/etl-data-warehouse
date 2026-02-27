SELECT t.technology_name,
       SUM(f.hired_flag) AS total_hires
FROM fact_applications f
JOIN dim_technology t ON f.technology_id = t.technology_id
GROUP BY t.technology_name
ORDER BY total_hires DESC;

# kpi_2_hires_by_year.sql
SELECT 
    d.year,
    SUM(f.hired_flag) AS total_hires
FROM fact_applications f
JOIN dim_date d 
    ON f.date_id = d.date_id
GROUP BY d.year
ORDER BY d.year;

# kpi_3_hires_by_seniority.sql
SELECT 
    s.seniority_name,
    SUM(f.hired_flag) AS total_hires
FROM fact_applications f
JOIN dim_seniority s 
    ON f.seniority_id = s.seniority_id
GROUP BY s.seniority_name
ORDER BY total_hires DESC;

# kpi_4_hires_by_country_over_years.sql
SELECT 
    d.year,
    c.country_name,
    SUM(f.hired_flag) AS total_hires
FROM fact_applications f
JOIN dim_date d 
    ON f.date_id = d.date_id
JOIN dim_country c 
    ON f.country_id = c.country_id
WHERE c.country_name IN 
    ('United States', 'Brazil', 'Colombia', 'Ecuador')
GROUP BY d.year, c.country_name
ORDER BY d.year, total_hires DESC;


# kpi_5_overall_hiring_rate.sql
SELECT 
    COUNT(*) AS total_applications,
    SUM(hired_flag) AS total_hires,
    ROUND(
        (SUM(hired_flag)::numeric / COUNT(*)) * 100,
        2
    ) AS hiring_rate_percentage
FROM fact_applications;

# kpi_6_avg_scores_hired.sql
SELECT 
    ROUND(AVG("Code Challenge Score"),2) AS avg_code_score,
    ROUND(AVG("Technical Interview Score"),2) AS avg_interview_score
FROM fact_applications
WHERE hired_flag = 1;

# para pgAdmin usa este 
SELECT 
    ROUND(AVG(code_challenge_score)::numeric, 2) AS avg_code_score,
    ROUND(AVG(technical_interview_score)::numeric, 2) AS avg_interview_score
FROM fact_applications
WHERE hired_flag = 1;

# kpi_7_hiring_rate_by_technology.sql
SELECT 
    t.technology_name,
    COUNT(*) AS total_applications,
    SUM(f.hired_flag) AS total_hires,
    ROUND(
        (SUM(f.hired_flag)::numeric / COUNT(*)) * 100,
        2
    ) AS hiring_rate_percentage
FROM fact_applications f
JOIN dim_technology t 
    ON f.technology_id = t.technology_id
GROUP BY t.technology_name
ORDER BY hiring_rate_percentage DESC;

# kpi_8_hiring_rate_by_seniority.sql

SELECT 
    s.seniority_name,
    COUNT(*) AS total_applications,
    SUM(f.hired_flag) AS total_hires,
    ROUND(
        (SUM(f.hired_flag)::numeric / COUNT(*)) * 100,
        2
    ) AS hiring_rate_percentage
FROM fact_applications f
JOIN dim_seniority s 
    ON f.seniority_id = s.seniority_id
GROUP BY s.seniority_name
ORDER BY hiring_rate_percentage DESC;