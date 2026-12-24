library(jsonlite)
library(checkmate)

parse_reading <- function(json) {
  x <- fromJSON(json)
  assert_names(names(x), must.include = c("station", "temp_c", "status"))
  assert_string(x$station, min.chars = 1)
  assert_number(x$temp_c, lower = -90, upper = 60)
  assert_choice(x$status, c("ok", "suspect"))
  assert_string(x$note, null.ok = TRUE)
  x
}
