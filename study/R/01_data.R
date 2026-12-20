# Construct a time-ordered table. Keep each market's own calendar.
prepare_market <- function(day, close, split, open, high, low) {
  prices <- cbind(open, high, low, close)
  if (anyNA(day) || anyDuplicated(day) || is.unsorted(day)) stop("Check session dates")
  if (any(!is.finite(prices)) || any(prices <= 0)) stop("Invalid price")
  if (any(low > pmin(open, close)) || any(high < pmax(open, close))) stop("Invalid OHLC")
  if (!identical(unique(split), c("train", "validation", "test")) ||
      any(diff(match(split, c("train", "validation", "test"))) < 0)) stop("Invalid split")
  # Compute once before slicing. The first validation return uses the last training close.
  data.frame(day, open, high, low, close, log_close = log(close),
             log_return = c(NA_real_, diff(log(close))), split)
}

demo_market <- function(volatility, drift) {
  n <- 160L
  day <- as.Date("2000-01-01") + seq_len(n) - 1
  close <- 100 * exp(cumsum(rnorm(n, drift, volatility)))
  open <- c(100, head(close, -1)) * exp(rnorm(n, 0, volatility / 5))
  high <- pmax(open, close) * exp(abs(rnorm(n, 0, volatility / 2)))
  low <- pmin(open, close) * exp(-abs(rnorm(n, 0, volatility / 2)))
  split <- rep(c("train", "validation", "test"), c(120, 20, 20))
  prepare_market(day, close, split, open, high, low)
}

archive_market <- function(archive, symbol) {
  # Check the original raw bytes against the two public Colab fingerprints.
  expected <- c(btcusd = "888a652fcbed0fc6dad93a7189c7dd78328bbb6d1e47d82be861407024196dfa",
                xauusd = "59a982bd30946eb432fcb4767e608660eb2127c368820be7f94a2d414e8ec420")
  path <- paste0("data/raw/", symbol, ".csv")
  entries <- unzip(archive, list = TRUE)
  entry <- entries[entries$Name == path, ]
  if (nrow(entry) != 1 || entry$Length > 1000000) stop("Missing or unexpected archive entry")
  con <- unz(archive, path, open = "rb")
  on.exit(close(con))
  bytes <- readBin(con, "raw", n = entry$Length)
  if (digest::digest(bytes, algo = "sha256", serialize = FALSE) != expected[[symbol]]) {
    stop("Raw CSV differs from the original Colab input")
  }
  d <- read.csv(text = sub("^\ufeff", "", rawToChar(bytes)), colClasses = "character")
  if (!all(c("timestamp", "open", "high", "low", "close") %in% names(d))) stop("Missing fields")
  day <- if (all(grepl("^[0-9]+$", d$timestamp))) {
    as.Date(as.POSIXct(as.numeric(d$timestamp) / 1000, origin = "1970-01-01", tz = "UTC"), tz = "UTC")
  } else as.Date(substr(d$timestamp, 1, 10))
  index <- order(day)
  d <- d[index, ]
  day <- day[index]
  split <- ifelse(day < as.Date("2025-01-01"), "train",
                  ifelse(day < as.Date("2026-01-01"), "validation", "test"))
  expected_counts <- if (symbol == "btcusd") c(1825,365,334) else c(1554,312,285)
  counts <- as.numeric(table(factor(split, levels = c("train","validation","test"))))
  if (!all(counts == expected_counts) || min(day) < as.Date("2020-01-01") ||
      max(day) > as.Date("2026-11-30")) stop("Unexpected input coverage")
  prepare_market(day, as.numeric(d$close), split, as.numeric(d$open),
                 as.numeric(d$high), as.numeric(d$low))
}

load_markets <- function(mode, archive) {
  if (mode == "demo") {
    set.seed(2026)
    return(list(Sim_A = demo_market(0.03, 0), Sim_B = demo_market(0.01, 0.001)))
  }
  if (mode != "archive") stop("Choose demo or archive")
  if (!file.exists(archive)) stop("Provide the original private ZIP or choose demo")
  if (!requireNamespace("digest", quietly = TRUE)) stop("Install digest for archive mode")
  list(BTC = archive_market(archive, "btcusd"), Gold = archive_market(archive, "xauusd"))
}
