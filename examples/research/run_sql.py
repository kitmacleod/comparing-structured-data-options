"""Run each query in a .sql file with DuckDB and print the result."""
import sys
from pathlib import Path

import duckdb

for query in duckdb.extract_statements(Path(sys.argv[1]).read_text()):
    print(duckdb.sql(query.query))
