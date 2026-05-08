from pathlib import Path
import json

import numpy as np
import pandas as pd


DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_FILE = DATA_DIR / "listings.csv"
CLEAN_FILE = DATA_DIR / "listings_clean.csv"
DESC_FILE = DATA_DIR / "listings_numeric_descriptive_stats.csv"
INSIGHTS_FILE = DATA_DIR / "listings_summary_insights.json"


def clean_listings(df: pd.DataFrame) -> pd.DataFrame:
    out = df.drop_duplicates(subset=["id"]).copy()

    if "price" in out.columns:
        out["price"] = pd.to_numeric(
            out["price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False),
            errors="coerce",
        )

    for col in ["host_response_rate", "host_acceptance_rate"]:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col].astype(str).str.replace("%", "", regex=False), errors="coerce")

    for col in ["host_since", "first_review", "last_review"]:
        if col in out.columns:
            out[col] = pd.to_datetime(out[col], errors="coerce")

    numeric_like = [
        "reviews_per_month",
        "availability_365",
        "minimum_nights",
        "maximum_nights",
        "calculated_host_listings_count",
    ]
    for col in numeric_like:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")

    return out


def build_outputs(df_raw: pd.DataFrame, df_clean: pd.DataFrame) -> dict:
    num = df_clean.select_dtypes(include=[np.number])
    desc = num.describe(percentiles=[0.25, 0.5, 0.75]).T
    desc["missing"] = df_clean[num.columns].isna().sum()
    desc = desc[["count", "missing", "mean", "std", "min", "25%", "50%", "75%", "max"]]
    desc.to_csv(DESC_FILE)

    insights = {
        "shape": {
            "raw_rows": int(len(df_raw)),
            "raw_cols": int(len(df_raw.columns)),
            "clean_rows": int(len(df_clean)),
            "clean_cols": int(len(df_clean.columns)),
        }
    }

    if "price" in df_clean.columns:
        price = df_clean["price"]
        q1 = price.quantile(0.25)
        q3 = price.quantile(0.75)
        upper = q3 + 1.5 * (q3 - q1)
        insights["price"] = {
            "mean": float(price.mean()),
            "median": float(price.median()),
            "p90": float(price.quantile(0.9)),
            "max": float(price.max()),
            "missing_pct": float(price.isna().mean() * 100),
            "outlier_upper_iqr": float(upper),
            "outlier_pct": float((price > upper).mean() * 100),
        }

    if "room_type" in df_clean.columns:
        insights["room_type_share_pct"] = (
            (df_clean["room_type"].value_counts(normalize=True) * 100).round(2).to_dict()
        )

    if "availability_365" in df_clean.columns:
        insights["availability"] = {
            "mean_days": float(df_clean["availability_365"].mean()),
            "median_days": float(df_clean["availability_365"].median()),
            "zero_availability_pct": float((df_clean["availability_365"] == 0).mean() * 100),
        }

    if "reviews_per_month" in df_clean.columns:
        rpm = df_clean["reviews_per_month"]
        insights["reviews_per_month"] = {
            "mean": float(rpm.mean()),
            "median": float(rpm.median()),
            "no_reviews_pct": float((rpm.fillna(0) == 0).mean() * 100),
        }

    if {"neighbourhood", "price"}.issubset(df_clean.columns):
        top_neighbourhoods = (
            df_clean.groupby("neighbourhood")
            .agg(listings=("id", "count"), median_price=("price", "median"))
            .sort_values("listings", ascending=False)
            .head(10)
            .reset_index()
        )
        insights["top_neighbourhoods"] = top_neighbourhoods.to_dict(orient="records")

    INSIGHTS_FILE.write_text(json.dumps(insights, indent=2), encoding="utf-8")
    return insights


def main() -> None:
    df_raw = pd.read_csv(RAW_FILE)
    df_clean = clean_listings(df_raw)
    df_clean.to_csv(CLEAN_FILE, index=False)
    insights = build_outputs(df_raw, df_clean)
    print(json.dumps(insights, indent=2))


if __name__ == "__main__":
    main()
