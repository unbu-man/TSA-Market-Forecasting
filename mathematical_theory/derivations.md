# Mathematical foundations — TSA Chapters 1–5

Let $P_t>0$ be the closing bid quote of a completed trading session. Define the logarithmic price and log return:

$$
Y_t=\ln(P_t)
$$

$$
r_t=Y_t-Y_{t-1}=\ln\left(\frac{P_t}{P_{t-1}}\right)
$$

Index by observed sessions; calendar gaps are not filled.

## Chapter 1: Time plots and benchmarks

**Naïve price forecast (random-walk benchmark):**

$$
\widehat{P}_{t+1}=P_t,\qquad \widehat{r}_{t+1}=0
$$

**Historical mean return:**

$$
\widehat{r}_{t+1}=\overline{r}_t=\frac{1}{n}\sum_{i=1}^{n}r_i
$$

Here $n$ is the number of historical returns available at the forecast origin.

**Momentum benchmark:**

$$
\widehat{r}_{t+1}=r_t
$$

A curve fitting past observations does not establish future predictability.

## Chapter 2: Stationarity

### Weak stationarity

$$
\begin{aligned}
\mathbb{E}[X_t]&=\mu,\\
\operatorname{Var}(X_t)&=\gamma(0),\\
\operatorname{Cov}(X_t,X_{t-k})&=\gamma(k).
\end{aligned}
$$

These quantities are independent of $t$. The autocorrelation function is

$$
\rho(k)=\frac{\gamma(k)}{\gamma(0)}.
$$

### White noise and random walk

White noise has zero mean, constant variance and zero covariance at nonzero lags:

$$
\mathbb{E}[e_t]=0,\qquad
\operatorname{Var}(e_t)=\sigma^2
$$

$$
\operatorname{Cov}(e_t,e_{t-k})=0,\qquad k\ne 0.
$$

Uncorrelatedness need not imply independence.

For a random walk with $Y_0=0$,

$$
Y_t=Y_{t-1}+e_t=\sum_{i=1}^{t}e_i.
$$

Its variance and autocovariance are

$$
\operatorname{Var}(Y_t)=t\sigma^2,
$$

$$
\operatorname{Cov}(Y_t,Y_s)=\min(t,s)\sigma^2.
$$

First differencing yields

$$
\Delta Y_t=Y_t-Y_{t-1}=e_t.
$$

The ADF null hypothesis is a unit root; the KPSS null hypothesis is stationarity under the specified deterministic component. Neither test proves stationarity.

## Chapter 3: Trends

### Linear and quadratic trend

$$
Y_t=\beta_0+\beta_1t+e_t
$$

$$
Y_t=\beta_0+\beta_1t+\beta_2t^2+e_t
$$

Estimate the coefficients by ordinary least squares (OLS) when the design matrix has full column rank:

$$
\widehat{\boldsymbol{\beta}}=(X^\top X)^{-1}X^\top\mathbf{Y}.
$$

A stable QR solver is preferred numerically. Forecast the next log return as

$$
\widehat{r}_{t+1}=\widehat{Y}_{t+1}-Y_t.
$$

Examine residual ACF, not just $R^2$. Compare AIC/BIC only with compatible response and likelihood.

## Chapter 4: AR, MA, ARMA

### Centered AR(1)

$$
X_t=\phi X_{t-1}+e_t.
$$

If $|\phi|<1$, the causal representation is

$$
X_t=\sum_{j=0}^{\infty}\phi^j e_{t-j}.
$$

The variance, autocovariance and autocorrelation are

$$
\gamma(0)=\frac{\sigma^2}{1-\phi^2},
$$

$$
\gamma(k)=\phi^k\gamma(0),\qquad k\geq 0,
$$

$$
\rho(k)=\phi^k,\qquad k\geq 0.
$$

For an AR($p$) model, the roots of the polynomial

$$
1-\phi_1z-\cdots-\phi_pz^p=0
$$

must lie outside the unit circle for causality.

### MA(1) — Chapter 4 sign convention

$$
X_t=e_t-\theta e_{t-1}.
$$

The autocovariances are

$$
\begin{aligned}
\gamma(0)&=(1+\theta^2)\sigma^2,\\
\gamma(1)&=-\theta\sigma^2,\\
\gamma(k)&=0,\qquad |k|>1.
\end{aligned}
$$

The lag-one autocorrelation is

$$
\rho(1)=-\frac{\theta}{1+\theta^2}.
$$

Invertibility requires $|\theta|<1$. R uses plus-sign coefficients; its MA(1) coefficient equals $-\theta$.

### ARMA

ARMA combines AR dependence and MA shocks. The population ACF tails for causal AR and cuts off for MA; PACF cuts off for AR and tails for MA. Both generally tail for ARMA. Sample plots are noisy.

## Chapter 5: ARIMA

The backshift operator $B$ is defined by

$$
BY_t=Y_{t-1},\qquad (1-B)Y_t=r_t.
$$

The ARIMA($p,d,q$) model is

$$
\Phi(B)(1-B)^dY_t=\Theta(B)e_t,
$$

with the course minus-sign convention

$$
\begin{aligned}
\Phi(B)&=1-\phi_1B-\cdots-\phi_pB^p,\\
\Theta(B)&=1-\theta_1B-\cdots-\theta_qB^q.
\end{aligned}
$$

ARIMA(0,1,0) without drift is a random walk. ARIMA(1,1,1) in log levels forecasts the next log close, then subtracts $Y_t$ for a return forecast. Do not difference already stationary data merely because it is a price series.

## Research extensions

Random forest aggregates predictions from trees trained on historical examples; past-only lagged features avoid leakage. Mutual information $I(X;Y)$ measures statistical dependence, not causality or guaranteed forecast accuracy. Compare augmented OHLC features to lag-only RF with identical settings. External predictors are optional and require point-in-time release/availability records.

### Forecast evaluation

Let $n$ denote the number of evaluation targets and $m$ the number of training returns. Let $r_i$ and $\widehat{r}_i$ be actual and predicted returns, respectively.

**Mean absolute error (MAE):**

$$
\operatorname{MAE}=\frac{1}{n}\sum_{i=1}^{n}|r_i-\widehat{r}_i|.
$$

**Root mean squared error (RMSE):**

$$
\operatorname{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(r_i-\widehat{r}_i)^2}.
$$

**Mean absolute scaled error (MASE):**

$$
\operatorname{MASE}=
\frac{\operatorname{MAE}}
{\frac{1}{m-1}\sum_{j=2}^{m}|r_j^{(\mathrm{train})}-r_{j-1}^{(\mathrm{train})}|}.
$$

Zero-return benchmark is separately scored. Directional accuracy compares signs including zero. Select common family by average validation MASE and local family by individual validation MASE; freeze before test. Circular moving-block bootstrap of paired absolute error differences gives exploratory intervals, not multiple-testing-adjusted proof.

### Paper trading

Enter at the next session open and exit at close if predicted return is positive; otherwise remain in cash. With cost $c$ per side, opening price $O_t$, closing price $C_t$ and portfolio value $V_t$,

$$
V_t=
\begin{cases}
V_{t-1}\dfrac{C_t}{O_t}(1-c)^2,
& \widehat{r}_t>0,\\
V_{t-1},& \widehat{r}_t\leq 0.
\end{cases}
$$

Compare buy-and-hold and cash, including terminal liquidation. This is a deliberately simplified non-leveraged simulation.
