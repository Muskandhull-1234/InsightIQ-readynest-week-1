\# InsightIQ — Sales Analytics Dashboard (Week 1)



End-to-end data analytics project built for \*\*ReadyNest Corp\*\* using \*\*Python (NumPy, Pandas, Matplotlib)\*\*, \*\*SQL (MySQL / SQLite)\*\*, \*\*FastAPI\*\*, and an \*\*HTML/CSS/JS\*\* frontend.



\## Project Structure

\- `data/sales\_data.csv` — Sales dataset

\- `analytics/pipeline.py` — NumPy, Pandas, and Matplotlib pipeline generating KPIs and charts

\- `backend/init\_db.py` — Initializes SQLite database (`backend/insightiq.db`)

\- `backend/app.py` — FastAPI server with KPI, NumPy stats, and chart endpoints

\- `sql/` — MySQL schema, data quality checks, and analytics queries

\- `frontend/` — Dashboard UI files

\- `reports/` — Plans, data dictionary, and proof screenshots



\## Key Verified Metrics (Sample Run)

\- \*\*Total Orders:\*\* 5 | \*\*Total Quantity:\*\* 8

\- \*\*Total Revenue:\*\* 3900.0 | \*\*Avg Order Value:\*\* 780.0

\- \*\*Avg Unit Price:\*\* 610.0 | \*\*P90 Sales:\*\* 1080.0

\- \*\*Top Region:\*\* North (followed by South, East, West)



\## How to Run Locally

1\. Install packages:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

