
from src.rbi_live import get_live_rbi_rates_df

df = get_live_rbi_rates_df()

print("\nLIVE RBI DATA")
print(df.to_string(index=False))

print("\nData types:")
print(df.dtypes)
