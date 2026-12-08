
def analyse_unemployment(df):
    if len(df) < 2:
        return "Insufficient data to analyse unemployment."

    latest = df.iloc[-1]["Unemployment Rate (%)"]
    previous = df.iloc[-2]["Unemployment Rate (%)"]
    change = latest - previous

    if change < 0:
        return (
            f"Unemployment declined from {previous:.2f}% "
            f"to {latest:.2f}%, a decrease of {abs(change):.2f} "
            "percentage points. This may indicate an improvement "
            "in measured labour-market conditions."
        )

    elif change > 0:
        return (
            f"Unemployment increased from {previous:.2f}% "
            f"to {latest:.2f}%, an increase of {change:.2f} "
            "percentage points. This is worth monitoring."
        )

    return f"Unemployment remained unchanged at {latest:.2f}%."


def analyse_gdp(df):
    if len(df) < 2:
        return "Insufficient data to analyse GDP growth."

    latest = df.iloc[-1]["GDP Growth (%)"]
    previous = df.iloc[-2]["GDP Growth (%)"]
    change = latest - previous

    if change > 0:
        return (
            f"GDP growth increased from {previous:.2f}% "
            f"to {latest:.2f}%, suggesting an acceleration "
            "in annual economic growth."
        )

    elif change < 0:
        return (
            f"GDP growth decreased from {previous:.2f}% "
            f"to {latest:.2f}%, suggesting a slowdown "
            "in annual economic growth."
        )

    return f"GDP growth remained unchanged at {latest:.2f}%."


def analyse_inflation(df):
    if len(df) < 2:
        return "Insufficient data to analyse inflation."

    latest = df.iloc[-1]["Inflation (%)"]
    previous = df.iloc[-2]["Inflation (%)"]
    change = latest - previous

    if change > 0:
        return (
            f"Inflation increased from {previous:.2f}% "
            f"to {latest:.2f}%. Consumer prices are rising "
            "at a faster rate than in the previous observation."
        )

    elif change < 0:
        return (
            f"Inflation decreased from {previous:.2f}% "
            f"to {latest:.2f}%. Consumer prices are rising "
            "at a slower rate than in the previous observation."
        )

    return f"Inflation remained unchanged at {latest:.2f}%."



def analyse_repo_rate(df):

    if len(df) < 2:
        return "Insufficient data to analyse repo-rate movements."

    df = df.sort_values("Date").copy()

    # Find dates when the repo rate actually changed
    changes = df[
        df["Repo Rate (%)"].ne(
            df["Repo Rate (%)"].shift()
        )
    ].copy()

    if len(changes) < 2:
        return "No previous repo-rate change is available for comparison."

    latest_change = changes.iloc[-1]
    previous_change = changes.iloc[-2]

    latest_rate = latest_change["Repo Rate (%)"]
    previous_rate = previous_change["Repo Rate (%)"]

    difference = latest_rate - previous_rate

    latest_date = latest_change["Date"].strftime("%d %B %Y")

    if difference > 0:
        return (
            f"The most recent repo-rate change occurred on "
            f"{latest_date}. The RBI increased the rate from "
            f"{previous_rate:.2f}% to {latest_rate:.2f}%, "
            f"an increase of {difference:.2f} percentage points. "
            "This represents monetary tightening."
        )

    elif difference < 0:
        return (
            f"The most recent repo-rate change occurred on "
            f"{latest_date}. The RBI reduced the rate from "
            f"{previous_rate:.2f}% to {latest_rate:.2f}%, "
            f"a decrease of {abs(difference):.2f} percentage points. "
            "This represents monetary easing."
        )

    return "The most recent policy-rate observations show no change."

