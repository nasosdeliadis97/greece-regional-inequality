import pandas as pd
import requests


DATASET_CODE = "tgs00010"

BASE_URL = f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{DATASET_CODE}"


def download_eurostat_data():
    params = {
        "lang": "en",
        "unit": "PC",
        "time": list(range(2014, 2026)),
    }

    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()

    return response.json()


def jsonstat_to_dataframe(data):
    dimensions = data["id"]
    sizes = data["size"]

    dimension_categories = {}

    for dimension in dimensions:
        categories = data["dimension"][dimension]["category"]["index"]
        labels = data["dimension"][dimension]["category"].get("label", {})

        ordered_categories = sorted(categories.items(), key=lambda item: item[1])

        dimension_categories[dimension] = [
            {
                "code": code,
                "label": labels.get(code, code),
            }
            for code, _ in ordered_categories
        ]

    rows = []

    for i, value in data.get("value", {}).items():
        flat_index = int(i)
        indexes = []

        for size in reversed(sizes):
            indexes.append(flat_index % size)
            flat_index //= size

        indexes = list(reversed(indexes))

        row = {}

        for dimension, idx in zip(dimensions, indexes):
            row[f"{dimension}_code"] = dimension_categories[dimension][idx]["code"]
            row[f"{dimension}_label"] = dimension_categories[dimension][idx]["label"]

        row["unemployment_rate"] = value
        rows.append(row)

    return pd.DataFrame(rows)


def main():
    print("Downloading Eurostat regional unemployment data...")

    raw_data = download_eurostat_data()
    df = jsonstat_to_dataframe(raw_data)

    print("Raw data shape:", df.shape)
    print("Available columns:")
    print(df.columns.tolist())

    # Keep only annual data if the column exists
    if "freq_code" in df.columns:
        df = df[df["freq_code"] == "A"]

    # Keep only percentage unit if the column exists
    if "unit_code" in df.columns:
        df = df[df["unit_code"] == "PC"]

    # Keep total sex if the column exists
    if "sex_code" in df.columns:
        df = df[df["sex_code"] == "T"]

    # Keep main age group if the column exists
    if "age_code" in df.columns:
        possible_age_codes = ["Y15-74", "Y15-64"]
        available_age_codes = df["age_code"].dropna().unique().tolist()

        for age_code in possible_age_codes:
            if age_code in available_age_codes:
                df = df[df["age_code"] == age_code]
                break

    # Keep total education level if education column exists
    if "isced11_code" in df.columns:
        possible_education_codes = ["TOTAL", "ED0-8"]

        available_education_codes = df["isced11_code"].dropna().unique().tolist()

        for education_code in possible_education_codes:
            if education_code in available_education_codes:
                df = df[df["isced11_code"] == education_code]
                break

    # Keep Greek NUTS 2 regions only.
    # NUTS 2 Greek regions have codes like EL30, EL41, EL52 etc.
    gr_regions = df[
        (df["geo_code"].str.startswith("EL")) &
        (df["geo_code"].str.len() == 4)
    ].copy()

    gr_regions["year"] = gr_regions["time_code"].astype(int)

    clean = gr_regions[
        [
            "geo_code",
            "geo_label",
            "year",
            "unemployment_rate",
        ]
    ].sort_values(["geo_code", "year"])

    # Safety check: one row per region-year
    clean = clean.drop_duplicates(subset=["geo_code", "year"], keep="first")

    clean.to_csv("greece_regional_unemployment.csv", index=False)
    clean.to_excel("greece_regional_unemployment.xlsx", index=False)

    print()
    print("Clean Greek regional data shape:", clean.shape)
    print(clean.head(20))

    print()
    print("Rows per year:")
    print(clean.groupby("year")["geo_code"].nunique())

    print()
    print("Saved: greece_regional_unemployment.csv")
    print("Saved: greece_regional_unemployment.xlsx")


if __name__ == "__main__":
    main()