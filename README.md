# Beat the Bank · PSU Bank Analytics Dashboard

**NMIMS Bengaluru · Group project**

An interactive dashboard on Indian public-sector bank shares, compared with the **Nifty 50**, the **S&P 500** and a **Gold ETF**. It asks one question: can any common
investment approach do better than simply buying the shares and holding them?

Every number is recalculated live in the browser from daily NSE closing prices
(17 Dec 2021 to 10 Dec 2026) whenever you change a setting.

## Team

| Name | Roll no. |
|---|---|
| Lakshya Grover | 80012500856 |
| Anushka Jain | 80012500163 |
| Arya Jindal | 80012500427 |
| Isha Vij | 80012500324 |
| Mittal Prajapati | 80012500332 |
| Hitarth | 80012500475 |

## What is inside

| Page | What it does |
|---|---|
| **Overview** | About the dashboard, what you can use it for, how to use it, the models at a glance, KPI cards, benchmark scorecard, key findings from every module, market snapshot, latest news, team |
| **Market** | PSU bank basket against the Nifty 50, S&P 500 and Gold ETF (growth, risk, beta, correlations), rebased price chart, price snapshot, return and risk (VaR, CVaR), drawdowns, correlation heatmap, shape of daily returns |
| **Portfolio** | Markowitz efficient frontier, equal / lowest-risk / best-Sharpe portfolios, your own mix, bootstrap weight uncertainty, walk-forward test |
| **ARDL** | ADF and KPSS unit-root tests, ARDL bounds test for a long-run link, same-day and long-run effects, forecasts, health checks |
| **ARCH / GARCH** | ARCH-LM test for volatility clustering; ARCH(1), ARCH(q), GARCH(1,1) and GJR-GARCH(1,1) with normal or Student-t errors; AIC/BIC model choice; parameter estimates with standard errors; leverage effect and news impact curve; conditional volatility; 60-day volatility forecast; residual diagnostics; 95% VaR back-test with Kupiec's test; GARCH across all banks |
| **Trading** | Moving averages, MACD, RSI, Bollinger and ARDL-spread rules against buy and hold, after costs; skill-or-luck intervals; cost scenarios; tuning grid; trade log |
| **News** | Recent policy, regulation and market stories, filterable by topic and bank, each linked to the part of the dashboard it affects |
| **Team & method** | The team, the research question and the methods |

Banks covered: Canara Bank, Indian Bank, PNB, Bank of India, Central Bank of India, Bank of Baroda and SBI.
Benchmarks: Nifty 50 index, S&P 500 index (last US close before each Indian trading day, in dollars) and Nippon India Gold ETF (GOLDBEES).
Choose any 2 to 8 assets to analyse.

## Files

```
index.html        the whole dashboard in one file (design, statistics, prices, news and logo inside)
app.py            Streamlit app that shows index.html
requirements.txt  Python packages for Streamlit
README.md         this page
```

## Run it

**In a browser:** open `index.html`. No installation needed.

**On GitHub Pages:** in the repository go to *Settings → Pages*, choose *Deploy from a branch*,
branch `main`, folder `/ (root)`. The site appears at `https://<your-username>.github.io/<repository-name>/`.

**On Streamlit:**

```
pip install -r requirements.txt
streamlit run app.py
```

For Streamlit Community Cloud, sign in at share.streamlit.io, choose *Create app*, pick this repository,
branch `main`, main file `app.py`, then *Deploy*.

## Disclaimer

A classroom study of past prices. Returns leave out dividends. Nothing here is investment advice.
