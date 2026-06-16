import pandas as pd
import json


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")

    latest_year = int(df["year"].max())
    first_year = int(df["year"].min())

    latest = df[df["year"] == latest_year].copy()
    latest = latest.sort_values("unemployment_rate", ascending=False)
    latest["rank_latest"] = range(1, len(latest) + 1)

    profiles = []

    for geo_code, group in df.groupby("geo_code"):
        group = group.sort_values("year")

        region_name = group["geo_label"].iloc[0]

        first_rate = float(group[group["year"] == first_year]["unemployment_rate"].iloc[0])
        latest_rate = float(group[group["year"] == latest_year]["unemployment_rate"].iloc[0])

        latest_rank = int(latest[latest["geo_code"] == geo_code]["rank_latest"].iloc[0])

        profile = {
            "geo_code": geo_code,
            "geo_label": region_name,
            "first_year": first_year,
            "latest_year": latest_year,
            "first_rate": round(first_rate, 2),
            "latest_rate": round(latest_rate, 2),
            "change_pp": round(latest_rate - first_rate, 2),
            "average_rate": round(float(group["unemployment_rate"].mean()), 2),
            "max_rate": round(float(group["unemployment_rate"].max()), 2),
            "min_rate": round(float(group["unemployment_rate"].min()), 2),
            "rank_latest": latest_rank,
            "latest_total_regions": int(latest["geo_code"].nunique()),
            "trend": [
                {
                    "year": int(row["year"]),
                    "rate": round(float(row["unemployment_rate"]), 2)
                }
                for _, row in group.iterrows()
            ]
        }

        profiles.append(profile)

    profiles = sorted(profiles, key=lambda item: item["geo_label"])

    with open("region_profiles.json", "w", encoding="utf-8") as file:
        json.dump(profiles, file, indent=4, ensure_ascii=False)

    print("Created region_profiles.json")


if __name__ == "__main__":
    main()