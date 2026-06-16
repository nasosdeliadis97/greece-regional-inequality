import pandas as pd
import json


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")
    gap_df = pd.read_csv("yearly_regional_gap.csv")
    change_df = pd.read_csv("regional_unemployment_change.csv")

    latest_year = int(df["year"].max())
    first_year = int(df["year"].min())

    latest = df[df["year"] == latest_year].copy()

    highest_latest = latest.sort_values(
        "unemployment_rate",
        ascending=False
    ).iloc[0]

    lowest_latest = latest.sort_values(
        "unemployment_rate",
        ascending=True
    ).iloc[0]

    latest_gap = gap_df[gap_df["year"] == latest_year].iloc[0]

    biggest_improvement = change_df.sort_values(
        "change_pp",
        ascending=True
    ).iloc[0]

    site_data = {
        "latest_year": latest_year,
        "first_year": first_year,
        "kpis": {
            "highest_latest_region": {
                "region": highest_latest["geo_label"],
                "value": f"{highest_latest['unemployment_rate']:.1f}%"
            },
            "lowest_latest_region": {
                "region": lowest_latest["geo_label"],
                "value": f"{lowest_latest['unemployment_rate']:.1f}%"
            },
            "latest_regional_gap": {
                "value": f"{latest_gap['regional_gap']:.1f} pp",
                "year": latest_year
            },
            "biggest_improvement": {
                "region": biggest_improvement["geo_label"],
                "value": f"{biggest_improvement['change_pp']:.1f} pp"
            }
        }
    }

    with open("site_data.json", "w", encoding="utf-8") as file:
        json.dump(site_data, file, indent=4, ensure_ascii=False)

    print("Created site_data.json")


if __name__ == "__main__":
    main()