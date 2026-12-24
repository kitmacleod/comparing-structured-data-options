from dataclasses import dataclass
from typing import Literal


@dataclass
class Reading:
    station: str
    temp_c: float
    status: Literal["ok", "suspect"]
    note: str | None = None


if __name__ == "__main__":
    print(Reading("LHR", 12.5, "ok"))
    # Nothing checks the types at runtime:
    print(Reading("LHR", "warm", "broken"))
