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
(cd javascript
 npm install --silent
 node example.js > "$out/zod.txt"
 node conformance.js > "$tmp/javascript.json")
(cd rust
 cargo run -q --bin example > "$out/rust.txt"
 cargo run -q --bin conformance > "$tmp/rust.json")
(cd go
 go run . > "$out/go.txt"
 go run . conformance > "$tmp/go.json")
(cd r
 Rscript example.R > "$out/r.txt"
 Rscript conformance.R > "$tmp/r.json")

python3 summarise.py "$tmp"/*.json
