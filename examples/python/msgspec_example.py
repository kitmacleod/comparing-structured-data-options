from typing import Annotated, Literal

import msgspec


class Reading(msgspec.Struct):
    station: Annotated[str, msgspec.Meta(min_length=1)]
    temp_c: Annotated[float, msgspec.Meta(ge=-90, le=60)]
    status: Literal["ok", "suspect"]
    note: str | None = None


if __name__ == "__main__":
    print(msgspec.json.decode(b'{"station": "LHR", "temp_c": 12.5, "status": "ok"}', type=Reading))

    try:
        msgspec.json.decode(b'{"station": "LHR", "temp_c": 999, "status": "ok"}', type=Reading)
    except msgspec.ValidationError as err:
        print(err)
