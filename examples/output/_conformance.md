| Language | Tool | Number sent as text | Missing field | Out of range | Unknown category | Extra field | Null in optional field |
|---|---|---|---|---|---|---|---|
| Any | JSON Schema | Rejects | Rejects | Rejects | Rejects | Rejects | Rejects |
| Python | dataclass | **Lets through** | Rejects | **Lets through** | **Lets through** | Rejects | Accepts |
| Python | Pydantic | Converts | Rejects | Rejects | Rejects | Drops it | Accepts |
| Python | Pydantic (strict) | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| Python | msgspec | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| R | jsonlite | **Lets through** | **Lets through** | **Lets through** | **Lets through** | Keeps it | Accepts |
| R | jsonlite + checkmate | Rejects | Rejects | Rejects | Rejects | Keeps it | Accepts |
| JavaScript, TypeScript | Zod | Rejects | Rejects | Rejects | Rejects | Drops it | Rejects |
| Rust | serde | Rejects | Rejects | **Lets through** | Rejects | Drops it | Accepts |
| Rust | serde + garde | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
| Go | encoding/json | Rejects | **Fills in 0** | **Lets through** | **Lets through** | Drops it | Accepts |
| Go | encoding/json + validator | Rejects | Rejects | Rejects | Rejects | Drops it | Accepts |
