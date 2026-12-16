# Chapter 6 | Run from the project root: Rscript src/R/box_jenkins.R
# Retrospective training diagnostics. No validation, holdout, or lock files are read or written.
# Dependencies: install.packages(c("TSA","tseries"))
options(stringsAsFactors=FALSE, digits=7)
for (pkg in c("TSA","tseries")) if (!requireNamespace(pkg,quietly=TRUE))
  stop("Install the R package ", pkg, " first.")
out <- "results/box_jenkins"
fig <- "figures/box_jenkins"
for (x in c(out,fig)) dir.create(x, recursive=TRUE, showWarnings=FALSE)
write_table <- function(x,name) write.csv(x,file.path(out,paste0(name,".csv")),row.names=FALSE)
chart <- function(name,w,h) {
  png(file.path(fig,paste0(name,".png")),width=w,height=h,res=150,
      type=if(capabilities("cairo")) "cairo" else getOption("bitmapType"))
  par(mar=c(3.3,3.6,2.4,1.2),mgp=c(1.9,.6,0),las=1,fg="#435364",col.axis="#30475d",
      col.main="#173653",family="sans",cex.main=1)
}
# Joint Wald test of equal day means with a Bartlett HAC covariance (7 observed lags).
# Calendar categories come from the UTC close date, even across holidays.
day_test <- function(y,day,L=7L) {
  X <- model.matrix(~day)
  m <- lm.fit(X,y)
  Z <- X*as.numeric(m$residuals)
  S <- crossprod(Z)
  for(k in seq_len(L)) {
    pair <- crossprod(Z[(k+1):nrow(Z),,drop=FALSE],Z[seq_len(nrow(Z)-k),,drop=FALSE])
    S <- S + (1-k/(L+1))*(pair+t(pair))
  }
  B <- solve(crossprod(X))
  V <- (B %*% S %*% B)[-1,-1,drop=FALSE]
  b <- m$coefficients[-1]
  pchisq(drop(crossprod(b,solve(V,b))),length(b),lower.tail=FALSE)
}
# The first six specifications reproduce the original mean and five classical candidates.
# AR(4) is an exploratory follow-up only, motivated by the Bitcoin lag-four spike.
orders <- list(mean=c(0,0,0),ar1=c(1,0,0),ar2=c(2,0,0),ma1=c(0,0,1),
               arma11=c(1,0,1),arima111=c(1,1,1),ar4_check=c(4,0,0))
num_acf <- function(x) as.numeric(acf(x,lag.max=20,plot=FALSE)$acf)[-1]
corr_plot <- function(y,title,limit) {
  a <- max(.10,abs(y)*1.12,limit*1.5)
  plot(seq_along(y),y,type="h",lwd=3,col=ifelse(abs(y)>limit,"#a54124","#186a73"),
       xlab="Lag in observed sessions",ylab="",main=title,ylim=c(-a,a))
  abline(h=0,col="#536575");abline(h=c(-1,1)*limit,col="#a54124",lty=2)
}
results <- weekdays_summary <- check <- coefficients <- correlations <- series <- list()
for (symbol in c("btcusd","xauusd")) {
  d <- read.csv(file.path("data/processed",paste0(symbol,"_train.csv")))
  dates <- as.Date(d$date)
  stopifnot(all(d$split=="train"),!anyNA(dates), !is.unsorted(dates,strictly=TRUE),
            min(dates)==as.Date("2020-01-01"),max(dates)==as.Date("2024-12-31"),
            all(is.finite(d$close)),all(d$close>0),is.na(d$log_return[1]))
  y <- d$log_close
  r <- d$log_return[-1]
  stopifnot(all(is.finite(r)),max(abs(diff(y)-r))<1e-10,max(abs(log(d$close)-y))<1e-10)
  n <- length(r)
  dow <- factor(as.POSIXlt(dates[-1],tz="UTC")$wday,levels=c(1:6,0),
                labels=c("Mon","Tue","Wed","Thu","Fri","Sat","Sun"))
  day <- droplevels(dow)
  wk <- do.call(rbind,lapply(levels(day),function(g) {
    z <- r[day==g]
    data.frame(symbol,day=g,n=length(z),mean_bp=mean(z)*10000,mean_abs_bp=mean(abs(z))*10000)
  }))
  weekdays_summary[[symbol]] <- wk
  check[[symbol]] <- data.frame(symbol,n,
    adf_log=suppressWarnings(tseries::adf.test(y)$p.value),
    kpss_log=suppressWarnings(tseries::kpss.test(y)$p.value),
    adf_return=suppressWarnings(tseries::adf.test(r)$p.value),
    kpss_return=suppressWarnings(tseries::kpss.test(r)$p.value),
    weekday_return_p=day_test(r,day),weekday_magnitude_p=day_test(abs(r),day),
    weekday_df=nlevels(day)-1,day_hac_lags=7)
  band <- qnorm(.975)/sqrt(n)
  ac <- num_acf(r); pc <- as.numeric(pacf(r,lag.max=20,plot=FALSE)$acf)
  series[[symbol]] <- list(dates=dates,usd=d$close,r=r)
  correlations[[symbol]] <- list(ac=ac,pc=pc,band=band)
  write_table(data.frame(lag=1:20,acf=ac,pacf=pc,band=band,acf_flag=abs(ac)>band,
                         pacf_flag=abs(pc)>band),paste0(symbol,"_correlations"))
  cat("\n",symbol," | EACF of log returns, p in rows and q in columns\n",sep="")
  ea <- TSA::eacf(r,ar.max=4,ma.max=5)
  grid <- expand.grid(p=0:4,q=0:5)
  grid$value <- as.vector(ea$eacf); grid$mark <- as.vector(ea$symbol)
  write_table(grid,paste0(symbol,"_eacf"))
  chart(paste0(symbol,"_identification"),1650,1370)
  par(mfrow=c(3,2),mar=c(3.3,5.3,2.4,1.2))
  plot(dates,d$close,type="l",main=paste(toupper(symbol),"| closing bid (USD)"),ylab="",xlab="UTC date",col="#186a73")
  plot(head(r,-1),tail(r,-1),pch=16,col="#186a7350",cex=.6,main="Lag plot",xlab="Previous log return",ylab="Log return")
  plot(dates,y,type="l",main="Log closing bid",xlab="UTC date",ylab="Log price",col="#186a73")
  plot(dates[-1],r,type="l",main="First difference of log price",xlab="UTC date",ylab="Log return",col="#186a73")
  corr_plot(ac,"ACF of returns",band); corr_plot(pc,"PACF of returns",band)
  dev.off()
  chart(paste0(symbol,"_calendar"),1680,630)
  par(mfrow=c(1,2))
  barplot(wk$mean_bp,names.arg=wk$day,col="#186a73",border=NA,main="Mean log return by UTC weekday",ylab="Basis points")
  abline(h=0)
  barplot(wk$mean_abs_bp,names.arg=wk$day,col="#365873",border=NA,main="Mean absolute return by UTC weekday",ylab="Basis points")
  dev.off()
  chart(paste0(symbol,"_residuals"),1700,2200)
  par(mfrow=c(length(orders),2),mar=c(2.8,3,2,1),cex=.88)
  for (name in names(orders)) {
    ord <- orders[[name]]
    level <- ord[2]==1
    pq <- sum(ord[c(1,3)])
    fit <- stats::arima(if(level)y else r,order=ord,include.mean=!level,method="ML")
    stopifnot(fit$code==0)
    e <- tail(as.numeric(residuals(fit)),n)
    stopifnot(length(e)==n,all(is.finite(e)))
    # Remove differencing initialization. Only compare BIC for the same response.
    lb <- function(z,df) {
      q <- Box.test(z,lag=10,type="Ljung-Box",fitdf=df)$statistic
      pchisq(unname(q),10-df,lower.tail=FALSE)
    }
    results[[paste(symbol,name)]] <- data.frame(symbol,model=name,series=if(level)"log_price" else "return",
       p=ord[1],d=ord[2],q=ord[3],n=n,bic=BIC(fit),lb_df=10-pq,
       lb_p=lb(e,pq),squared_lb_p=lb(e^2,0),residual_acf1=num_acf(e)[1],
       exploratory=name=="ar4_check")
    coefficients[[paste(symbol,name)]] <- data.frame(symbol,model=name,term=names(coef(fit)),
        estimate=as.numeric(coef(fit)),se=sqrt(diag(fit$var.coef)))
    corr_plot(num_acf(e),paste(name,"| residual ACF"),band)
    corr_plot(num_acf(e^2),paste(name,"| squared residual ACF"),band)
  }
  dev.off()
}
chart("prices_and_lags",2100,540)
par(mfrow=c(1,4),mar=c(3.2,3.6,2.6,.7),mgp=c(2,.6,0),cex=1.35,cex.main=1)
for (symbol in names(series)) {
  v <- series[[symbol]]
  title <- if(symbol=="btcusd") "Bitcoin" else "Gold"
  plot(v$dates,v$usd/1000,type="l",main=paste(title,"price"),ylab="",xlab="USD thousands",
       col="#186a73",lwd=1.6,xaxt="n")
  ticks <- as.Date(c("2020-01-01","2022-01-01","2024-01-01"))
  axis(1,at=ticks,labels=format(ticks,"%Y"))
  plot(head(v$r,-1)*100,tail(v$r,-1)*100,pch=16,col="#186a7340",cex=.53,
       main=paste(title,"lag 1"),xlab="Prior return (%)",ylab="")
}
invisible(dev.off())
chart("order_identification",1830,860)
par(mfrow=c(2,2),mar=c(2.8,3.5,2,1),cex=1.12)
for (symbol in names(correlations)) {
  x <- correlations[[symbol]]
  label <- if(symbol=="btcusd") "Bitcoin" else "Gold"
  corr_plot(x$ac,paste(label,"| ACF"),x$band)
  corr_plot(x$pc,paste(label,"| PACF"),x$band)
}
invisible(dev.off())
for (key in c("results","weekdays_summary","check","coefficients")) {
  tab <- do.call(rbind,get(key));rownames(tab)<-NULL
  write_table(tab,switch(key,results="model_checks",weekdays_summary="weekday_means",check="series_checks",coefficients="coefficients"))
  if (key!="coefficients") print(tab,row.names=FALSE)
}
writeLines(c(R.version.string,paste("TSA",packageVersion("TSA")),paste("tseries",packageVersion("tseries"))),
           file.path(out,"versions.txt"))
