# Only the history BEFORE the target reaches these models.
training_diagnostics <- function(markets, path, mode) {
  pdf(path, width = 10, height = 7.2)
  on.exit(dev.off())
  par(mfrow = c(2, 2), mar = c(4,4,3,1), oma = c(0,0,3,0), col.main = "#143650")
  rows <- list()
  for (s in names(markets)) {
    d <- subset(markets[[s]], split == "train")
    p <- d$log_close
    r <- diff(p)
    plot(d$day, p, type = "l", col = "#12695C", xlab = "Date", ylab = "Log price", main = "Log close")
    plot(d$day[-1], r, type = "l", col = "#12695C", xlab = "Date", ylab = "Log return", main = "First difference")
    acf(r, lag.max = 20, main = "Return ACF", col = "#143650")
    pacf(r, lag.max = 20, main = "Return PACF", col = "#143650")
    mtext(paste(s, " | Training only |", mode), outer = TRUE, font = 2, cex = 1.3)
    lb <- function(x) Box.test(x, lag = 10, type = "Ljung-Box")$p.value
    row <- data.frame(market = s, returns = length(r), sd_return = sd(r),
                      lag1 = acf(r, plot = FALSE)$acf[2], LB_p = lb(r), LB_squared_p = lb(r^2))
    if (requireNamespace("tseries", quietly = TRUE)) {
      row$ADF_log_price <- tseries::adf.test(p)$p.value
      row$KPSS_log_price <- tseries::kpss.test(p)$p.value
      row$ADF_return <- tseries::adf.test(r)$p.value
      row$KPSS_return <- tseries::kpss.test(r)$p.value
    }
    rows[[s]] <- row
  }
  if (!requireNamespace("tseries", quietly = TRUE)) message("Install tseries to add ADF and KPSS.")
  do.call(rbind, rows)
}

classical <- function(history) {
  p <- history$log_close
  r <- diff(p)
  time <- seq_along(p)
  next_time <- data.frame(time = length(p) + 1)
  # A trend predicts log PRICE. Subtract the current log price to get a RETURN.
  trend_return <- function(fit) as.numeric(predict(fit, next_time)) - tail(p, 1)
  arima_return <- function(order) {
    level <- order[2] == 1
    x <- if (level) p else r
    tryCatch({
      fit <- stats::arima(x, order = order, include.mean = !level, method = "ML",
                          optim.control = list(maxit = 1000))
      if (fit$code != 0) return(NA_real_)
      pred <- as.numeric(predict(fit, n.ahead = 1)$pred)
      if (level) pred - tail(p, 1) else pred
    }, error = function(e) {
      message("Fit failed for ", paste(order, collapse = ","), ": ", conditionMessage(e))
      NA_real_
    })
  }
  c(zero = 0, mean = mean(r), momentum = tail(r, 1),
    trend_linear = trend_return(lm(p ~ time)),
    trend_quadratic = trend_return(lm(p ~ time + I(time^2))),
    ar1 = arima_return(c(1,0,0)), ar2 = arima_return(c(2,0,0)),
    ma1 = arima_return(c(0,0,1)), arma11 = arima_return(c(1,0,1)),
    arima111 = arima_return(c(1,1,1)))
}

# Optional Python models. Share only this phase's available data, then remove the files.
forest_forecasts <- function(d, targets) {
  python <- Sys.getenv("TSA_PYTHON", unset = ".venv/bin/python")
  if (!file.exists(python)) stop("See the guide to set up Python or set include_forests to FALSE")
  source_file <- tempfile(fileext = ".csv")
  result_file <- tempfile(fileext = ".csv")
  on.exit(unlink(c(source_file, result_file)))
  write.csv(d, source_file, row.names = FALSE)
  phase <- unique(d$split[targets])
  stopifnot(length(phase) == 1L)
  status <- system2(python, c("Python/forests.py", phase, shQuote(source_file), shQuote(result_file)))
  if (status != 0L) stop("Python forecast failed. Check your environment and requirements.")
  result <- read.csv(result_file, colClasses = c(day = "character"))
  if (!identical(result$day, as.character(d$day[targets]))) stop("Forecast dates do not match")
  as.matrix(result[, c("rf_lags", "rf_ohlc")])
}
