source("reading.R")

cases <- fromJSON("../cases.json")
run <- function(parse) {
  out <- lapply(cases$json, function(j) tryCatch(parse(j), error = function(e) NULL))
  setNames(out, cases$name)
}
cat(toJSON(
  list("jsonlite" = run(fromJSON), "jsonlite + checkmate" = run(parse_reading)),
  auto_unbox = TRUE, null = "null"
))
