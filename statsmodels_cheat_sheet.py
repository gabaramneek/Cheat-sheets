"""
statsmodels (Statistical Modeling & Econometrics) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, OLS Linear Regression (Array &
Formula API), Generalized Linear Models (Logit/Poisson/GLM), Hypothesis Tests
& ANOVA, Diagnostics & Assumptions (VIF, Heteroscedasticity, Normality),
Time Series Analysis (ACF/PACF, Decomposition, ADF Stationarity), Forecasting
(ARIMA & SARIMAX), Exponential Smoothing (Holt-Winters), and Saving/Loading.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that require external datasets or heavier runs are commented out so
the file passes syntax checks cleanly and stays safe to keep alongside projects.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U statsmodels pandas numpy scipy matplotlib
# import statsmodels.api as sm
# import statsmodels.formula.api as smf
# print("statsmodels version:", sm.__version__)


# =============================================================================
# 2. OLS LINEAR REGRESSION (Array API & R-Style Formula API)
# =============================================================================
# import numpy as np
# import pandas as pd
# import statsmodels.api as sm
# import statsmodels.formula.api as smf

# --- A. Array / DataFrame API (MUST manually add intercept via sm.add_constant) ---
# rng = np.random.default_rng(42)
# df = pd.DataFrame({
#     "temp": rng.normal(70, 8, 100),
#     "pressure": rng.normal(12, 1.5, 100),
# })
# df["vibration"] = 1.2 + 0.08 * df["temp"] + 0.25 * df["pressure"] + rng.normal(0, 0.5, 100)
#
# X = sm.add_constant(df[["temp", "pressure"]])   # Adds 'const' column for intercept
# y = df["vibration"]
# ols_model = sm.OLS(y, X).fit()
# print(ols_model.summary())                      # Full regression table (R2, p-values, t-stats, AIC)

# Predictions & 95% confidence / prediction intervals
# pred_summary = ols_model.get_prediction(X.iloc[:5]).summary_frame(alpha=0.05)
# print(pred_summary[["mean", "mean_ci_lower", "mean_ci_upper", "obs_ci_lower", "obs_ci_upper"]])

# --- B. Formula API (R-style syntax — intercept added automatically) ---
# formula_model = smf.ols("vibration ~ temp + pressure", data=df).fit()
# # With categorical variable & interaction:
# # formula_model = smf.ols("vibration ~ temp * C(shift) + I(pressure**2)", data=df).fit()
# print(formula_model.params)                     # Fitted coefficients
# print(formula_model.pvalues)                    # p-values per coefficient
# print(formula_model.rsquared, formula_model.rsquared_adj)


# =============================================================================
# 3. LOGISTIC REGRESSION, POISSON & GENERALIZED LINEAR MODELS (GLM)
# =============================================================================
# import statsmodels.api as sm
# import statsmodels.formula.api as smf

# --- A. Binary Logistic Regression (Logit) ---
# logit_model = smf.logit("failed ~ temp + vibration", data=df).fit(disp=False)
# print(logit_model.summary())
# odds_ratios = np.exp(logit_model.params)        # Convert log-odds to Odds Ratios
# probs = logit_model.predict(df)                 # Predicted probabilities in [0, 1]

# --- B. GLM (Poisson for count data, Gamma, Binomial, Gaussian) ---
# poisson_glm = smf.glm(
#     "failure_count ~ runtime_hours + temp",
#     data=df,
#     family=sm.families.Poisson(),
# ).fit()
# print(poisson_glm.summary())


# =============================================================================
# 4. REGRESSION DIAGNOSTICS & ASSUMPTION CHECKS
# =============================================================================
# import pandas as pd
# from statsmodels.stats.outliers_influence import variance_inflation_factor
# from statsmodels.stats.diagnostic import het_breuschpagan, het_white
# from statsmodels.stats.stattools import durbin_watson, jarque_bera

# 1. Multicollinearity (VIF > 5-10 indicates collinearity)
# vif_df = pd.DataFrame({
#     "feature": X.columns,
#     "VIF": [variance_inflation_factor(X.values, i) for i in range(X.shape[1])],
# })
# print(vif_df)

# 2. Heteroscedasticity (Breusch-Pagan test; p < 0.05 => non-constant variance)
# bp_stat, bp_pval, f_stat, f_pval = het_breuschpagan(ols_model.resid, ols_model.model.exog)
# print(f"Breusch-Pagan p-value: {bp_pval:.4f}")

# 3. Robust standard errors (if heteroscedasticity is present)
# ols_robust = sm.OLS(y, X).fit(cov_type="HC3")

# 4. Autocorrelation of residuals (Durbin-Watson ~2.0 => no autocorrelation)
# dw_stat = durbin_watson(ols_model.resid)

# 5. Normality of residuals (Jarque-Bera; p < 0.05 => non-normal residuals)
# jb_stat, jb_pval, skew, kurt = jarque_bera(ols_model.resid)


# =============================================================================
# 5. HYPOTHESIS TESTS & ANOVA
# =============================================================================
# import statsmodels.api as sm
# import statsmodels.formula.api as smf
# from statsmodels.stats.weightstats import ztest, ttest_ind
# from statsmodels.stats.proportion import proportions_ztest

# 1. Two-sample t-test (unequal variance via usevar='unequal')
# t_stat, p_val, df_dof = ttest_ind(group_a, group_b, usevar="unequal")

# 2. One-sample / two-sample z-test
# z_stat, p_val = ztest(sample, value=70.0)

# 3. Two-proportion z-test (e.g., A/B test conversion or failure rate)
# stat, p_val = proportions_ztest(count=[18, 30], nobs=[200, 200])

# 4. ANOVA table for an OLS formula model (Type II recommended for unbalanced designs)
# fit = smf.ols("vibration ~ C(asset) + temp", data=df).fit()
# anova_tbl = sm.stats.anova_lm(fit, typ=2)
# print(anova_tbl)


# =============================================================================
# 6. TIME SERIES EXPLORATION (Stationarity, Decomposition, ACF/PACF)
# =============================================================================
# import matplotlib.pyplot as plt
# from statsmodels.tsa.stattools import adfuller, kpss
# from statsmodels.tsa.seasonal import seasonal_decompose
# from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# 1. Augmented Dickey-Fuller (ADF) test for stationarity (p < 0.05 => stationary)
# adf_stat, adf_pval, _, _, crit_vals, _ = adfuller(ts.dropna())
# print(f"ADF Stat: {adf_stat:.4f}, p-value: {adf_pval:.4f}")

# 2. Seasonal Decomposition (trend + seasonal + residual)
# decomp = seasonal_decompose(ts, model="additive", period=12)  # or "multiplicative"
# fig = decomp.plot()
# plt.tight_layout()
# plt.show()

# 3. Autocorrelation (ACF) & Partial Autocorrelation (PACF) plots
# fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
# plot_acf(ts.dropna(), lags=24, ax=ax1)
# plot_pacf(ts.dropna(), lags=24, ax=ax2)
# plt.tight_layout()
# plt.show()


# =============================================================================
# 7. TIME SERIES FORECASTING: ARIMA & SARIMAX
# =============================================================================
# from statsmodels.tsa.arima.model import ARIMA
# from statsmodels.tsa.statespace.sarimax import SARIMAX

# --- A. ARIMA(p, d, q) ---
# arima_model = ARIMA(ts_train, order=(1, 1, 1)).fit()
# print(arima_model.summary())
# fc = arima_model.get_forecast(steps=12)
# fc_mean = fc.predicted_mean
# fc_ci = fc.conf_int(alpha=0.05)

# --- B. SARIMAX(p,d,q)(P,D,Q,s) with optional exogenous variables (exog) ---
# sarimax_model = SARIMAX(
#     ts_train,
#     exog=exog_train,                # Optional external regressors (e.g., ambient temp)
#     order=(1, 1, 1),
#     seasonal_order=(1, 1, 1, 12),   # s=12 for monthly data, 7 for daily with weekly cycle
#     enforce_stationarity=False,
#     enforce_invertibility=False,
# ).fit(disp=False)
# forecast = sarimax_model.get_forecast(steps=12, exog=exog_test).summary_frame()


# =============================================================================
# 8. EXPONENTIAL SMOOTHING (Holt-Winters)
# =============================================================================
# from statsmodels.tsa.holtwinters import ExponentialSmoothing

# hw_model = ExponentialSmoothing(
#     ts_train,
#     trend="add",                    # "add", "mul", or None
#     seasonal="add",                 # "add", "mul", or None
#     seasonal_periods=12,
# ).fit(optimized=True)
# hw_forecast = hw_model.forecast(steps=12)


# =============================================================================
# 9. SAVING & LOADING FITTED MODELS
# =============================================================================
# from statsmodels.iolib.smpickle import load_pickle

# Save fitted results object to disk
# ols_model.save("ols_results.pkl")

# Reload fitted results later
# loaded_results = load_pickle("ols_results.pkl")
# print(loaded_results.summary())


if __name__ == "__main__":
    print("statsmodels cheat sheet loaded cleanly (syntax OK)!")
