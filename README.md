<p align="center">
  <img src="assets/market-header.svg" alt="Sridhana Panneer Selvam — animated market header" width="100%"/>
</p>

<p align="center">
  <a href="https://sridhanap.github.io/"><img src="https://img.shields.io/badge/Website-0A1628?style=flat-square&logo=githubpages&logoColor=FFB000" alt="Website"/></a>
  <a href="https://www.linkedin.com/in/sridhana28/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:sridhanapanneerselvam@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://vol-surface-app-gp6vb8d2ohq9w5dawmddcy.streamlit.app/"><img src="https://img.shields.io/badge/Live%20app-Volatility%20Surface%20Explorer-0A1628?style=flat-square&logo=streamlit&logoColor=FFB000" alt="Volatility Surface Explorer"/></a>
  <a href="https://orderbook-lab-sridhana.streamlit.app"><img src="https://img.shields.io/badge/Live%20app-Order%20Book%20Lab-0A1628?style=flat-square&logo=streamlit&logoColor=FFB000" alt="Order Book Lab"/></a>
</p>

```python
>>> from sridhana import profile
>>> profile.summary()

  name        Sridhana Panneer Selvam
  desk        Boston, MA
  role        M.S. Quantitative Finance @ Northeastern University (exp. Dec 2027)
              CFA Level I candidate (May 2027)

  track       3 yrs Financial Analyst @ Wipro: pricing and margin analysis
              on $18M–$250M global deals, credit risk, CFO-facing reporting

  coverage    derivatives pricing, volatility modeling, Monte Carlo risk,
              market microstructure, optimal execution,
              portfolio optimization, stochastic calculus, econometrics

  status      open to quant research, risk, trading and pricing roles
```

### Positions

| Ticker | Project | What it does |
|---|---|---|
| `LOBX` | [Order Book Dynamics & Optimal Execution](https://github.com/SridhanaP/orderbook-execution) · [live app](https://orderbook-lab-sridhana.streamlit.app) | Checksum-verified live Kraken order book plus Nasdaq LOBSTER replay through a C++17 matching engine (pybind11). Measures OBI/OFI, price impact and adverse selection, and backtests TWAP, VWAP and Almgren-Chriss with OBI timing |
| `VOLS` | [Volatility Surface Explorer](https://github.com/SridhanaP/vol-surface-app) · [live app](https://vol-surface-app-gp6vb8d2ohq9w5dawmddcy.streamlit.app/) | Interactive implied vol surfaces from live option chains (Black-76, Brent root-finding, put-call parity, total-variance interpolation), with a daily GitHub Actions snapshot of a ticker watchlist |
| `GRKS` | ↳ [Pricing engine](https://github.com/SridhanaP/vol-surface-app/blob/main/core/models.py) | Black-Scholes-Merton with five Greeks and a CRR binomial tree for American options, checked for convergence |
| `RISK` | ↳ [Monte Carlo risk](https://github.com/SridhanaP/vol-surface-app/blob/main/pages/1_Models.py) | Correlated 20-asset, 20,000-path simulation computing VaR and expected shortfall under several return distributions |
| `MKWZ` | ↳ [Portfolio optimizer](https://github.com/SridhanaP/vol-surface-app/blob/main/core/optimizer.py) | Markowitz with Ledoit-Wolf shrinkage and CAPM returns, long-only, benchmarked out of sample |
| `IVSF` | [IV Surface Construction & Forecasting](https://github.com/SridhanaP/Implied-Volatility-Surface-Construction-and-Forecasting) | The research side of `VOLS`: SVI fits with arbitrage-free constraints (butterfly and calendar), smile and term-structure analysis, and forecasting how the surface moves |
| `PRCM` | Pricing cost model (Wipro, internal) | Python model for labour, location loadings, bench, overheads and delivery mix; cut pricing time by ~40% |

### Toolkit

<p>
  <img src="https://img.shields.io/badge/Python-0A1628?style=flat-square&logo=python&logoColor=FFB000" alt="Python"/>
  <img src="https://img.shields.io/badge/C++-0A1628?style=flat-square&logo=cplusplus&logoColor=FFB000" alt="C++"/>
  <img src="https://img.shields.io/badge/R-0A1628?style=flat-square&logo=r&logoColor=FFB000" alt="R"/>
  <img src="https://img.shields.io/badge/MATLAB-0A1628?style=flat-square&logo=mathworks&logoColor=FFB000" alt="MATLAB"/>
  <img src="https://img.shields.io/badge/SQL-0A1628?style=flat-square&logo=postgresql&logoColor=FFB000" alt="SQL"/>
  <img src="https://img.shields.io/badge/DuckDB-0A1628?style=flat-square&logo=duckdb&logoColor=FFB000" alt="DuckDB"/>
  <img src="https://img.shields.io/badge/NumPy-0A1628?style=flat-square&logo=numpy&logoColor=FFB000" alt="NumPy"/>
  <img src="https://img.shields.io/badge/pandas-0A1628?style=flat-square&logo=pandas&logoColor=FFB000" alt="pandas"/>
  <img src="https://img.shields.io/badge/SciPy-0A1628?style=flat-square&logo=scipy&logoColor=FFB000" alt="SciPy"/>
  <img src="https://img.shields.io/badge/scikit--learn-0A1628?style=flat-square&logo=scikitlearn&logoColor=FFB000" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Streamlit-0A1628?style=flat-square&logo=streamlit&logoColor=FFB000" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Plotly-0A1628?style=flat-square&logo=plotly&logoColor=FFB000" alt="Plotly"/>
  <img src="https://img.shields.io/badge/Tableau-0A1628?style=flat-square&logo=tableau&logoColor=FFB000" alt="Tableau"/>
  <img src="https://img.shields.io/badge/Power%20BI-0A1628?style=flat-square&logo=powerbi&logoColor=FFB000" alt="Power BI"/>
  <img src="https://img.shields.io/badge/Bloomberg%20Terminal-0A1628?style=flat-square&logoColor=FFB000" alt="Bloomberg Terminal"/>
</p>

### Track record

- Ranked #1 Financial Analyst across all cross-functional teams at Wipro (Q1 2025), with a 5/5 rating and 13 awards
- Regional finalist, IMA India Student Case Competition
- Certifications: Bloomberg Terminal, Pricing Options with Mathematical Models (Caltech), Financial Markets with Honors (Yale)

<sub>Header chart: SPY daily candles with a 20-day moving average, refreshed every weekday after the close by a GitHub Action.</sub>
