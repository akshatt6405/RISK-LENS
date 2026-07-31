import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def fetch_data(tickers, start, end):
    data = yf.download(tickers, start=start, end=end)['Close']
    return data


def calculate_returns(data):
    returns = data.pct_change().dropna()
    return returns

def portfolio_returns(returns, weights):
    portfolio_return = (returns * weights).sum(axis=1)
    return portfolio_return

def calculate_var(portfolio_returns, confidence_level=0.95):
    var = -portfolio_returns.quantile(1-confidence_level)
    return var

def interest_rate_shock(bond_price,duration,rate_change):
    price_change_pct = -duration * rate_change
    new_price = bond_price * (1 + price_change_pct)
    return price_change_pct, new_price

def plot_var(portfolio_returns, var_value):
    plt.figure(figsize=(10, 6))
    plt.hist(portfolio_returns, bins=50, color='steelblue', edgecolor='black')
    plt.axvline(-var_value, color='red', linestyle='--', linewidth=2, label=f'95% VaR: {var_value*100:.2f}%')
    plt.title('Portfolio Daily Returns Distribution with VaR')
    plt.xlabel('Daily Return')
    plt.ylabel('Frequency')
    plt.legend()
    plt.savefig('outputs/var_histogram.png')
    plt.show()

if __name__ == "__main__":
    tickers = ['AAPL', 'MSFT', 'TLT']
    data = fetch_data(tickers, '2024-01-01', '2026-07-30')
    print(data.head())
    print(data.shape)

    returns = calculate_returns(data)
    print(returns.head())
    print(returns.shape)

    weights = [0.33, 0.33, 0.34]
    port_returns = portfolio_returns(returns, weights)
    print(port_returns.head())

    var_95 = calculate_var(port_returns, 0.95)
    print(f"1-Day VaR at 95% confidence: {var_95:.4f} ({var_95*100:.2f}%)")


    
    current_tlt_price = data['TLT'].iloc[-1]  # latest TLT price
    duration = 17  # approximate duration for long-term treasury bonds (TLT)
    rate_change = 0.01  # simulate +100bps (1%) rate increase

    pct_change, new_price = interest_rate_shock(current_tlt_price, duration, rate_change)
    print(f"\nInterest Rate Shock Simulation (TLT):")
    print(f"Current Price: {current_tlt_price:.2f}")
    print(f"Simulated +100bps rate increase impact: {pct_change*100:.2f}%")
    print(f"New Estimated Price: {new_price:.2f}")
    plot_var(port_returns, var_95)
    