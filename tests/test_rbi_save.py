
from src.rbi_live import save_live_rbi_rates

print("Fetching and saving RBI rates...")

df = save_live_rbi_rates()

print("\nSaved data:")
print(df.to_string(index=False))

print("\nFile created successfully:")
print("data/processed/rbi_live_rates.csv")
