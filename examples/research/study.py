from datetime import date
from typing import Self

from pydantic import AwareDatetime, BaseModel, Field, ValidationError, model_validator


class Visit(BaseModel):
    taken_at: AwareDatetime  # refuses a time with no time zone
    temp_c: float = Field(ge=-90, le=60)


class Study(BaseModel):
    starts: date
    ends: date
    visits: list[Visit]  # records inside records are checked too

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.ends < self.starts:
            raise ValueError("ends must not be before starts")
        return self


if __name__ == "__main__":
    for text in [
        '{"starts": "2026-03-01", "ends": "2026-02-01", "visits": []}',
        """{"starts": "2026-03-01", "ends": "2026-04-01", "visits": [
            {"taken_at": "2026-03-01T12:00:00Z", "temp_c": 21.4},
            {"taken_at": "2026-03-02T12:00:00", "temp_c": 999}]}""",
    ]:
        try:
            print(Study.model_validate_json(text))
        except ValidationError as err:
            for problem in err.errors():
                print(problem["loc"], problem["msg"])
