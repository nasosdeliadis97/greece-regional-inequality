import sqlite3
import pandas as pd


DB_NAME = "greece_regional_inequality.db"


def run_query(connection, title, query):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)
    result = pd.read_sql_query(query, connection)
    print(result)
    return result


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")

    connection = sqlite3.connect(DB_NAME)

    df.to_sql(
        "regional_unemployment",
        connection,
        if_exists="replace",
        index=False
    )

    print(f"Database created: {DB_NAME}")
    print("Table created: regional_unemployment")

    run_query(
        connection,
        "1. Preview table",
        """
        SELECT *
        FROM regional_unemployment
        LIMIT 10;
        """
    )

    run_query(
        connection,
        "2. Highest unemployment regions in latest year",
        """
        SELECT
            geo_label,
            year,
            unemployment_rate
        FROM regional_unemployment
        WHERE year = (SELECT MAX(year) FROM regional_unemployment)
        ORDER BY unemployment_rate DESC;
        """
    )

    run_query(
        connection,
        "3. Lowest unemployment regions in latest year",
        """
        SELECT
            geo_label,
            year,
            unemployment_rate
        FROM regional_unemployment
        WHERE year = (SELECT MAX(year) FROM regional_unemployment)
        ORDER BY unemployment_rate ASC;
        """
    )

    run_query(
        connection,
        "4. Average unemployment by region",
        """
        SELECT
            geo_label,
            ROUND(AVG(unemployment_rate), 2) AS avg_unemployment,
            ROUND(MAX(unemployment_rate), 2) AS max_unemployment,
            ROUND(MIN(unemployment_rate), 2) AS min_unemployment
        FROM regional_unemployment
        GROUP BY geo_label
        ORDER BY avg_unemployment DESC;
        """
    )

    run_query(
        connection,
        "5. Regional gap by year",
        """
        SELECT
            year,
            ROUND(MAX(unemployment_rate), 2) AS highest_regional_unemployment,
            ROUND(MIN(unemployment_rate), 2) AS lowest_regional_unemployment,
            ROUND(MAX(unemployment_rate) - MIN(unemployment_rate), 2) AS regional_gap
        FROM regional_unemployment
        GROUP BY year
        ORDER BY year;
        """
    )

    run_query(
        connection,
        "6. Years with regional gap above 12 percentage points",
        """
        SELECT
            year,
            ROUND(MAX(unemployment_rate) - MIN(unemployment_rate), 2) AS regional_gap
        FROM regional_unemployment
        GROUP BY year
        HAVING regional_gap > 12
        ORDER BY regional_gap DESC;
        """
    )

    run_query(
        connection,
        "7. Classification of latest regional unemployment",
        """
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
        """
    )

    connection.close()


if __name__ == "__main__":
    main()