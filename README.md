# E-commerce Sales and Customer Analysis

An end-to-end portfolio project for analyzing e-commerce revenue, customers,
products, markets, and repeat purchase behavior.

## Business questions

- Which categories and countries generate the most net revenue?
- How does revenue change over time?
- How many customers place repeat orders?
- Which segments should receive targeted promotions?

## Project structure

```text
data/                    Generated or source datasets
src/generate_data.py     Reproducible synthetic data generator
src/analyze.py           Summary metrics and chart/report generation
sql/analysis.sql          SQL queries for a relational implementation
reports/                 Generated charts and written findings
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/generate_data.py
python src/analyze.py
```

Open `reports/summary.md` for the written findings and `reports/` for charts.

## Method

The project uses a reproducible synthetic dataset as a no-login demo: 2,500
orders, 800 customers, five categories, and five markets. Data generation is
controlled with a fixed seed so that every run produces comparable results.

For a live portfolio version, replace the generated CSV with a real e-commerce
dataset and rerun the analysis without changing the report structure.

## Key metrics

- Net revenue
- Gross revenue
- Average order value
- Repeat customer rate
- Revenue by category and country
- Monthly revenue trend

## Tools

Python, pandas, NumPy, Matplotlib, SQL
