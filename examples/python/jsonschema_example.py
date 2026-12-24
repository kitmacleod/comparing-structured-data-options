import json
from pathlib import Path

from jsonschema import Draft202012Validator

schema = json.loads((Path(__file__).parent.parent / "reading.schema.json").read_text())
validator = Draft202012Validator(schema)

if __name__ == "__main__":
    bad = {"station": "LHR", "temp_c": 999, "status": "broken"}
    for error in validator.iter_errors(bad):
        print(error.json_path, error.message)
