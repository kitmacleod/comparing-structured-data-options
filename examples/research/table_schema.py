from frictionless import Resource, Schema

resource = Resource(path="sites.csv", schema=Schema.from_descriptor("sites.schema.json"))
report = resource.validate()
for row, field, message in report.flatten(["rowNumber", "fieldName", "message"]):
    print(row, field, message)
