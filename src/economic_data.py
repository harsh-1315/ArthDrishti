
import requests
import pandas as pd


def get_gdp_growth():

    url = (
        "https://api.worldbank.org/v2/country/IND/"
        "indicator/NY.GDP.MKTP.KD.ZG"
        "?format=json&per_page=100"
    )

    response = requests.get(url, timeout=20)

    response.raise_for_status()

    data = response.json()

    records = data[1]

    df = pd.DataFrame([
        {
            "Year": int(item["date"]),
            "GDP Growth (%)": item["value"]
        }
        for item in records
        if item["value"] is not None
    ])

    return df.sort_values("Year")

def get_inflation():

    url = (
        "https://api.worldbank.org/v2/country/IND/"
        "indicator/FP.CPI.TOTL.ZG"
        "?format=json&per_page=100"
    )

    response = requests.get(url, timeout=20)

    response.raise_for_status()

    data = response.json()

    records = data[1]

    df = pd.DataFrame([
        {
            "Year": int(item["date"]),
            "Inflation (%)": item["value"]
        }
        for item in records
        if item["value"] is not None
    ])

    return df.sort_values("Year")

def get_repo_rate():

    file_path = "data/rbi_policy_rates.xlsx"

    # Read the original RBI Excel report
    df = pd.read_excel(
        file_path,
        sheet_name="Report 1",
        header=None
    )

    # Extract effective date and repo rate columns
    repo_df = df.iloc[8:, [1, 3]].copy()

    repo_df.columns = ["Date", "Repo Rate (%)"]

    # Convert dates
    repo_df["Date"] = pd.to_datetime(
        repo_df["Date"],
        errors="coerce"
    )

    # Convert repo rate values into numbers
    repo_df["Repo Rate (%)"] = pd.to_numeric(
        repo_df["Repo Rate (%)"],
        errors="coerce"
    )

    # Remove rows without valid dates
    repo_df = repo_df.dropna(subset=["Date"])

    # Sort chronologically
    repo_df = repo_df.sort_values("Date")

    # Current policy repo-rate series
    repo_df = repo_df[
        repo_df["Date"] >= "2011-05-03"
    ].copy()

    # Carry forward unchanged rates
    repo_df["Repo Rate (%)"] = (
        repo_df["Repo Rate (%)"].ffill()
    )

    # Remove rows before the first known rate
    repo_df = repo_df.dropna(
        subset=["Repo Rate (%)"]
    )

    return repo_df.reset_index(drop=True)
def get_unemployment():
    file_path = "data/UR_October_2026.xlsx"

    df = pd.read_excel(file_path, sheet_name="Sheet1", header=1)

    # Remove unwanted spaces from text columns
    df["Sector"] = df["Sector"].astype(str).str.strip()
    df["Age Group"] = df["Age Group"].astype(str).str.strip()

    # Select overall unemployment: Rural + Urban, age 15+
    df = df[
        (df["Sector"] == "Rural + Urban") &
        (df["Age Group"] == "15 years and above")
    ].copy()

    df["Month"] = pd.to_datetime(df["Month"])
    df["Person"] = pd.to_numeric(df["Person"], errors="coerce")

    df = df.dropna(subset=["Month", "Person"])
    df = df.sort_values("Month")

    df = df.rename(columns={
        "Person": "Unemployment Rate (%)"
    })

    return df[["Month", "Unemployment Rate (%)"]].reset_index(drop=True)