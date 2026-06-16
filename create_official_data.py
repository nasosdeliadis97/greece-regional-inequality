import pandas as pd
import json


def fmt_percent(value):
    return f"{float(value):.1f}%"


def fmt_pp(value):
    value = float(value)
    sign = "+" if value > 0 else ""
    return f"{sign}{value:.1f} pp"


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")
    gap_df = pd.read_csv("yearly_regional_gap.csv")
    change_df = pd.read_csv("regional_unemployment_change.csv")
    summary_df = pd.read_csv("regional_summary.csv")

    latest_year = int(df["year"].max())
    first_year = int(df["year"].min())

    latest = df[df["year"] == latest_year].copy()

    highest_latest = latest.sort_values("unemployment_rate", ascending=False).iloc[0]
    lowest_latest = latest.sort_values("unemployment_rate", ascending=True).iloc[0]

    latest_gap = gap_df[gap_df["year"] == latest_year].iloc[0]
    widest_gap = gap_df.sort_values("regional_gap", ascending=False).iloc[0]

    biggest_improvement = change_df.sort_values("change_pp", ascending=True).iloc[0]

    high_ranking = (
        latest.sort_values("unemployment_rate", ascending=False)
        .head(5)
        [["geo_label", "unemployment_rate"]]
    )

    low_ranking = (
        latest.sort_values("unemployment_rate", ascending=True)
        .head(5)
        [["geo_label", "unemployment_rate"]]
    )

    improvement_ranking = (
        change_df.sort_values("change_pp", ascending=True)
        .head(5)
        [["geo_label", "unemployment_rate_first", "unemployment_rate_latest", "change_pp"]]
    )

    persistent_high = (
        summary_df.sort_values("average_unemployment", ascending=False)
        .head(5)
        [["geo_label", "average_unemployment", "max_unemployment", "min_unemployment"]]
    )

    official_data = {
        "overview": {
            "first_year": first_year,
            "latest_year": latest_year,
            "regions_count": int(latest["geo_code"].nunique()),
            "observations": int(len(df)),
            "highest_latest_region": highest_latest["geo_label"],
            "highest_latest_rate": fmt_percent(highest_latest["unemployment_rate"]),
            "lowest_latest_region": lowest_latest["geo_label"],
            "lowest_latest_rate": fmt_percent(lowest_latest["unemployment_rate"]),
            "latest_gap": fmt_pp(latest_gap["regional_gap"]),
            "widest_gap": fmt_pp(widest_gap["regional_gap"]),
            "widest_gap_year": int(widest_gap["year"]),
            "biggest_improvement_region": biggest_improvement["geo_label"],
            "biggest_improvement_change": fmt_pp(biggest_improvement["change_pp"]),
        },
        "summary": {
            "main": (
                f"The dataset covers {int(latest['geo_code'].nunique())} Greek NUTS 2 regions "
                f"from {first_year} to {latest_year}, allowing a regional view of unemployment "
                f"rather than relying only on national averages."
            ),
            "latest_gap": (
                f"In {latest_year}, the regional unemployment gap was {fmt_pp(latest_gap['regional_gap'])}, "
                f"with {highest_latest['geo_label']} recording the highest rate "
                f"and {lowest_latest['geo_label']} the lowest."
            ),
            "widest_gap": (
                f"The widest regional gap in the period occurred in {int(widest_gap['year'])}, "
                f"when the difference between the highest and lowest regional unemployment rates "
                f"reached {fmt_pp(widest_gap['regional_gap'])}."
            ),
            "change": (
                f"The largest unemployment decrease was recorded in {biggest_improvement['geo_label']}, "
                f"with a change of {fmt_pp(biggest_improvement['change_pp'])} between "
                f"{first_year} and {latest_year}."
            )
        },
        "rankings": {
            "highest_latest": [
                {
                    "region": row["geo_label"],
                    "rate": fmt_percent(row["unemployment_rate"])
                }
                for _, row in high_ranking.iterrows()
            ],
            "lowest_latest": [
                {
                    "region": row["geo_label"],
                    "rate": fmt_percent(row["unemployment_rate"])
                }
                for _, row in low_ranking.iterrows()
            ],
            "biggest_improvements": [
                {
                    "region": row["geo_label"],
                    "first_rate": fmt_percent(row["unemployment_rate_first"]),
                    "latest_rate": fmt_percent(row["unemployment_rate_latest"]),
                    "change": fmt_pp(row["change_pp"])
                }
                for _, row in improvement_ranking.iterrows()
            ],
            "persistent_high": [
                {
                    "region": row["geo_label"],
                    "average": fmt_percent(row["average_unemployment"]),
                    "max": fmt_percent(row["max_unemployment"]),
                    "min": fmt_percent(row["min_unemployment"])
                }
                for _, row in persistent_high.iterrows()
            ]
        }
    }

    with open("official_data.json", "w", encoding="utf-8") as file:
        json.dump(official_data, file, indent=4, ensure_ascii=False)

    print("Created official_data.json")


if __name__ == "__main__":
    main()