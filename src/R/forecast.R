# Task 6: fixed candidate models, strictly rolling one-session-ahead.
# Rscript src/R/forecast.R validation|test
args <- commandArgs(trailingOnly=TRUE)
stopifnot(length(args)==1,args[1] %in% c("validation","test"))
phase <- args[1]; options(stringsAsFactors=FALSE)
dir.create("results",showWarnings=FALSE)
output <- list()
for(symbol in c("btcusd","xauusd")){
  readsplit <- function(s) read.csv(file.path("data/processed",paste0(symbol,"_",s,".csv")))
  train <- readsplit("train"); val <- readsplit("validation")
  d <- if(phase=="validation") rbind(train,val) else rbind(train,val,readsplit("test"))
  stopifnot(!is.unsorted(d$date),!anyDuplicated(d$date))
  targets <- which(d$split==phase)
  candidates <- c("zero","mean","momentum","trend_linear","trend_quadratic","ar1","ar2","ma1","arma11","arima111")
  rows <- list()
  forecast_arima <- function(x,order,level=FALSE){
    m <- arima(x,order=order,include.mean=order[2]==0,method="ML")
    if(!is.null(m$code) && m$code!=0) stop("ARIMA convergence failure")
    f <- as.numeric(predict(m,n.ahead=1)$pred[1])
    if(level) f-tail(x,1) else f
  }
  for(i in targets){
    h <- d[seq_len(i-1),]; r <- na.omit(h$log_return); p <- h$log_close
    t <- seq_along(p)
    f <- function(model){
      switch(model,
        zero=0,mean=mean(r),momentum=tail(r,1),
        trend_linear=as.numeric(predict(lm(p~t),newdata=data.frame(t=length(t)+1)))-tail(p,1),
        trend_quadratic=as.numeric(predict(lm(p~t+I(t^2)),newdata=data.frame(t=length(t)+1)))-tail(p,1),
        ar1=forecast_arima(r,c(1,0,0)),ar2=forecast_arima(r,c(2,0,0)),
        ma1=forecast_arima(r,c(0,0,1)),arma11=forecast_arima(r,c(1,0,1)),
        arima111=forecast_arima(p,c(1,1,1),TRUE))
    }
    for(model in candidates){
      err <- ""; pred <- tryCatch(f(model),error=function(e){err <<- conditionMessage(e); NA_real_})
      rows[[length(rows)+1]] <- data.frame(symbol=symbol,date=d$date[i],origin=d$date[i-1],
        model=model,actual=d$log_return[i],forecast=pred,previous_close=d$close[i-1],
        open=d$open[i],close=d$close[i],error_message=err)
    }
  }
  output[[symbol]] <- do.call(rbind,rows)
}
write.csv(do.call(rbind,output),file.path("results",paste0("r_",phase,"_forecasts.csv")),row.names=FALSE)
