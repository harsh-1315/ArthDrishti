
import requests
import re
import pandas as pd
from html import unescape
from html.parser import HTMLParser
from datetime import datetime


class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.current_row = []
        self.current_cell = ""
        self.in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.current_row = []
        elif tag in ("th", "td"):
            self.current_cell = ""
            self.in_cell = True

    def handle_data(self, data):
        if self.in_cell:
            self.current_cell += data

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.in_cell:
            self.current_row.append(" ".join(self.current_cell.split()))
            self.in_cell = False
        elif tag == "tr" and self.current_row:
            self.rows.append(self.current_row)


def get_live_rbi_rates():
    url = "https://www.rbi.org.in/"

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30
    )
    response.raise_for_status()

    parser = TableParser()
    parser.feed(unescape(response.text))

    wanted = {
        "Policy Repo Rate": "Repo Rate (%)",
        "Standing Deposit Facility Rate": "SDF Rate (%)",
        "Marginal Standing Facility Rate": "MSF Rate (%)",
        "Bank Rate": "Bank Rate (%)"
    }

    rates = {}

    for row in parser.rows:
        if len(row) >= 2:
            label = row[0].strip().rstrip(":")
            value = row[1].strip().lstrip(":").strip()

            if label in wanted:
                match = re.search(r"\d+(?:\.\d+)?", value)

                if match:
                    rates[wanted[label]] = float(match.group())

    missing = set(wanted.values()) - set(rates)

    if missing:
        raise ValueError(f"Missing RBI rates: {sorted(missing)}")

    return {
        "Retrieved At": datetime.now().astimezone().isoformat(),
        **rates
    }


def get_live_rbi_rates_df():
    return pd.DataFrame([get_live_rbi_rates()])

from pathlib import Path


def save_live_rbi_rates():
    data = get_live_rbi_rates_df()

    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "rbi_live_rates.csv"
    temp_file = output_dir / "rbi_live_rates.tmp"

    data.to_csv(temp_file, index=False)
    temp_file.replace(output_file)

    return data
