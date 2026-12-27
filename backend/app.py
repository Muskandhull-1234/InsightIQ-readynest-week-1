import json
import sqlite3
from pathlib import Path
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "backend" / "insightiq.db"
OUT_DIR = BASE_DIR / "analytics" / "outputs"

app = FastAPI(title="InsightIQ Backend API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def dashboard_home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0" />
      <title>InsightIQ — Sales Analytics Dashboard</title>
      <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; margin: 0; background: #f4f6f9; color: #1e293b; }
        header { background: linear-gradient(135deg, #1d4ed8, #0f172a); color: white; padding: 24px 32px; }
        header h1 { margin: 0; font-size: 26px; }
        header p { margin: 6px 0 0; opacity: 0.85; font-size: 14px; }
        .container { max-width: 1100px; margin: 24px auto; padding: 0 20px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 24px; }
        .card { background: white; border-radius: 12px; padding: 18px 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.06); }
        .card .label { font-size: 13px; color: #64748b; text-transform: uppercase; letter-spacing: 0.5px; }
        .card .value { font-size: 28px; font-weight: 700; color: #0f172a; margin-top: 8px; }
        .section-title { font-size: 18px; font-weight: 600; margin: 20px 0 12px; }
        .charts { display: grid; grid-template-columns: repeat(auto-fit, minmax(360px, 1fr)); gap: 16px; }
        .chart-card { background: white; border-radius: 12px; padding: 16px; box-shadow: 0 4px 12px rgba(0,0,0,0.06); }
        .chart-card img { width: 100%; border-radius: 8px; }
      </style>
    </head>
    <body>
      <header>
        <h1>InsightIQ — Sales Analytics Dashboard</h1>
        <p>Live FastAPI + SQLite + NumPy/Pandas/Matplotlib Backend</p>
      </header>
      <div class="container">
        <div class="grid" id="kpi-grid">
          <div class="card"><div class="label">Total Orders</div><div class="value" id="orders">-</div></div>
          <div class="card"><div class="label">Total Quantity</div><div class="value" id="qty">-</div></div>
          <div class="card"><div class="label">Total Revenue</div><div class="value" id="rev">-</div></div>
          <div class="card"><div class="label">Avg Order Value</div><div class="value" id="aov">-</div></div>
        </div>

        <div class="section-title">Advanced NumPy Statistics</div>
        <div class="grid">
          <div class="card"><div class="label">P90 Sales</div><div class="value" id="p90">-</div></div>
          <div class="card"><div class="label">Max Z-Score</div><div class="value" id="zscore">-</div></div>
          <div class="card"><div class="label">Avg Revenue / Qty</div><div class="value" id="rpq">-</div></div>
        </div>

        <div class="section-title">Visualizations</div>
        <div class="charts">
          <div class="chart-card">
            <h3>Sales by Region</h3>
            <img src="/api/charts/region" alt="Region Sales Chart" />
          </div>
          <div class="chart-card">
            <h3>Sales by Category</h3>
            <img src="/api/charts/category" alt="Category Sales Chart" />
          </div>
        </div>
      </div>
<div class="chart-card">
            <h3>Sales by Trend</h3>
            <img src="/api/charts/trend" alt="Sales Trend Chart" />
          </div>

      <script>
        fetch('/api/kpis').then(r => r.json()).then(d => {
          document.getElementById('orders').innerText = d.total_orders ?? '-';
          document.getElementById('qty').innerText = d.total_quantity ?? '-';
          document.getElementById('rev').innerText = '₹' + (d.total_revenue ?? 0).toFixed(1);
          document.getElementById('aov').innerText = '₹' + (d.avg_order_value ?? 0).toFixed(1);
        });
        fetch('/api/stats/numpy-extra').then(r => r.json()).then(d => {
          document.getElementById('p90').innerText = '₹' + (d.p90_sales ?? 0).toFixed(1);
          document.getElementById('zscore').innerText = (d.max_z_score ?? 0).toFixed(2);
          document.getElementById('rpq').innerText = '₹' + (d.revenue_per_qty_mean ?? 0).toFixed(1);
        });
      </script>
    </body>
    </html>
    """

@app.get("/api/kpis")
def get_kpis():
    kpi_file = OUT_DIR / "summary_kpis.json"
    if kpi_file.exists():
        return json.loads(kpi_file.read_text(encoding="utf-8"))
    return {"error": "Run analytics/pipeline.py first."}

@app.get("/api/stats/numpy-extra")
def numpy_extra():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT sales, quantity FROM sales_orders").fetchall()
    conn.close()
    if not rows:
        return {"count": 0}
    arr = np.array(rows, dtype=float)
    sales = arr[:, 0]
    qty = arr[:, 1]
    z_scores = (sales - np.mean(sales)) / (np.std(sales) if np.std(sales) else 1.0)
    return {
        "count": int(len(sales)),
        "p90_sales": float(np.percentile(sales, 90)),
        "max_z_score": float(np.max(z_scores)),
        "revenue_per_qty_mean": float(np.mean(np.divide(sales, qty, out=np.zeros_like(sales), where=qty > 0))),
    }

@app.get("/api/charts/{name}")
def get_chart(name: str):
    files = {
        "region": OUT_DIR / "region_sales.png",
        "category": OUT_DIR / "category_sales.png",
        "trend":OUT_DIR/"trend_sales.png",
    }
    path = files.get(name)
    if not path or not path.exists():
        return {"error": "Chart not found."}
    return FileResponse(path, media_type="image/png")