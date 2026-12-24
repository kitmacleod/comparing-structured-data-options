#!/usr/bin/env bash
# Runs every example, saves what it prints in output/, and rebuilds the comparison table.
# Needs uv, Node, Rust, Go, and R with jsonlite and checkmate.
set -euo pipefail
cd "$(dirname "$0")"
out="$PWD/output"
tmp="$(mktemp -d)"

(cd python
 for name in dataclass pydantic msgspec pandera jsonschema; do
   uv run --no-project --with-requirements requirements.txt "${name}_example.py" > "$out/$name.txt"
 done
 uv run --no-project --with-requirements requirements.txt conformance.py > "$tmp/python.json")
(cd research
 run() { uv run --no-project --with-requirements requirements.txt "$@"; }
 for name in csv_types table_schema sql_example sql_check study unique_rows agreement; do
   run "$name.py" > "$out/$name.txt"
 done
 run run_sql.py csv_types.sql > "$out/csv_types_sql.txt"
 Rscript csv_types.R > "$out/csv_types_r.txt"
 run gen-shacl reading.linkml.yaml > "$tmp/shapes.ttl"
 run shacl_check.py "$tmp/shapes.ttl" > "$out/shacl.txt"
 run gen-json-schema reading.linkml.yaml > "$tmp/linkml.json"
 python3 -c 'import json, sys; print(json.dumps(json.load(open(sys.argv[1]))["$defs"]["Reading"]["properties"]["temp_c"], indent=2))' "$tmp/linkml.json" > "$out/linkml.txt")
(cd javascript
 npm install --silent
 node example.js > "$out/zod.txt"
 node conformance.js > "$tmp/javascript.json")
(cd rust
 cargo run -q --bin example > "$out/rust.txt"
 cargo run -q --bin conformance > "$tmp/rust.json")
(cd go
 go run ./example > "$out/go.txt"
 go run ./conformance > "$tmp/go.json")
(cd r
 Rscript example.R > "$out/r.txt"
 Rscript conformance.R > "$tmp/r.json")

python3 summarise.py "$tmp"/*.json
