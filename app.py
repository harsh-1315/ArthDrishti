
import streamlit as st
import plotly.express as px
from src.processed_data import (
    load_gdp_growth,
    load_inflation,
    load_repo_rate,
    load_unemployment
)
from src.economic_analysis import (
    analyse_unemployment,
    analyse_gdp,
    analyse_inflation,
    analyse_repo_rate
)
st.set_page_config(
    page_title="ArthDrishti | Indian Economy",
    page_icon="🇮🇳",
    layout="wide"
)

st.title("🇮🇳 ArthDrishti")
st.subheader("Indian Economic Intelligence Platform")

st.write(
    "Understand India's economy through data, "
    "visualizations and economic insights."
)

st.divider()

st.header("India Economic Overview")

col1, col2, col3, col4 = st.columns(4)

# GDP Growth
with col1:
    gdp_df = load_gdp_growth()
    latest_gdp = gdp_df.iloc[-1]
    st.metric(
        "GDP Growth",
        f"{latest_gdp['GDP Growth (%)']:.2f}%"
    )

# Inflation
with col2:
    inflation_df = load_inflation()
    latest_inflation = inflation_df.iloc[-1]
    st.metric(
        "Inflation (CPI)",
        f"{latest_inflation['Inflation (%)']:.2f}%"
    )

# RBI Repo Rate
with col3:
    repo_df = load_repo_rate()
    latest_repo = repo_df.iloc[-1]
    st.metric(
        "RBI Repo Rate",
        f"{latest_repo['Repo Rate (%)']:.2f}%"
    )

# Unemployment
# Unemployment
with col4:
    unemployment_df = load_unemployment()
    latest_unemployment = unemployment_df.iloc[-1]
    st.metric(
        "Unemployment",
        f"{latest_unemployment['Unemployment Rate (%)']:.2f}%"
    )
# Calculate changes in economic indicators

gdp_change = (
    gdp_df.iloc[-1]["GDP Growth (%)"] -
    gdp_df.iloc[-2]["GDP Growth (%)"]
)

inflation_change = (
    inflation_df.iloc[-1]["Inflation (%)"] -
    inflation_df.iloc[-2]["Inflation (%)"]
)

repo_change = (
    repo_df.iloc[-1]["Repo Rate (%)"] -
    repo_df.iloc[-2]["Repo Rate (%)"]
)

unemployment_change = (
    unemployment_df.iloc[-1]["Unemployment Rate (%)"] -
    unemployment_df.iloc[-2]["Unemployment Rate (%)"]
)
st.subheader("Change from Previous Observation")

change_col1, change_col2, change_col3, change_col4 = st.columns(4)

with change_col1:
    st.metric(
        "GDP Growth Change",
        f"{gdp_change:+.2f} pp"
    )

with change_col2:
    st.metric(
        "Inflation Change",
        f"{inflation_change:+.2f} pp"
    )

with change_col3:
    st.metric(
        "Repo Rate Change",
        f"{repo_change:+.2f} pp"
    )

with change_col4:
    st.metric(
        "Unemployment Change",
        f"{unemployment_change:+.2f} pp"
    )
st.header("Economic Statistics")
# Economic Insights

# Economic Insights

st.header("Economic Insights")

st.subheader("GDP Growth Analysis")
st.info(analyse_gdp(gdp_df))

st.subheader("Inflation Analysis")
st.info(analyse_inflation(inflation_df))

st.subheader("RBI Monetary Policy Analysis")
st.info(analyse_repo_rate(repo_df))

st.subheader("Labour Market Analysis")
st.info(analyse_unemployment(unemployment_df))

st.caption(
    "These interpretations compare consecutive observations "
    "within each dataset. They describe movements, not proven "
    "causal relationships or complete assessments of the economy."
)

st.divider()

st.header("India GDP Growth Analysis")

try:
    df = load_gdp_growth()

    fig = px.line(
        df,
        x="Year",
        y="GDP Growth (%)",
        title="India: Annual GDP Growth",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption("Source: World Bank Open Data")

    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"Could not retrieve GDP data: {e}")

st.divider()

st.header("India Inflation Analysis")

try:
    inflation_df = load_inflation()

    inflation_fig = px.line(
        inflation_df,
        x="Year",
        y="Inflation (%)",
        title="India: Annual Consumer Price Inflation",
        markers=True
    )

    st.plotly_chart(
        inflation_fig,
        use_container_width=True
    )

    st.caption("Source: World Bank Open Data")

    st.dataframe(
        inflation_df,
        use_container_width=True
    )

except Exception as e:
    st.error(f"Could not retrieve inflation data: {e}")

st.divider()

st.header("Reserve Bank of India — Repo Rate")

try:

    repo_df = load_repo_rate()

    latest_rate = repo_df.iloc[-1]["Repo Rate (%)"]

    latest_date = repo_df.iloc[-1]["Date"]

    st.metric(
        "Latest Repo Rate",
        f"{latest_rate:.2f}%",
        help="Latest observation in your downloaded RBI dataset"
    )

    st.caption(
        f"Effective date: {latest_date.strftime('%d %B %Y')}"
    )

    repo_fig = px.line(
        repo_df,
        x="Date",
        y="Repo Rate (%)",
        title="Historical RBI Policy Repo Rate",
        markers=True
    )

    st.plotly_chart(
        repo_fig,
        use_container_width=True
    )

    st.dataframe(
        repo_df,
        use_container_width=True
    )

    st.caption("Source: Reserve Bank of India — DBIE")

except Exception as e:

    st.error(f"Could not retrieve RBI data: {e}")
# Unemployment Trend
st.subheader("India Unemployment Rate")

unemployment_df = load_unemployment()

fig = px.line(
    unemployment_df,
    x="Month",
    y="Unemployment Rate (%)",
    title="Monthly Unemployment Rate in India (Age 15+, CWS)"
)

fig.update_layout(
    xaxis_title="Month",
    yaxis_title="Unemployment Rate (%)"
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Source: Ministry of Statistics and Programme Implementation (MoSPI), "
    "Periodic Labour Force Survey (PLFS). "
    "Measure: Current Weekly Status (CWS), persons aged 15 years and above, "
    "Rural + Urban."
)