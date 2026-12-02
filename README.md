# 📊 Superstore Executive BI Dashboard

**Live app:** _paste your Streamlit URL here_

Interactive dashboard built with Streamlit + Plotly on the real **Superstore Sales** dataset (Kaggle, 9,994 order lines, 2011–2014).

## Features
- 4 sidebar filters (Year, Region, Category, Segment) with empty-state handling
- 5 KPI cards with year-over-year deltas and a margin target
- 4 interactive charts: trend, sub-category profit, discount vs profit, drill-down treemap
- Automated insight banner + filtered CSV download

## Screenshots
_Add 2–3 screenshots of the dashboard here._

## Key business insights (from the data)
1. Discounts above 20% push profit negative; discount-free orders earn the most.
2. Furniture sells ~$742K but earns only ~$18K profit; Tables and Bookcases lose money.
3. The Central region sells ~$501K but earns far less profit than West or East.

## Recommendations
1. **Cap discounts at 20%** and require approval for anything higher.
2. **Reprice or drop Tables** and review Bookcases supplier costs.
3. **Investigate Central region** pricing and discounting practices.

## Run locally
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Data
Superstore Sales dataset from Kaggle (`data/Superstore.csv`).
