# Every eligible candidate must predict every target session.
score_market <- function(d, phase, symbol, forests, path = NULL) {
  if (phase == "validation") d <- d[d$split != "test", ]
  targets <- which(d$split == phase)
  message("Scoring ", symbol, " / ", phase, " (", length(targets), " targets)")
  predictions <- do.call(rbind, lapply(targets, function(i) classical(d[seq_len(i - 1), ])))
  if (forests) predictions <- cbind(predictions, forest_forecasts(d, targets))
  training_returns <- diff(d$log_close[d$split == "train"])
  scale <- mean(abs(diff(training_returns)))
  if (!is.finite(scale) || scale <= 0) stop("Training scale must be positive")
  actual <- d$log_return[targets]
  price <- d$close[targets]
  previous <- d$close[targets - 1]
  if (!is.null(path)) {
    # Keep a row per session so a student can verify the first forecast by hand.
    detail <- data.frame(origin = d$day[targets - 1], target = d$day[targets],
                         previous_close = previous, close = price,
                         actual_return = actual, predictions)
    write.csv(detail, file.path(path, paste0(symbol, "_returns.csv")), row.names = FALSE)
  }
  one_score <- function(name) {
    f <- predictions[, name]
    e <- actual - f
    # Never drop failed forecasts to improve a score.
    data.frame(market = symbol, model = name, n = length(e), failed = sum(!is.finite(f)),
               MAE = mean(abs(e)), RMSE = sqrt(mean(e^2)), MASE = mean(abs(e)) / scale,
               price_MAE = mean(abs(price - previous * exp(f))))
  }
  do.call(rbind, lapply(colnames(predictions), one_score))
}

choose_rules <- function(scores) {
  valid <- subset(scores, failed == 0 & is.finite(MASE))
  best <- function(table) table$model[order(table$MASE, table$model)[1]]
  local <- vapply(split(valid, valid$market), best, character(1))
  if (length(local) != length(unique(scores$market))) stop("No valid rule for a market")
  shared <- names(which(table(valid$model) == length(local)))
  if (!length(shared)) stop("No valid shared rule")
  averages <- aggregate(MASE ~ model, valid[valid$model %in% shared, ], mean)
  list(local = local, common = best(averages))
}

run_phase <- function(markets, phase, forests = FALSE, choices = NULL, path = NULL) {
  stopifnot(phase %in% c("validation","test"))
  if (phase == "test" && is.null(choices)) stop("Choose rules on validation first")
  rows <- list()
  for (s in names(markets)) {
    scores <- score_market(markets[[s]], phase, s, forests, path)
    if (phase == "validation") {
      rows[[s]] <- scores[order(scores$MASE, scores$model), ]
    } else {
      roles <- c(local = choices$local[[s]], common = choices$common, no_change = "zero")
      chosen <- scores[match(roles, scores$model), ]
      if (anyNA(chosen$model) || any(chosen$failed > 0)) stop("Selected model failed. Do not reselect.")
      rows[[s]] <- data.frame(role = names(roles), chosen, row.names = NULL)
    }
  }
  result <- do.call(rbind, rows)
  rownames(result) <- NULL
  result
}
