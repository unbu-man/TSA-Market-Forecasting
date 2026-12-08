# Mathematical foundations — TSA Chapters 1–5

Let P_t > 0 be the closing bid quote of a completed trading session, Y_t = ln(P_t), and r_t = Y_t - Y_(t-1). Index by observed sessions; calendar gaps are not filled.

## Chapter 1: time plots and benchmarks
Naïve price forecast: P_hat(t+1)=P_t, so predicted log return is zero. Historical mean return is sum(r_i)/n. Momentum benchmark predicts r_t. A curve fitting past observations does not establish future predictability.

## Chapter 2: stationarity
Weak stationarity: E[X_t]=mu, Var(X_t)=gamma(0), Cov(X_t,X_(t-k))=gamma(k), independent of t. rho(k)=gamma(k)/gamma(0). White noise has zero mean, constant variance and zero covariance at nonzero lags; uncorrelatedness need not imply independence.
Random walk Y_t=Y_(t-1)+e_t with Y_0=0 and white noise innovations of variance sigma²: Y_t=sum(e_i), Var(Y_t)=t sigma², Cov(Y_t,Y_s)=min(t,s)sigma². Differencing yields e_t. ADF null is a unit root; KPSS null is stationarity under the specified deterministic component. Neither test proves stationarity.

## Chapter 3: trends
Y_t=beta0+beta1*t+e_t or beta0+beta1*t+beta2*t²+e_t. Estimate beta by OLS (X'X)^(-1)X'Y when full rank; a stable QR solver is preferred numerically. Forecast log return as predicted next log price minus last observed log price. Examine residual ACF, not just R². Compare AIC/BIC only with compatible response and likelihood.

## Chapter 4: AR, MA, ARMA
Centered AR(1): X_t=phi X_(t-1)+e_t. If |phi|<1, X_t=sum_{j>=0} phi^j e_(t-j), gamma(0)=sigma²/(1-phi²), gamma(k)=phi^k gamma(0), rho(k)=phi^k for k>=0. AR roots of 1-phi1*z-...-phip*z^p must be outside the unit circle for causality.
Chapter 4 MA(1) convention: X_t=e_t-theta e_(t-1). gamma(0)=(1+theta²)sigma²; gamma(1)=-theta sigma²; gamma(k)=0 for |k|>1. rho(1)=-theta/(1+theta²). MA invertibility requires |theta|<1. R uses plus-sign coefficients, hence ma1=-theta. ARMA combines AR dependence and MA shocks. The population ACF tails for causal AR, cuts off for MA; PACF cuts off for AR and tails for MA; both generally tail for ARMA. Sample plots are noisy.

## Chapter 5: ARIMA
B Y_t=Y_(t-1); (1-B)Y_t=r_t. ARIMA(p,d,q): Phi(B)(1-B)^d Y_t=Theta(B)e_t. In the course sign convention Theta(B)=1-theta1*B-...-thetaq*B^q. ARIMA(0,1,0) without drift is a random walk. ARIMA(1,1,1) in log levels forecasts the next log close, then subtracts Y_t for a return forecast. Do not difference already stationary data merely because it is a price series.

## Research extensions
Random forest aggregates predictions from trees trained on historical examples; past-only lagged features avoid leakage. Mutual information I(X;Y) measures statistical dependence, not causality or guaranteed forecast accuracy. Compare augmented OHLC features to lag-only RF with identical settings. External predictors are optional and require point-in-time release/availability records.

MAE=mean(|r-r_hat|), RMSE=sqrt(mean((r-r_hat)^2)), MASE=MAE/mean_training(|r_t-r_(t-1)|). Zero-return benchmark is separately scored. Directional accuracy compares signs including zero. Select common family by average validation MASE and local family by individual validation MASE; freeze before test. Circular moving-block bootstrap of paired absolute error differences gives exploratory intervals, not multiple-testing-adjusted proof.

Paper trading: enter at next session open and exit at close if predicted return >0, otherwise cash. Per-side cost c: V_t=V_(t-1)*(C_t/O_t)*(1-c)^2 when long, else V_(t-1). Compare buy-and-hold and cash, include terminal liquidation. This is a deliberately simplified non-leveraged simulation.
