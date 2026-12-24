"""Turn the conformance results into the Markdown table used in the guide."""
import json
import sys
from pathlib import Path

here = Path(__file__).parent
cases = json.loads((here / "cases.json").read_text())
languages = {
    "JSON Schema": "Any",
    "dataclass": "Python",
    "Pydantic": "Python",
    "Pydantic (strict)": "Python",
    "msgspec": "Python",
    "jsonlite": "R",
    "jsonlite + checkmate": "R",
    "Zod": "JavaScript, TypeScript",
    "serde": "Rust",
    "serde + garde": "Rust",
    "encoding/json": "Go",
    "encoding/json + validator": "Go",
}
results = {}
for path in sys.argv[1:]:
    results.update(json.loads(Path(path).read_text()))


def verdict(case, value):
    if value is None:
        return "Rejects"
    sent = json.loads(case["json"])
    if case["name"] == "valid":
        return "Accepts"
    if case["name"] == "number sent as text":
        return "Converts" if value["temp_c"] == 12.5 else "**Lets through**"
    if case["name"] == "missing field":
        return "**Fills in 0**" if value.get("temp_c") == 0 else "**Lets through**"
    if case["name"] == "extra field":
        return "Keeps it" if "temp_f" in value else "Drops it"
    if case["name"] == "null in optional field":
        return "Accepts"
    return "**Lets through**"


rows = [c for c in cases if c["name"] != "valid"]
assert all(results[t]["valid"] for t in languages), "every tool must accept the valid record"
lines = ["| Language | Tool | " + " | ".join(c["name"].capitalize() for c in rows) + " |",
         "|---" * (len(rows) + 2) + "|"]
for tool, language in languages.items():
    lines.append(f"| {language} | {tool} | " + " | ".join(verdict(c, results[tool][c["name"]]) for c in rows) + " |")
(here / "output" / "_conformance.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
