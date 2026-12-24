import pandas as pd
import pandera.pandas as pa

Readings = pa.DataFrameSchema(
    {
        "station": pa.Column(str),
        "temp_c": pa.Column(float, pa.Check.in_range(-90, 60)),
        "status": pa.Column(str, pa.Check.isin(["ok", "suspect"])),
    }
)

if __name__ == "__main__":
    df = pd.DataFrame(
        {"station": ["LHR", "EDI"], "temp_c": [12.5, 999.0], "status": ["ok", "ok"]}
    )
    try:
        Readings.validate(df, lazy=True)  # lazy=True reports every failure at once
    except pa.errors.SchemaErrors as err:
        print(err.failure_cases[["column", "check", "failure_case", "index"]])
