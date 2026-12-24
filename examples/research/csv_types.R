print(read.csv("sites.csv"))

# Say what the columns are, and which codes mean "missing"
sites <- read.csv(
  "sites.csv",
  colClasses = c(
    site_id = "character",
    country = "character",
    visited = "Date"
  ),
  na.strings = c("", "-999")
)
print(sites)
