import pandas as pd
import pandera.pandas as pa

Readings = pa.DataFrameSchema(
    {"site_id": pa.Column(str), "taken_at": pa.Column("datetime64[ns]", coerce=True)},
    unique=["site_id", "taken_at"],  # no site has two readings at one time
)

if __name__ == "__main__":
    df = pd.DataFrame({"site_id": ["007", "007"], "taken_at": ["2026-03-01", "2026-03-01"]})
    try:
        Readings.validate(df, lazy=True)
    except pa.errors.SchemaErrors as err:
        print(err.failure_cases[["column", "check", "failure_case", "index"]])
