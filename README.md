# 📊 Superstore Executive BI Dashboard

**Live app:** https://superstore-bi-salma.streamlit.app/

Interactive dashboard built with Streamlit + Plotly on the real **Superstore Sales** dataset (Kaggle, 9,994 order lines, 2011–2014).

## Features
- 4 sidebar filters (Year, Region, Category, Segment) with empty-state handling
- 5 KPI cards with year-over-year deltas and a margin target
- 4 interactive charts: trend, sub-category profit, discount vs profit, drill-down treemap
- Automated insight banner + filtered CSV download

## Screenshots
<img width="3839" height="1828" alt="dashboard-1 png" src="https://github.com/user-attachments/assets/2b1e2175-f9d5-4671-9fe5-4cb1cd0911ba" />
<img width="3839" height="1823" alt="dashboard-2 png" src="https://github.com/user-attachments/assets/d18993ac-e9d1-4ef2-9b0d-597bc85be045" />
<img width="3087" height="1305" alt="dashboard-3 png" src="https://github.com/user-attachments/assets/673fd671-c2b2-4b9e-a01f-4dd9d9aaeddf" />
<img width="3087" height="1441" alt="dashboard-4 png" src="https://github.com/user-attachments/assets/352f82e2-7045-46cc-a18a-78e468320a47" />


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
