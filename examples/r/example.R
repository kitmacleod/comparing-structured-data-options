source("reading.R")

str(parse_reading('{"station": "LHR", "temp_c": 12.5, "status": "ok"}'))

tryCatch(
  parse_reading('{"station": "LHR", "temp_c": 999, "status": "ok"}'),
  error = function(e) cat(conditionMessage(e), "\n")
)

# An array of objects becomes a data frame, one row per object
readings <- fromJSON('[
  {"station": "LHR", "temp_c": 12.5, "status": "ok"},
  {"station": "EDI", "temp_c": 4.1, "status": "suspect", "note": "sensor iced"}
]')
print(readings)
