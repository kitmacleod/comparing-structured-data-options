"""Feed the shared cases to each Python option. Prints {tool: {case: parsed value or null}}."""
import json
from dataclasses import asdict
from pathlib import Path

import msgspec

import dataclass_example, jsonschema_example, msgspec_example, pydantic_example

cases = json.loads((Path(__file__).parent.parent / "cases.json").read_text())


def check_schema(text):
    data = json.loads(text)
    jsonschema_example.validator.validate(data)
    return data


tools = {
    "JSON Schema": check_schema,
    "dataclass": lambda t: asdict(dataclass_example.Reading(**json.loads(t))),
    "Pydantic": lambda t: pydantic_example.Reading.model_validate_json(t).model_dump(),
    "Pydantic (strict)": lambda t: pydantic_example.Reading.model_validate_json(t, strict=True).model_dump(),
    "msgspec": lambda t: msgspec.to_builtins(msgspec.json.decode(t, type=msgspec_example.Reading)),
}

results = {}
for tool, parse in tools.items():
    results[tool] = {}
    for case in cases:
        try:
            results[tool][case["name"]] = parse(case["json"])
        except Exception:
            results[tool][case["name"]] = None
print(json.dumps(results))
