| Tool | Number sent as text | Missing field | Out of range | Unknown category | Extra field | Null in optional field |
|---|---|---|---|---|---|---|
| JSON Schema | Rejects | Rejects | Rejects | Rejects | Rejects | Rejects |
| dataclass | **Lets through** | Rejects | **Lets through** | **Lets through** | Rejects | Accepts |
| Pydantic | Converts | Rejects | Rejects | Rejects | Drops it | Accepts |
| Pydantic (strict) | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| msgspec | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| jsonlite | **Lets through** | **Lets through** | **Lets through** | **Lets through** | Keeps it | Accepts |
| jsonlite + checkmate | Rejects | Rejects | Rejects | Rejects | Keeps it | Accepts |
| Zod | Rejects | Rejects | Rejects | Rejects | Drops it | Rejects |
| serde | Rejects | Rejects | **Lets through** | Rejects | Drops it | Accepts |
| serde + garde | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| encoding/json | Rejects | **Fills in 0** | **Lets through** | **Lets through** | Drops it | Accepts |
| encoding/json + validator | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
