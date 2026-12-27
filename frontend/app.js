const salesData = [
  { order_id: "ORD1", order_date: "2026-01-05", customer_id: "CUST1", region: "North", category: "Electronics", quantity: 2, sales: 12000 },
  { order_id: "ORD2", order_date: "2026-01-08", customer_id: "CUST2", region: "South", category: "Clothing", quantity: 3, sales: 4500 },
  { order_id: "ORD3", order_date: "2026-01-12", customer_id: "CUST3", region: "East", category: "Home", quantity: 1, sales: 3200 },
  { order_id: "ORD4", order_date: "2026-01-15", customer_id: "CUST1", region: "West", category: "Electronics", quantity: 1, sales: 8500 },
  { order_id: "ORD5", order_date: "2026-01-18", customer_id: "CUST4", region: "North", category: "Clothing", quantity: 4, sales: 6000 }
];

const chartBox = document.querySelector(".chart-box");

// Region filter dropdown
let filterSelect = document.getElementById("regionFilter");
if (!filterSelect && chartBox) {
  const wrap = document.createElement("div");
  wrap.style.marginBottom = "12px";
  wrap.innerHTML = `
    <label for="regionFilter" style="font-size:13px;color:#475569;margin-right:8px;">Filter Region:</label>
    <select id="regionFilter" style="padding:6px 10px;border-radius:6px;border:1px solid #cbd5e1;">
      <option value="ALL">All Regions</option>
      <option value="North">North</option>
      <option value="South">South</option>
      <option value="East">East</option>
      <option value="West">West</option>
    </select>
  `;
  const heading = chartBox.querySelector("h3");
  chartBox.insertBefore(wrap, heading ? heading.nextSibling : chartBox.firstChild);
  filterSelect = document.getElementById("regionFilter");
}

function renderDashboard(selectedRegion = "ALL") {
  const rows = selectedRegion === "ALL"
    ? salesData
    : salesData.filter(r => r.region === selectedRegion);

  // KPIs
  const totalRevenue = rows.reduce((s, r) => s + r.sales, 0);
  const totalOrders = rows.length;
  const totalQty = rows.reduce((s, r) => s + r.quantity, 0);

  document.getElementById("totalRevenue").textContent = "₹" + totalRevenue.toLocaleString("en-IN");
  document.getElementById("totalOrders").textContent = totalOrders;
  document.getElementById("totalQty").textContent = totalQty;

  // Table
  const tbody = document.getElementById("tableBody");
  tbody.innerHTML = "";
  rows.forEach(r => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${r.order_id}</td>
      <td>${r.order_date}</td>
      <td>${r.customer_id}</td>
      <td>${r.region}</td>
      <td>${r.category}</td>
      <td>${r.quantity}</td>
      <td>₹${r.sales.toLocaleString("en-IN")}</td>
    `;
    tbody.appendChild(tr);
  });

  // Region totals
  const regionTotals = {};
  salesData.forEach(r => {
    regionTotals[r.region] = (regionTotals[r.region] || 0) + r.sales;
  });

  const oldCanvas = document.getElementById("regionChart");
  if (oldCanvas) oldCanvas.remove();

  const oldWrap = document.getElementById("regionChartWrap");
  if (oldWrap) oldWrap.remove();

  const chartWrap = document.createElement("div");
  chartWrap.id = "regionChartWrap";
  chartWrap.style.display = "grid";
  chartWrap.style.gridTemplateColumns = `repeat(${Object.keys(regionTotals).length}, 1fr)`;
  chartWrap.style.gap = "16px";
  chartWrap.style.alignItems = "end";
  chartWrap.style.height = "220px";
  chartWrap.style.padding = "16px 8px 8px";
  chartWrap.style.borderBottom = "2px solid #cbd5e1";

  const maxVal = Math.max(...Object.values(regionTotals));

  Object.entries(regionTotals).forEach(([region, value]) => {
    const heightPct = Math.max(12, Math.round((value / maxVal) * 100));
    const isActive = selectedRegion === "ALL" || selectedRegion === region;

    const col = document.createElement("div");
    col.style.display = "flex";
    col.style.flexDirection = "column";
    col.style.alignItems = "center";
    col.style.height = "100%";
    col.style.justifyContent = "flex-end";
    col.style.opacity = isActive ? "1" : "0.4";

    const labelTop = document.createElement("div");
    labelTop.textContent = "₹" + value.toLocaleString("en-IN");
    labelTop.style.fontSize = "12px";
    labelTop.style.fontWeight = "600";
    labelTop.style.marginBottom = "6px";
    labelTop.style.color = "#0f172a";

    const bar = document.createElement("div");
    bar.style.width = "70%";
    bar.style.maxWidth = "70px";
    bar.style.height = `${heightPct}%`;
    bar.style.background = region === selectedRegion ? "#0f766e" : "#2563eb";
    bar.style.borderRadius = "8px 8px 0 0";
    bar.title = `${region}: ₹${value.toLocaleString("en-IN")}`;

    const labelBottom = document.createElement("div");
    labelBottom.textContent = region;
    labelBottom.style.fontSize = "13px";
    labelBottom.style.marginTop = "8px";
    labelBottom.style.color = "#334155";

    col.appendChild(labelTop);
    col.appendChild(bar);
    col.appendChild(labelBottom);
    chartWrap.appendChild(col);
  });

  chartBox.appendChild(chartWrap);

  // Category totals pill summary
  const catTotals = {};
  rows.forEach(r => {
    catTotals[r.category] = (catTotals[r.category] || 0) + r.sales;
  });

  let catBox = document.getElementById("categorySummary");
  if (!catBox) {
    catBox = document.createElement("div");
    catBox.id = "categorySummary";
    catBox.style.marginTop = "14px";
    catBox.style.display = "flex";
    catBox.style.flexWrap = "wrap";
    catBox.style.gap = "8px";
    chartBox.appendChild(catBox);
  }
  catBox.innerHTML = Object.entries(catTotals)
    .map(([cat, amt]) => `<span style="background:#eff6ff;color:#1d4ed8;padding:6px 10px;border-radius:999px;font-size:12px;font-weight:600;">${cat}: ₹${amt.toLocaleString("en-IN")}</span>`)
    .join("");
}

if (filterSelect) {
  filterSelect.addEventListener("change", (e) => renderDashboard(e.target.value));
}
renderDashboard("ALL");