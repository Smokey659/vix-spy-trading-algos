#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 26 16:44:12 2023

@author: xandernostrand
"""
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def calculate_ema(data, ema_period=20):
    return data.ewm(span=ema_period, adjust=False).mean()

def generate_signals(data, ema_period=20):
    signals = []

    for i in range(len(data)):
        if i >= ema_period:
            ema_low = calculate_ema(data['Low'].iloc[i - ema_period:i], ema_period).iloc[-1]
            ema_high = calculate_ema(data['High'].iloc[i - ema_period:i], ema_period).iloc[-1]
            ema_close = calculate_ema(data['Close'].iloc[i - ema_period:i], ema_period).iloc[-1]

            current_low = data['Low'].iloc[i]
            current_high = data['High'].iloc[i]
            current_close = data['Close'].iloc[i]

            # Buy signal when Low, High, and Close touch or cross below their respective EMAs
            if current_low < ema_low and current_high < ema_high and current_close < ema_close:
                signals.append(1)  # 1 represents a buy signal

            # Sell signal when any of Low, High, or Close is above its EMA (bearish)
            else:
                signals.append(-1)  # -1 represents a sell signal

        else:
            signals.append(0)  # 0 represents no signal for the initial days

    return signals

ticker = 'SPY'
start_date = '2023-01-01'
end_date = '2024-12-28'

# Fetch price data
data = yf.download(ticker, start=start_date, end=end_date)

# Generate buy and sell signals based on Low, High, and Close
combined_signals = generate_signals(data)

# Plot SPY on a separate subplot
fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(12, 12), sharex=True)

# Plot Low prices
ax1.plot(data.index, data['Low'], label='Low', alpha=0.35)
ax1.set_ylabel('Low Price')
ax1.legend(loc='best')

# Overlay buy and sell signals on Low chart
buy_signals_low = data['Low'].where(np.array(combined_signals) == 1)
sell_signals_low = data['Low'].where(np.array(combined_signals) == -1)

if not buy_signals_low.dropna().empty:
    ax1.scatter(buy_signals_low.index, buy_signals_low, marker='^', color='g', label='Buy Signal')
if not sell_signals_low.dropna().empty:
    ax1.scatter(sell_signals_low.index, sell_signals_low, marker='v', color='r', label='Sell Signal')

ax1.legend(loc='best')

# Plot High prices
ax2.plot(data.index, data['High'], label='High', alpha=0.35)
ax2.set_ylabel('High Price')
ax2.legend(loc='best')

# Overlay buy and sell signals on High chart
buy_signals_high = data['High'].where(np.array(combined_signals) == 1)
sell_signals_high = data['High'].where(np.array(combined_signals) == -1)

if not buy_signals_high.dropna().empty:
    ax2.scatter(buy_signals_high.index, buy_signals_high, marker='^', color='g', label='Buy Signal')
if not sell_signals_high.dropna().empty:
    ax2.scatter(sell_signals_high.index, sell_signals_high, marker='v', color='r', label='Sell Signal')

ax2.legend(loc='best')

# Plot Close prices
ax3.plot(data.index, data['Close'], label='Close', alpha=0.35)
ax3.set_ylabel('Close Price')
ax3.legend(loc='best')

# Overlay buy and sell signals on Close chart
buy_signals_close = data['Close'].where(np.array(combined_signals) == 1)
sell_signals_close = data['Close'].where(np.array(combined_signals) == -1)

if not buy_signals_close.dropna().empty:
    ax3.scatter(buy_signals_close.index, buy_signals_close, marker='^', color='g', label='Buy Signal')
if not sell_signals_close.dropna().empty:
    ax3.scatter(sell_signals_close.index, sell_signals_close, marker='v', color='r', label='Sell Signal')

ax3.legend(loc='best')

# Plot combined signals
ax4.plot(data.index, combined_signals, label='Combined Signals', color='blue', alpha=0.5)
ax4.set_xlabel('Date')
ax4.set_ylabel('Combined Signals')
ax4.legend(loc='best')

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()