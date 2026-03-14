# Hyperliquid Trader Sentiment Analysis

## 1) Objective
Analyze how market sentiment (Fear/Greed) correlates with Hyperliquid trader performance and behavior, and derive actionable strategy rules.

## 2) Included files
- `notebook/full_analysis.ipynb`: complete analysis pipeline (Part A/B/C)
- `app.py`: existing Streamlit dashboard
- `outputs/pnl_by_sentiment.png`
- `outputs/win_rate_by_sentiment.png`
- `outputs/long_short_ratio_by_sentiment.png`
- `outputs/sentiment_summary.csv`
- `outputs/daily_trader_metrics.csv`
- `outputs/frequency_segments.csv`
- `outputs/profit_segments.csv`

## 3) Setup
1. Create and activate venv:
    - `python -m venv .venv`
    - `.venv\Scripts\Activate.ps1` (PowerShell)
2. Install requirements:
    - `pip install -U pip`
    - `pip install pandas numpy matplotlib seaborn streamlit`

## 4) Run
### Notebook
- Open `notebook/full_analysis.ipynb` and run all cells.

### Streamlit dashboard
- `streamlit run app.py`

## 5) Data profiling (Part A findings)
- `merged_data.csv` has 211,224 rows and 23 columns.
- No duplicates.
- Missing 6 rows in `classification`, `timestamp`, `value`.
- Timestamp field `Timestamp IST` is parsed to `datetime` and daily interval.
- Derived metrics: daily PnL by trader, win rate, average trade size, long/short ratio.

## 6) Analysis outcomes (Part B)
1. Greed days show higher average PnL (~53.9 vs 49.2) and win rate (~42.0% vs 40.8%) than Fear days.
2. Greed days bias short trades (~53%) while Fear is almost neutral (~50/50).
3. Tail loss risk is higher at Greed (worst single PnL ~-117k) than Fear (-35k); but aggregate PnL remains better.
4. Frequent traders (top 32 by trade count) average 300k+ total PnL with ~40% win rate.

## 7) Actionable strategy recommendations (Part C)
- **Rule 1:** During Greed, favor disciplined short/inverse bias with tight drawdown control (stop-loss) and modest size (4.5k USD avg).  
- **Rule 2:** During Fear, reduce risk per trade, focus on high-probability setups and lower leverage equivalents (smaller USD size).  
- **Rule 3:** Operationally monitor frequent traders as leading indicator; use their momentum bias with caution settings.

## 8) Note
- Leverage field is not included in merged dataset, so leverage distribution is inferred from size metrics.
- The notebook includes further segmentation and CSV outputs for reporting.
