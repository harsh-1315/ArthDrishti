
import requests
import re
from html import unescape
from html.parser import HTMLParser
from datetime import datetime, timezone, timedelta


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

    return rates


if __name__ == "__main__":
    try:
        rates = get_live_rbi_rates()

        print("\nRBI LIVE POLICY RATES")
        print("=" * 35)

        for name, value in rates.items():
            print(f"{name}: {value:.2f}%")

        print("=" * 35)
        print("Source: Reserve Bank of India")
        print("Retrieved:", datetime.now().astimezone())

    except Exception as error:
        print("RBI data retrieval failed:", error)
