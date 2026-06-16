.headers on
.mode column

-- =====================================================
-- Greece Regional Inequality SQL Queries
-- =====================================================

.tables

.schema regional_unemployment

-- 1. Preview the dataset
SELECT *
FROM regional_unemployment
LIMIT 10;

-- 2. Latest year regional ranking
SELECT
    geo_label,
    year,
    unemployment_rate
FROM regional_unemployment
WHERE year = (SELECT MAX(year) FROM regional_unemployment)
ORDER BY unemployment_rate DESC;

-- 3. Average unemployment by region across the full period
SELECT
    geo_label,
    ROUND(AVG(unemployment_rate), 2) AS avg_unemployment,
    ROUND(MAX(unemployment_rate), 2) AS max_unemployment,
    ROUND(MIN(unemployment_rate), 2) AS min_unemployment
FROM regional_unemployment
GROUP BY geo_label
ORDER BY avg_unemployment DESC;

-- 4. Regional unemployment gap by year
SELECT
    year,
    ROUND(MAX(unemployment_rate), 2) AS highest_regional_unemployment,
    ROUND(MIN(unemployment_rate), 2) AS lowest_regional_unemployment,
    ROUND(MAX(unemployment_rate) - MIN(unemployment_rate), 2) AS regional_gap
FROM regional_unemployment
GROUP BY year
ORDER BY year;

-- 5. Years with the largest regional gap
SELECT
    year,
    ROUND(MAX(unemployment_rate) - MIN(unemployment_rate), 2) AS regional_gap
FROM regional_unemployment
GROUP BY year
ORDER BY regional_gap DESC
LIMIT 5;

-- 6. Regions with unemployment above 15% in the latest year
SELECT
    geo_label,
    year,
    unemployment_rate
FROM regional_unemployment
WHERE year = (SELECT MAX(year) FROM regional_unemployment)
  AND unemployment_rate >= 15
ORDER BY unemployment_rate DESC;

-- 7. Classify latest regional unemployment
SELECT
    geo_label,
    year,
    unemployment_rate,
    CASE
        WHEN unemployment_rate >= 15 THEN 'High unemployment'
        WHEN unemployment_rate >= 10 THEN 'Medium unemployment'
        ELSE 'Low unemployment'
    END AS unemployment_category
FROM regional_unemployment
WHERE year = (SELECT MAX(year) FROM regional_unemployment)
ORDER BY unemployment_rate DESC;

-- 8. Compare first and latest year by region
WITH first_year AS (
    SELECT *
    FROM regional_unemployment
    WHERE year = (SELECT MIN(year) FROM regional_unemployment)
),
latest_year AS (
    SELECT *
    FROM regional_unemployment
    WHERE year = (SELECT MAX(year) FROM regional_unemployment)
)
SELECT
    f.geo_label,
    f.unemployment_rate AS unemployment_first_year,
    l.unemployment_rate AS unemployment_latest_year,
    ROUND(l.unemployment_rate - f.unemployment_rate, 2) AS change_pp
FROM first_year f
JOIN latest_year l
    ON f.geo_code = l.geo_code
ORDER BY change_pp ASC;