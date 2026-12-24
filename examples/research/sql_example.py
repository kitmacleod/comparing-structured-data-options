from pathlib import Path

import duckdb

db = duckdb.connect()
db.execute(Path("sql_rules.sql").read_text())
db.execute("INSERT INTO site VALUES ('007', 'NA')")

attempts = {
    "good": "('007', '2026-03-01 12:00', 21.4, 'ok')",
    "same site and time": "('007', '2026-03-01 12:00', 22.0, 'ok')",
    "too hot": "('007', '2026-03-01 13:00', 999, 'ok')",
    "unknown site": "('999', '2026-03-01 12:00', 21.4, 'ok')",
    "no temperature": "('007', '2026-03-01 14:00', NULL, 'suspect')",
}
for name, row in attempts.items():
    try:
        db.execute(f"INSERT INTO reading VALUES {row}")
        print(f"{name}: accepted")
    except duckdb.ConstraintException as err:
        print(f"{name}: {str(err).splitlines()[0]}")
