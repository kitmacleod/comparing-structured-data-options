from typing import Literal

import anthropic
from pydantic import BaseModel, Field


class Reading(BaseModel):
    station: str = Field(description="Station code, e.g. LHR")
    temp_c: float | None = Field(ge=-90, le=60, description="Air temperature in Celsius, null if not given")
    status: Literal["ok", "suspect", "unknown"]


def extract(text: str) -> Reading:
    client = anthropic.Anthropic()  # finds your credentials in the environment
    response = client.messages.parse(
        model="claude-opus-5-6",
        max_tokens=16000,
        messages=[{"role": "user", "content": f"Extract the weather reading:\n\n{text}"}],
        output_format=Reading,
    )
    if response.stop_reason != "end_turn":  # refused, or cut short
        raise RuntimeError(f"No usable reply: {response.stop_reason}")
    return response.parsed_output  # a checked Reading


if __name__ == "__main__":
    print(extract("Heathrow (LHR) was 12.5 degrees at noon. Sensor looked fine."))
