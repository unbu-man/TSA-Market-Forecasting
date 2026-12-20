# Bitcoin and gold | RStudio study project
# Open TSA_Market.Rproj. Run each numbered section with Cmd + Enter, or click Source.
# The default example needs only base R. All demo observations are invented.
source("R/01_data.R")
source("R/02_models.R")
source("R/03_evaluation.R")

# 1. Forecast a fourth close. Try changing 125 to 134, then run this block again.
prices <- c(100, 105, 121)
known_returns <- diff(log(prices))
predicted_return <- c(zero = 0, mean = mean(known_returns), momentum = tail(known_returns, 1))
predicted_price <- tail(prices, 1) * exp(predicted_return)
actual_price <- 125
print(round(cbind(predicted_return, predicted_price,
                  dollar_error = abs(actual_price - predicted_price)), 5))

# 2. Choose your inputs. For the original private archive, see the guide.
mode <- "demo"                  # "demo" or "archive"
archive <- "tsa_colab_inputs.zip"
include_forests <- FALSE        # TRUE adds both Python forests after setup
out <- file.path("output", paste0(mode, if (include_forests) "_12" else "_10"))
dir.create(out, recursive = TRUE, showWarnings = FALSE)
markets <- load_markets(mode, archive)
cat("\nData source:", mode, "\n")
print(sapply(markets, function(d) table(d$split)))

# 3. Use only training observations to study dependence.
diagnostics <- training_diagnostics(markets, file.path(out, "training.pdf"), mode)
print(diagnostics, row.names = FALSE)
write.csv(diagnostics, file.path(out, "diagnostics.csv"), row.names = FALSE)

# 4. Validation chooses the rules. Each forecast sees only previous sessions.
validation <- run_phase(markets, "validation", include_forests)
choices <- choose_rules(validation)
print(choices)
write.csv(validation, file.path(out, "validation.csv"), row.names = FALSE)

# 5. Test those same rules without changing them. The mean can still update.
test <- run_phase(markets, "test", include_forests, choices, path = out)
print(test, row.names = FALSE)
write.csv(test, file.path(out, "test.csv"), row.names = FALSE)
cat("\nSee", out, "for this study run. Keep market-derived files private.\n")
