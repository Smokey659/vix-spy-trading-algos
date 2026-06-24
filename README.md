# VIX / SPY EMA Trading Algorithms

A family of mean-reversion trading signals built on a simple idea: **the VIX tends to
revert to its own moving average, and that reversion is a useful timing signal for SPY.**

When the VIX drops below its EMA, volatility is compressing (risk-on); when it pushes
above, fear is rising (risk-off). These scripts test variations of that signal —
different price inputs (VIX Low vs. Close), EMA windows, and ways of pairing the VIX
signal with SPY positioning.

This is the project I iterated on the most — five versions refining the same core thesis.

## The iterations

| File | What it explores |
|---|---|
| `VIX_SPY_EMA_ALGO_Low.py` | Base signal — buy when VIX **Low** crosses below its EMA |
| `VIX_SPY_EMA_ALGO_Close.py` | Same idea on VIX **Close** instead of Low |
| `VIX_AlGO_improved.py` | Tightened entry/exit logic and parameters |
| `Combined_VIX_AlGO.py` | Combines signals and pairs the VIX read with SPY action |
| `VIX_FIX.py` | Bug-fix / cleanup pass on the combined version |

## Run it

```bash
pip install yfinance pandas numpy matplotlib
python VIX_SPY_EMA_ALGO_Low.py
```

Data is pulled live via `yfinance` (no API keys required). Two small sample CSVs
(`VIX_data.csv`, `AAPL_data.csv`) are included for offline reproducibility.

## Honest note

This is research / learning code from 2023–2024 — exploratory signal work, not a
production trading system. The value is in the iteration: five passes refining one
idea until the signal logic was clean.
