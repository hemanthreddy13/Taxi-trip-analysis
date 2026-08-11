"""
Taxi Trip & Revenue Analysis
============================================================================
Analyses a month of New York City taxi trips to answer three questions:
  - When is demand highest?
  - Where does revenue come from?
  - What makes one trip more valuable than another?

This is descriptive and diagnostic analytics. No machine learning is used.

Author : Hemanth Reddy Modugapalam
Data   : NYC Taxi & Limousine Commission (via the seaborn sample dataset)
Run    : python src/taxi_analysis.py
============================================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
FIGS = Path(__file__).resolve().parents[1] / "figures"
FIGS.mkdir(exist_ok=True)
sns.set_style("whitegrid")


# ---------------------------------------------------------------------------
# 1. LOAD
# ---------------------------------------------------------------------------
def load_raw():
    """Load the raw taxi trip data."""
    df = pd.read_csv(DATA / "taxi_trips_raw.csv", parse_dates=["pickup", "dropoff"])
    print(f"Raw data loaded: {len(df):,} trips, {df.shape[1]} columns")
    return df


# ---------------------------------------------------------------------------
# 2. CLEAN  (documented, reproducible)
# ---------------------------------------------------------------------------
def clean(df):
    """
    Remove rows that cannot be trusted. Each rule is reported so the
    cleaning is transparent and auditable rather than silent.

    Two kinds of problem are handled:
      - missing values  (blank payment method or location)
      - impossible values that LOOK like real data
        (a trip of zero miles, or carrying zero passengers)
    The second kind is the dangerous one: left in, it silently drags
    down every average.
    """
    start = len(df)
    log = []

    before = len(df); df = df.dropna(subset=["payment"]);        log.append(("missing payment method", before - len(df)))
    before = len(df); df = df.dropna(subset=["pickup_zone"]);    log.append(("missing pickup location", before - len(df)))
    before = len(df); df = df.dropna(subset=["dropoff_zone"]);   log.append(("missing dropoff location", before - len(df)))
    before = len(df); df = df[df["distance"] > 0];               log.append(("distance = 0 miles (impossible)", before - len(df)))
    before = len(df); df = df[df["passengers"] > 0];             log.append(("passengers = 0 (impossible)", before - len(df)))

    print("\nData-quality report")
    print("-" * 48)
    for reason, n in log:
        print(f"  removed {n:>4}  {reason}")
    removed = start - len(df)
    print("-" * 48)
    print(f"  removed {removed:>4}  total")
    print(f"  kept    {len(df):>4}  ({len(df)/start*100:.1f}% of the data)\n")
    return df.reset_index(drop=True)


# ---------------------------------------------------------------------------
# 3. ANALYSE
# ---------------------------------------------------------------------------
def headline(df):
    print("Headline figures")
    print("-" * 48)
    print(f"  Trips analysed  : {len(df):,}")
    print(f"  Total revenue   : ${df['total'].sum():,.2f}")
    print(f"  Average fare    : ${df['fare'].mean():.2f}")
    print(f"  Average total   : ${df['total'].mean():.2f}")
    print(f"  Average distance: {df['distance'].mean():.2f} miles")
    print(f"  Total tips      : ${df['tip'].sum():,.2f}\n")


def tipping_by_payment(df):
    """
    KEY DATA-QUALITY FINDING.
    Cash tips are never recorded by the meter, so cash trips show a tip
    of exactly zero. That is a limitation of data capture, NOT a fact
    about passengers. Tipping is therefore only meaningful for card trips.
    """
    g = df.groupby("payment").agg(
        trips=("total", "size"),
        revenue=("total", "sum"),
        avg_fare=("fare", "mean"),
        total_tips=("tip", "sum"),
    )
    g["tip_pct_of_fare"] = (g["total_tips"] / df.groupby("payment")["fare"].sum() * 100).round(1)
    print("Tipping by payment method")
    print(g.round(2), "\n")
    print("  NOTE: cash tips read zero because they never reach the meter;")
    print("  tipping is only reported for the card trips.\n")
    return g


def by_borough(df):
    g = df.groupby("pickup_borough").agg(
        trips=("total", "size"),
        revenue=("total", "sum"),
        avg_fare=("fare", "mean"),
        avg_miles=("distance", "mean"),
    ).sort_values("trips", ascending=False)
    g["pct_of_trips"] = (g["trips"] / len(df) * 100).round(1)
    print("By pickup borough  (volume is NOT the same as value)")
    print(g.round(2), "\n")
    return g


def by_hour(df):
    h = df.groupby(df["pickup"].dt.hour).size()
    print(f"Demand: peak at {h.idxmax():02d}:00 ({h.max()} trips); "
          f"quietest at {h.idxmin():02d}:00 ({h.min()} trips)\n")
    return h


def by_distance_band(df):
    bands = pd.cut(df["distance"], [0, 1, 3, 5, 10, np.inf], right=False,
                   labels=["Under 1 mi", "1-3 mi", "3-5 mi", "5-10 mi", "10+ mi"])
    g = df.groupby(bands, observed=True).agg(
        trips=("total", "size"), revenue=("total", "sum"), avg_fare=("fare", "mean"))
    g["pct_of_revenue"] = (g["revenue"] / df["total"].sum() * 100).round(1)
    print("By distance band  (long trips punch above their weight)")
    print(g.round(2), "\n")
    return g


# ---------------------------------------------------------------------------
# 4. VISUALISE
# ---------------------------------------------------------------------------
def make_charts(df):
    blue, orange = "#118DFF", "#E66C37"

    # 1. demand by hour
    h = df.groupby(df["pickup"].dt.hour).size()
    fig, ax = plt.subplots(figsize=(9, 3.2))
    colors = [orange if x == h.idxmax() else blue for x in h.index]
    ax.bar(h.index, h.values, color=colors)
    ax.set_title("Trip demand by hour of day (evening peak highlighted)", fontweight="bold")
    ax.set_xlabel("Hour of day"); ax.set_ylabel("Trips"); ax.set_xticks(range(0, 24, 2))
    fig.tight_layout(); fig.savefig(FIGS / "01_demand_by_hour.png", dpi=140); plt.close(fig)

    # 2. trips by day of week
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    d = df.groupby(df["pickup"].dt.day_name()).size().reindex(order)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    colors = [orange if v == d.max() else blue for v in d.values]
    ax.bar([x[:3] for x in d.index], d.values, color=colors)
    ax.set_title("Trips by day of week", fontweight="bold")
    ax.set_ylabel("Trips")
    fig.tight_layout(); fig.savefig(FIGS / "02_trips_by_weekday.png", dpi=140); plt.close(fig)

    # 3. distance distribution
    fig, ax = plt.subplots(figsize=(9, 3.2))
    ax.hist(df["distance"], bins=40, color=blue, edgecolor="white")
    ax.axvline(df["distance"].median(), color=orange, linestyle="--", linewidth=2,
               label=f"Median {df['distance'].median():.2f} mi")
    ax.set_title("Distribution of trip distance", fontweight="bold")
    ax.set_xlabel("Trip distance (miles)"); ax.set_ylabel("Trips"); ax.legend()
    fig.tight_layout(); fig.savefig(FIGS / "03_distance_distribution.png", dpi=140); plt.close(fig)

    # 4. revenue by borough
    g = df.groupby("pickup_borough")["total"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.barh(g.index, g.values, color=blue)
    for i, v in enumerate(g.values):
        ax.text(v, i, f" ${v:,.0f}", va="center", fontsize=9)
    ax.set_title("Revenue by pickup borough", fontweight="bold"); ax.set_xlabel("Revenue ($)")
    fig.tight_layout(); fig.savefig(FIGS / "04_revenue_by_borough.png", dpi=140); plt.close(fig)

    # 5. payment mix
    pm = df.groupby("payment").size()
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.pie(pm.values, labels=[f"{i}\n{v:,} trips" for i, v in pm.items()],
           colors=[blue, "#B9C2CC"], autopct="%1.1f%%", startangle=90,
           wedgeprops=dict(width=0.42))
    ax.set_title("Share of trips by payment method", fontweight="bold")
    fig.tight_layout(); fig.savefig(FIGS / "05_payment_mix.png", dpi=140); plt.close(fig)

    # 6. revenue by distance band
    bands = pd.cut(df["distance"], [0, 1, 3, 5, 10, np.inf], right=False,
                   labels=["<1 mi", "1-3 mi", "3-5 mi", "5-10 mi", "10+ mi"])
    rb = df.groupby(bands, observed=True)["total"].sum()
    fig, ax = plt.subplots(figsize=(8, 3.2))
    colors = [orange if b == "10+ mi" else blue for b in rb.index]
    ax.bar(rb.index.astype(str), rb.values, color=colors)
    for i, v in enumerate(rb.values):
        ax.text(i, v, f"${v/1000:.1f}k", ha="center", va="bottom", fontsize=9)
    ax.set_title("Revenue by trip-distance band", fontweight="bold"); ax.set_ylabel("Revenue ($)")
    fig.tight_layout(); fig.savefig(FIGS / "06_revenue_by_distance.png", dpi=140); plt.close(fig)

    print(f"6 charts written to {FIGS}\n")


# ---------------------------------------------------------------------------
def main():
    raw = load_raw()
    df = clean(raw)
    headline(df)
    tipping_by_payment(df)
    by_borough(df)
    by_hour(df)
    by_distance_band(df)
    make_charts(df)
    print("Done.")


if __name__ == "__main__":
    main()
