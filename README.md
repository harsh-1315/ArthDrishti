
# ArthDrishti 🇮🇳

### Indian Economic Intelligence Platform

ArthDrishti is a Python-based economic data platform designed to collect, visualize, and analyse key Indian economic indicators.

## Features

- GDP growth tracking
- Consumer Price Index inflation tracking
- RBI repo rate monitoring
- Unemployment rate tracking
- Interactive economic dashboards
- Automated data processing pipeline
- Basic economic trend analysis

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Requests

## Project Structure

```text
EconomyTracker/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── economic_data.py
│   ├── economic_analysis.py
│   └── processed_data.py
├── app.py
├── update_data.py
├── requirements.txt
└── README.md
```

## Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

Update datasets:

```bash
python update_data.py
```

## Data Sources

- World Bank Open Data
- Reserve Bank of India (DBIE)
- Ministry of Statistics and Programme Implementation (MoSPI)

## Project Status

Under active development.
