
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/processed")


def load_gdp_growth():
    df = pd.read_csv(DATA_DIR / "gdp_growth.csv")
    return df.sort_values("Year").reset_index(drop=True)


def load_inflation():
    df = pd.read_csv(DATA_DIR / "inflation.csv")
    return df.sort_values("Year").reset_index(drop=True)


def load_repo_rate():
    df = pd.read_csv(DATA_DIR / "repo_rate.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df.sort_values("Date").reset_index(drop=True)


def load_unemployment():
    df = pd.read_csv(DATA_DIR / "unemployment.csv")
    df["Month"] = pd.to_datetime(df["Month"])
    return df.sort_values("Month").reset_index(drop=True)
