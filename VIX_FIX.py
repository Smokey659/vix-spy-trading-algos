#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 24 03:38:36 2023

@author: xandernostrand
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def calculate_ema(data, ema_period=30):
    return data.ewm(span=ema_period, adjust=False).mean()

def generate_signals(vix_data, ema_period=30):
    signals = []

    for i in range(len(vix_data)):
        if i >= ema_period:
            ema = calculate_ema(vix_data['Close'].iloc[i - ema_period:i], ema_period).iloc[-1]
            current_vix = vix_data['Close'].iloc[i]

            # Extract scalar values for comparison
            ema_value = ema.item()
            current_vix_value = current_vix.item()

            # Buy signal when VIX touches or crosses below EMA
            if current_vix_value < ema_value:
                signals.append(1)  # 1 represents a buy signal

            # Sell signal when VIX is above EMA (bearish) and a buy signal if VIX is below EMA (bullish)
            else:
                signals.append(-1)  # -1 represents a sell signal

        else:
            signals.append(0)  # 0 represents no signal for the initial days

    return signals

ticker = 'SPY'
vix_ticker = '^VIX'
start_date = '2023-08-01'
end_date = '2024-12-29'

# Fetch price data
data = yf.download(ticker, start=start_date, end=end_date)
vix_data = yf.download(vix_ticker, start=start_date, end=end_date)

# Calculate EMA for VIX
vix_data['VIX_EMA'] = calculate_ema(vix_data['Close'])

# Generate buy and sell signals based on VIX and EMA
vix_signals = generate_signals(vix_data)

# Plot SPY and VIX on separate subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Plot SPY closing prices
ax1.plot(data.index, data['Close'], label='SPY Close', alpha=0.35)
ax1.set_ylabel('SPY Price')
ax1.legend(loc='best')

# Overlay buy and sell signals on SPY chart
buy_signals = data['Close'].where(np.array(vix_signals) == 1)
sell_signals = data['Close'].where(np.array(vix_signals) == -1)

if not buy_signals.dropna().empty:
    ax1.scatter(buy_signals.index, buy_signals, marker='^', color='g', label='Buy Signal')
if not sell_signals.dropna().empty:
    ax1.scatter(sell_signals.index, sell_signals, marker='v', color='r', label='Sell Signal')

ax1.legend(loc='best')

# Plot VIX and VIX EMA on a separate subplot
ax2.plot(vix_data.index, vix_data['Close'], label='VIX', color='purple', alpha=0.35)
ax2.plot(vix_data.index, vix_data['VIX_EMA'], label='VIX EMA', linestyle='--', color='orange', linewidth=2)
ax2.set_xlabel('Date')
ax2.set_ylabel('VIX Price')
ax2.legend(loc='best')

# Overlay buy and sell signals on VIX chart
buy_signals_vix = vix_data['Close'].where(np.array(vix_signals) == 1)
sell_signals_vix = vix_data['Close'].where(np.array(vix_signals) == -1)

if not buy_signals_vix.dropna().empty:
    ax2.scatter(buy_signals_vix.index, buy_signals_vix, marker='^', color='g', label='Buy Signal')
if not sell_signals_vix.dropna().empty:
    ax2.scatter(sell_signals_vix.index, sell_signals_vix, marker='v', color='r', label='Sell Signal')

ax2.legend(loc='best')

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()
