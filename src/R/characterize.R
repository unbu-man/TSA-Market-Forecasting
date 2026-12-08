# Tasks 4–5: training-only EDA and statistical characterization.
# Run from the repository root: Rscript src/R/characterize.R
options(stringsAsFactors=FALSE)
dir.create("figures/eda", recursive=TRUE, showWarnings=FALSE)
dir.create("results", showWarnings=FALSE)
if (!requireNamespace("tseries", quietly=TRUE)) stop("Install tseries first")
all_stats <- list()
for (symbol in c("btcusd","xauusd")) {
  d <- read.csv(file.path("data/processed",paste0(symbol,"_train.csv")))
  d$date <- as.Date(d$date)
  stopifnot(all(d$split=="train"), !is.unsorted(d$date), !anyDuplicated(d$date))
  r <- na.omit(d$log_return); p <- d$log_close
  png(file.path("figures/eda",paste0(symbol,"_diagnostics.png")),width=1400,height=1200,res=140)
  par(mfrow=c(3,2),mar=c(4,4,3,1))
  plot(d$date,p,type="l",xlab="Date",ylab="Log close",main="Log price")
  plot(d$date,d$log_return,type="l",xlab="Date",ylab="Log return",main="Returns")
  hist(r,breaks=40,main="Return distribution",xlab="Return")
  qqnorm(r); qqline(r)
  acf(r,main="Return ACF")
  pacf(r,main="Return PACF")
  dev.off()
  rolling <- stats::filter((d$log_return)^2,rep(1/20,20),sides=1)
  png(file.path("figures/eda",paste0(symbol,"_rolling.png")),width=1400,height=900,res=140)
  par(mfrow=c(2,2))
  plot(d$date,sqrt(rolling),type="l",main="20-session root mean square return",xlab="Date",ylab="RMS")
  plot(r[-length(r)],r[-1],main="Lag 1 plot",xlab="Previous return",ylab="Current return")
  acf(p,main="Log-price ACF"); acf(r^2,main="Squared-return ACF")
  dev.off()
  t <- seq_along(p)
  models <- list(constant=lm(p~1),linear=lm(p~t),quadratic=lm(p~t+I(t^2)))
  trend <- do.call(rbind,lapply(names(models),function(n) {
    m <- models[[n]]
    data.frame(model=n,AIC=AIC(m),BIC=BIC(m),R2=summary(m)$r.squared,
      residual_LB_p=Box.test(residuals(m),lag=10,type="Ljung-Box")$p.value)
  }))
  write.csv(trend,file.path("results",paste0(symbol,"_trend.csv")),row.names=FALSE)
  png(file.path("figures/eda",paste0(symbol,"_trend.png")),width=1400,height=900,res=140)
  par(mfrow=c(2,2))
  plot(t,p,type="l",main="Training trend fits",xlab="Session",ylab="Log close")
  lines(fitted(models$linear),col="blue"); lines(fitted(models$quadratic),col="red")
  plot(resid(models$quadratic),type="l",main="Quadratic residuals")
  plot(fitted(models$quadratic),resid(models$quadratic),main="Residual vs fitted")
  acf(resid(models$quadratic),main="Trend residual ACF")
  dev.off()
  safe <- function(expr) tryCatch(expr,error=function(e) NA_real_)
  ar <- tryCatch(arima(r,order=c(2,0,0)),error=function(e) NULL)
  ma <- tryCatch(arima(r,order=c(0,0,1)),error=function(e) NULL)
  ar_roots <- if(is.null(ar)) NA_complex_ else polyroot(c(1,-coef(ar)[c("ar1","ar2")]))
  ma_roots <- if(is.null(ma)) NA_complex_ else polyroot(c(1,coef(ma)["ma1"]))
  roots <- rbind(data.frame(model="AR2",real=Re(ar_roots),imag=Im(ar_roots),modulus=Mod(ar_roots)),
                 data.frame(model="MA1",real=Re(ma_roots),imag=Im(ma_roots),modulus=Mod(ma_roots)))
  write.csv(roots,file.path("results",paste0(symbol,"_roots.csv")),row.names=FALSE)
  valid <- is.finite(roots$modulus)
  if(any(valid)) {
    lim <- max(1.2,abs(roots$real[valid]),abs(roots$imag[valid]))*1.1
    png(file.path("figures/eda",paste0(symbol,"_roots.png")),width=800,height=800,res=120)
    plot(roots$real[valid],roots$imag[valid],xlim=c(-lim,lim),ylim=c(-lim,lim),asp=1,
      pch=19,xlab="Real",ylab="Imaginary",main="AR/MA roots")
    theta <- seq(0,2*pi,length.out=300); lines(cos(theta),sin(theta))
    dev.off()
  }
  ac <- acf(r,plot=FALSE,lag.max=20)
  gamma <- acf(r,type="covariance",plot=FALSE,lag.max=20)
  write.csv(data.frame(lag=as.numeric(ac$lag),rho=as.numeric(ac$acf),gamma=as.numeric(gamma$acf)),
    file.path("results",paste0(symbol,"_acf.csv")),row.names=FALSE)
  all_stats[[symbol]] <- data.frame(symbol=symbol,n=length(r),mean=mean(r),variance=var(r),
    ADF_logprice=safe(tseries::adf.test(p)$p.value),KPSS_logprice=safe(tseries::kpss.test(p)$p.value),
    ADF_returns=safe(tseries::adf.test(r)$p.value),KPSS_returns=safe(tseries::kpss.test(r)$p.value),
    return_LB_p=safe(Box.test(r,lag=10,type="Ljung-Box")$p.value),
    squared_return_LB_p=safe(Box.test(r^2,lag=10,type="Ljung-Box")$p.value))
}
write.csv(do.call(rbind,all_stats),"results/training_characteristics.csv",row.names=FALSE)
