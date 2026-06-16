import pandas as pd


def main():
    df = pd.read_csv("greece_regional_unemployment.csv")

    print("Dataset preview:")
    print(df.head())

    print("\nDataset info:")
    print(df.info())

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nYears covered:")
    print(df["year"].min(), "-", df["year"].max())

    print("\nNumber of regions:")
    print(df["geo_label"].nunique())

    latest_year = df["year"].max()
    first_year = df["year"].min()

    latest = df[df["year"] == latest_year].copy()
    first = df[df["year"] == first_year].copy()

    print(f"\nHighest unemployment regions in {latest_year}:")
    print(
        latest.sort_values("unemployment_rate", ascending=False)
        .head(5)
        [["geo_label", "unemployment_rate"]]
    )

    print(f"\nLowest unemployment regions in {latest_year}:")
    print(
        latest.sort_values("unemployment_rate", ascending=True)
        .head(5)
        [["geo_label", "unemployment_rate"]]
    )

    print(f"\nRegional unemployment gap in {latest_year}:")
    max_rate = latest["unemployment_rate"].max()
    min_rate = latest["unemployment_rate"].min()
    print(round(max_rate - min_rate, 2), "percentage points")

    comparison = first.merge(
        latest,
        on=["geo_code", "geo_label"],
        suffixes=("_first", "_latest")
    )

    comparison["change_pp"] = (
        comparison["unemployment_rate_latest"] -
        comparison["unemployment_rate_first"]
    )

    comparison = comparison.sort_values("change_pp")

    print(f"\nLargest unemployment decreases from {first_year} to {latest_year}:")
    print(
        comparison.head(5)[
            [
                "geo_label",
                "unemployment_rate_first",
                "unemployment_rate_latest",
                "change_pp",
            ]
        ]
    )

    print(f"\nLargest unemployment increases from {first_year} to {latest_year}:")
    print(
        comparison.tail(5)[
            [
                "geo_label",
                "unemployment_rate_first",
                "unemployment_rate_latest",
                "change_pp",
            ]
        ]
    )

    yearly_gap = (
        df.groupby("year")
        .agg(
            max_unemployment=("unemployment_rate", "max"),
            min_unemployment=("unemployment_rate", "min"),
            average_unemployment=("unemployment_rate", "mean"),
        )
        .reset_index()
    )

    yearly_gap["regional_gap"] = (
        yearly_gap["max_unemployment"] - yearly_gap["min_unemployment"]
    )

    regional_summary = (
        df.groupby(["geo_code", "geo_label"])
        .agg(
            average_unemployment=("unemployment_rate", "mean"),
            max_unemployment=("unemployment_rate", "max"),
            min_unemployment=("unemployment_rate", "min"),
            latest_unemployment=("unemployment_rate", "last"),
        )
        .reset_index()
        .sort_values("average_unemployment", ascending=False)
    )

    comparison.to_csv("regional_unemployment_change.csv", index=False)
    yearly_gap.to_csv("yearly_regional_gap.csv", index=False)
    regional_summary.to_csv("regional_summary.csv", index=False)

    print("\nSaved:")
    print("regional_unemployment_change.csv")
    print("yearly_regional_gap.csv")
    print("regional_summary.csv")


if __name__ == "__main__":
    main()