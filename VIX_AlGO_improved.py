import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import mplfinance as mpf

# Fetch VIX and SPY data from Yahoo Finance
end_date = pd.Timestamp.now().normalize()
vix_data = yf.download("^VIX", start="2024-10-01", end="2025-02-20")
spy_data = yf.download("SPY", start="2024-10-01", end="2025-02-20")

# Calculate the 30-period EMA of the high prices for VIX
vix_data['EMA_30'] = vix_data['High'].ewm(span=30, adjust=False).mean()

# Create a separate table for VIX signals
signals = pd.DataFrame(index=vix_data.index)
signals['Signal'] = np.where(vix_data['High'] > vix_data['EMA_30'], 1, 0)


# Create a column to mark buy/sell signal points for plotting
vix_data['Buy_Signal'] = np.where(signals['Signal'] == 0, vix_data['Close'], np.nan)
vix_data['Sell_Signal'] = np.where(signals['Signal'] == 1, vix_data['Close'], np.nan)

vix_data['Buy_Signal2'] = np.where(signals['Signal'] == 0, spy_data['Close'], np.nan)
vix_data['Sell_Signal2'] = np.where(signals['Signal'] == 1, spy_data['Close'], np.nan)


# Create plots for VIX
vix_apds = [
    mpf.make_addplot(vix_data['EMA_30'], color='blue'),
    mpf.make_addplot(vix_data['Buy_Signal'], type='scatter', markersize=100, marker='^', color='green'),
    mpf.make_addplot(vix_data['Sell_Signal'], type='scatter', markersize=100, marker='v', color='red')
]

mpf.plot(vix_data, type='candle', addplot=vix_apds, title='VIX with 30-day EMA and Signals', style='yahoo', ylabel='VIX Price')
plt.show()

# Display the signals DataFrame
print(signals)

# Plotting the VIX data

spy_apds = [
    mpf.make_addplot(vix_data['Buy_Signal2'], type='scatter', markersize=100, marker='^', color='green'),
    mpf.make_addplot(vix_data['Sell_Signal2'], type='scatter', markersize=100, marker='v', color='red')
]

# Plot SPY data
mpf.plot(spy_data, type='line',addplot=spy_apds, title='SPY Price', style='yahoo', ylabel='SPY Price')

plt.tight_layout()
plt.show()

# Display the signals DataFrame
print(signals)
