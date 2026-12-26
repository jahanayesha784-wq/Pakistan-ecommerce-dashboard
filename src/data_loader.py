"""Dataset loading, schema validation, and KPI/growth metric calculation."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

REQUIRED_COLUMNS = [
    "Financial Year",
    "Retail Payment Transactions (Billions)",
    "Digital Payment Share (%)",
]


class DatasetValidationError(ValueError):
    """Raised when the payment trends dataset fails structural or value validation."""


def load_and_validate_payment_data(csv_path: Path) -> pd.DataFrame:
    """Load the SBP retail payment CSV, validate integrity, and compute derived metrics."""
    if not csv_path.exists():
        raise DatasetValidationError(f"Dataset file not found at: {csv_path}")

    try:
        df = pd.read_csv(csv_path, encoding="utf-8")
    except Exception as exc:
        raise DatasetValidationError(f"Unable to read CSV dataset: {exc}") from exc

    if df.empty:
        raise DatasetValidationError("Dataset is empty.")

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise DatasetValidationError(
            f"Dataset is missing required columns: {', '.join(missing_cols)}"
        )

    df = df[REQUIRED_COLUMNS].copy()
    df["Financial Year"] = df["Financial Year"].astype(str).str.strip()

    if df["Financial Year"].duplicated().any():
        raise DatasetValidationError("Duplicate Financial Year entries detected.")

    for numeric_col in [
        "Retail Payment Transactions (Billions)",
        "Digital Payment Share (%)",
    ]:
        df[numeric_col] = pd.to_numeric(df[numeric_col], errors="coerce")
        if df[numeric_col].isna().any():
            raise DatasetValidationError(
                f"Column '{numeric_col}' contains missing or non-numeric values."
            )

    if (df["Retail Payment Transactions (Billions)"] <= 0).any():
        raise DatasetValidationError(
            "Retail Payment Transactions (Billions) must be strictly positive."
        )

    if (
        (df["Digital Payment Share (%)"] < 0)
        | (df["Digital Payment Share (%)"] > 100)
    ).any():
        raise DatasetValidationError(
            "Digital Payment Share (%) values must fall between 0 and 100."
        )

    # Preserve chronological financial year order from the dataset
    df["Year Order"] = range(len(df))
    df["Non-Digital Share (%)"] = 100 - df["Digital Payment Share (%)"]

    # Year-over-year transaction metrics
    df["Previous Transactions (Billions)"] = df[
        "Retail Payment Transactions (Billions)"
    ].shift(1)
    df["YoY Transaction Change (Billions)"] = df[
        "Retail Payment Transactions (Billions)"
    ].diff()
    df["YoY Transaction Growth (%)"] = (
        df["YoY Transaction Change (Billions)"]
        / df["Previous Transactions (Billions)"]
    ) * 100.0

    # Year-over-year & cumulative digital share metrics (percentage points)
    base_share = df["Digital Payment Share (%)"].iloc[0]
    df["YoY Share Increase (pp)"] = df["Digital Payment Share (%)"].diff()
    df["Cumulative Share Increase (pp)"] = df["Digital Payment Share (%)"] - base_share

    return df


def compute_kpi_metrics(
    filtered_df: pd.DataFrame, full_df: pd.DataFrame
) -> dict[str, Any]:
    """Compute KPI card values and deltas from the filtered and full datasets."""
    if filtered_df.empty:
        return {"has_data": False}

    ordered = filtered_df.sort_values("Year Order").reset_index(drop=True)
    first_row = ordered.iloc[0]
    latest_row = ordered.iloc[-1]

    latest_tx = float(latest_row["Retail Payment Transactions (Billions)"])
    latest_share = float(latest_row["Digital Payment Share (%)"])
    latest_year = str(latest_row["Financial Year"])
    first_year = str(first_row["Financial Year"])

    if len(ordered) >= 2:
        first_tx = float(first_row["Retail Payment Transactions (Billions)"])
        first_share = float(first_row["Digital Payment Share (%)"])
        tx_growth_pct = ((latest_tx - first_tx) / first_tx) * 100.0
        tx_diff_billions = latest_tx - first_tx
        share_increase_pp = latest_share - first_share
        growth_start_year = first_year
        growth_end_year = latest_year
        multi_year = True
    else:
        # Single-year fallback using full_df context if available
        full_ordered = full_df.sort_values("Year Order").reset_index(drop=True)
        full_latest = full_ordered.iloc[-1]
        full_first = full_ordered.iloc[0]
        tx_growth_pct = (
            (
                float(full_latest["Retail Payment Transactions (Billions)"])
                - float(full_first["Retail Payment Transactions (Billions)"])
            )
            / float(full_first["Retail Payment Transactions (Billions)"])
        ) * 100.0
        tx_diff_billions = float(
            full_latest["Retail Payment Transactions (Billions)"]
        ) - float(full_first["Retail Payment Transactions (Billions)"])
        share_increase_pp = float(full_latest["Digital Payment Share (%)"]) - float(
            full_first["Digital Payment Share (%)"]
        )
        growth_start_year = str(full_first["Financial Year"])
        growth_end_year = str(full_latest["Financial Year"])
        multi_year = False

    # Latest YoY growth for subtitle context
    latest_yoy_growth = (
        None
        if pd.isna(latest_row["YoY Transaction Growth (%)"])
        else float(latest_row["YoY Transaction Growth (%)"])
    )
    latest_yoy_share_pp = (
        None
        if pd.isna(latest_row["YoY Share Increase (pp)"])
        else float(latest_row["YoY Share Increase (pp)"])
    )

    return {
        "has_data": True,
        "multi_year": multi_year,
        "first_year": first_year,
        "latest_year": latest_year,
        "growth_start_year": growth_start_year,
        "growth_end_year": growth_end_year,
        "latest_tx": latest_tx,
        "latest_share": latest_share,
        "tx_growth_pct": tx_growth_pct,
        "tx_diff_billions": tx_diff_billions,
        "share_increase_pp": share_increase_pp,
        "latest_yoy_growth": latest_yoy_growth,
        "latest_yoy_share_pp": latest_yoy_share_pp,
    }
