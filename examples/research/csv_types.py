import pandas as pd

print(pd.read_csv("sites.csv"))

# Say what the columns are, and which codes mean "missing"
sites = pd.read_csv(
    "sites.csv",
    dtype={"site_id": "string", "country": "string"},
    parse_dates=["visited"],
    keep_default_na=False,
    na_values={"temp_c": ["", "-999"]},
)
print(sites)

# Parquet keeps the types, so the next person doesn't have to guess
sites.to_parquet("sites.parquet")
print(pd.read_parquet("sites.parquet").dtypes)
