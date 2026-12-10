"use strict";
const $ = id => document.getElementById(id);
document.querySelectorAll("[data-group]").forEach(button => button.addEventListener("click", () => {
  document.querySelectorAll("[data-group]").forEach(b => b.setAttribute("aria-pressed", String(b === button)));
  document.querySelectorAll("[data-category]").forEach(card => card.hidden = button.dataset.group !== "all" && card.dataset.category !== button.dataset.group);
}));
function updateGravity() {
  const mass = Number($("mass").value), g = Number($("world").value);
  if (!$("world").value || !Number.isFinite(mass) || mass <= 0 || mass > 1000) {
    $("weight").textContent = $("scale").textContent = "—"; return;
  }
  const format = n => n.toLocaleString("uk-UA", {maximumFractionDigits: 2});
  $("weight").textContent = format(mass * g * 9.80665);
  $("scale").textContent = "Еквівалент показання земних ваг: " + format(mass * g) + " кг";
}
$("mass").addEventListener("input", updateGravity); $("world").addEventListener("change", updateGravity); updateGravity();
const data = JSON.parse($("analytics-data").textContent);
let chart;
document.querySelectorAll("[data-chart]").forEach(button => button.addEventListener("click", () => {
  const card = data.find(item => item.key === button.dataset.chart);
  $("chart-title").textContent = card.title + " · " + card.unit;
  $("chart-dialog").showModal();
  if (chart) { chart.destroy(); chart = null; }
  $("chart-fallback").replaceChildren();
  if (window.Chart) {
    $("metric-chart").hidden = false;
    chart = new Chart($("metric-chart"), {type:"bar",data:{labels:card.rows.map(r=>r.name),datasets:[{label:card.unit,data:card.rows.map(r=>r.value),backgroundColor:"#e9c76a"}]},options:{indexAxis:"y",responsive:true,plugins:{legend:{display:false}},scales:{x:{ticks:{color:"#b8c4dc"},grid:{color:"#29354b"}},y:{ticks:{color:"#e8efff"}}}}});
  } else {
    $("metric-chart").hidden = true;
    card.rows.forEach(row => { const p = document.createElement("p"); p.textContent = row.name + ": " + row.value + " " + card.unit; $("chart-fallback").append(p); });
  }
}));
$("chart-close").addEventListener("click", () => $("chart-dialog").close());
