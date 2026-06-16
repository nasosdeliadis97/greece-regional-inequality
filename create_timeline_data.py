import pandas as pd
import json


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")

    timeline = []

    for year, group in df.groupby("year"):
        group = group.copy()

        highest = group.sort_values("unemployment_rate", ascending=False).iloc[0]
        lowest = group.sort_values("unemployment_rate", ascending=True).iloc[0]

        average_rate = group["unemployment_rate"].mean()
        gap = highest["unemployment_rate"] - lowest["unemployment_rate"]

        if gap >= 15:
            interpretation = "A very wide regional gap, showing strong territorial inequality in unemployment."
        elif gap >= 10:
            interpretation = "A clear regional gap, suggesting uneven labor market conditions across the country."
        else:
            interpretation = "A narrower regional gap, although differences between regions remain visible."

        timeline.append({
            "year": int(year),
            "highest_region": highest["geo_label"],
            "highest_rate": round(float(highest["unemployment_rate"]), 2),
            "lowest_region": lowest["geo_label"],
            "lowest_rate": round(float(lowest["unemployment_rate"]), 2),
            "average_rate": round(float(average_rate), 2),
            "regional_gap": round(float(gap), 2),
            "interpretation": interpretation
        })

    timeline = sorted(timeline, key=lambda item: item["year"])

    with open("timeline_data.json", "w", encoding="utf-8") as file:
        json.dump(timeline, file, indent=4, ensure_ascii=False)

    print("Created timeline_data.json")


if __name__ == "__main__":
    main()