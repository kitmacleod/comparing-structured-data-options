from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Reading(BaseModel):
    station: str = Field(min_length=1, description="Station code")
    temp_c: float = Field(ge=-90, le=60, description="Air temperature in Celsius")
    status: Literal["ok", "suspect"]
    note: str | None = None


if __name__ == "__main__":
    print(Reading.model_validate_json('{"station": "LHR", "temp_c": 12.5, "status": "ok"}'))

    try:
        Reading.model_validate_json('{"station": "LHR", "temp_c": 999, "status": "broken"}')
    except ValidationError as err:
        for problem in err.errors():
            print(problem["loc"], problem["msg"])

    print(Reading.model_json_schema()["properties"]["temp_c"])
