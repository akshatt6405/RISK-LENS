# RiskLens — VaR & Interest Rate Risk Analyzer

A Python-based tool that estimates portfolio risk using **Value at Risk (VaR)** and simulates **interest rate shock impact** on bond holdings — built to understand core risk metrics used in market and interest rate risk monitoring.

## What This Project Does

1. Pulls historical daily price data for a sample portfolio (AAPL, MSFT, TLT) using `yfinance`
2. Calculates daily returns for each asset
3. Combines them into a single portfolio return series using assigned weights
4. Calculates **1-day Value at Risk (VaR)** at 95% confidence using the Historical Simulation method
5. Simulates the impact of a **+100bps (1%) interest rate shock** on a long-duration bond ETF (TLT) using a duration-based price approximation
6. Visualizes the portfolio's return distribution with the VaR cutoff marked

## Why These Assets

- **AAPL, MSFT** — represent equity market risk
- **TLT** — an ETF holding long-term US Treasury bonds, included specifically to demonstrate **interest rate risk**, since bond prices are highly sensitive to rate changes

## What is VaR?

Value at Risk answers: *"What's the most I could realistically lose over a given time period, at a given confidence level?"*

This project uses the **Historical Simulation method**: sort past daily portfolio returns, find the 5th percentile (the "bad day" cutoff for 95% confidence), and express it as a positive loss figure.

## What is the Interest Rate Shock Simulation?

Bond prices and interest rates move in opposite directions. This project uses the standard approximation:

```
% Price Change ≈ -Duration × Change in Yield
```

For TLT (approximate duration = 17), a simulated +100bps rate increase estimates the resulting drop in bond price — illustrating why long-duration bonds carry high interest rate risk (a key factor behind the 2023 Silicon Valley Bank collapse).

## Results (sample run, Jan 2024 – Jul 2026 data)

| Metric | Value |
|---|---|
| 1-Day VaR (95% confidence) | 1.43% |
| TLT Current Price | $82.85 |
| Simulated +100bps Impact | -17.00% |
| TLT Estimated Price After Shock | $68.77 |

**Interpretation:** On 95% of trading days, this portfolio's daily loss is not expected to exceed 1.43%. Separately, a 1% rise in interest rates could reduce TLT's price by roughly 17%, given its long duration — showing how sensitive long-term bonds are to rate movements. (Note: AAPL, MSFT, and TLT are US-listed assets, priced in USD.)

## Tech Stack

- Python
- pandas, numpy
- yfinance (market data)
- matplotlib (visualization)

## How to Run

```bash
pip install -r requirements.txt
python var_analyzer.py
```

Output includes printed price/return data, the calculated VaR, the interest rate shock result, and a saved chart at `outputs/var_histogram.png`.

## Limitations

- VaR here uses Historical Simulation only (does not account for tail risk beyond the observed data)
- The interest rate shock uses a linear duration approximation and does not include convexity adjustment
- Portfolio weights are illustrative (equal-weighted), not optimized

## Author

Akshat Singh
