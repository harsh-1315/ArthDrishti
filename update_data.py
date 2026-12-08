
from pathlib import Path
import pandas as pd

from src.economic_data import (
    get_gdp_growth,
    get_inflation,
    get_repo_rate,
    get_unemployment
)

from src.rbi_live import get_live_rbi_rates_df


# Output directory
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def save_dataset(name, loader, source):

    try:
        print(f"\nUpdating {name}...")

        df = loader()

        if df.empty:
            raise ValueError("Dataset is empty.")

        # Save safely so a failed update doesn't
        # overwrite the previous successful dataset.
        output_path = OUTPUT_DIR / f"{name}.csv"
        temp_path = OUTPUT_DIR / f"{name}.tmp"

        df.to_csv(temp_path, index=False)
        temp_path.replace(output_path)

        # Identify latest observation
        date_column = next(
            (
                col for col in [
                    "Date",
                    "Month",
                    "Year",
                    "Retrieved At"
                ]
                if col in df.columns
            ),
            None
        )

        latest_observation = (
            str(df[date_column].max())
            if date_column else "Not available"
        )

        # Record update information
        record = {
            "Dataset": name,
            "Source": source,
            "Updated At (UTC)": pd.Timestamp.now(
                tz="UTC"
            ).isoformat(),
            "Latest Observation": latest_observation,
            "Number of Records": len(df),
            "Status": "Success"
        }

        print(f"Successfully updated {name}")
        print(f"Latest observation: {latest_observation}")
        print(f"Records: {len(df)}")

    except Exception as error:

        print(f"Failed to update {name}: {error}")

        record = {
            "Dataset": name,
            "Source": source,
            "Updated At (UTC)": pd.Timestamp.now(
                tz="UTC"
            ).isoformat(),
            "Latest Observation": "Unavailable",
            "Number of Records": 0,
            "Status": f"Failed: {error}"
        }

    # Maintain update history
    log_path = OUTPUT_DIR / "update_log.csv"

    pd.DataFrame([record]).to_csv(
        log_path,
        mode="a",
        header=not log_path.exists(),
        index=False
    )


def update_all_data():

    datasets = [
        (
            "gdp_growth",
            get_gdp_growth,
            "World Bank API"
        ),
        (
            "inflation",
            get_inflation,
            "World Bank API"
        ),
        (
            "repo_rate",
            get_repo_rate,
            "RBI DBIE Excel"
        ),
        (
            "unemployment",
            get_unemployment,
            "MoSPI PLFS Excel"
        ),
        (
            "rbi_live_rates",
            get_live_rbi_rates_df,
            "RBI Official Homepage"
        )
    ]

    for name, loader, source in datasets:
        save_dataset(name, loader, source)

    print("\nData pipeline execution completed.")


if __name__ == "__main__":
    update_all_data()
