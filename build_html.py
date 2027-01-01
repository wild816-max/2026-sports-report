import json

with open(r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report\cleaned_data.json", "r", encoding="utf-8") as f:
    data_json = f.read()

html_template = r"""<!DOCTYPE html>
<html lang="zh-Hant" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>跑步訓練與進度中心 · 10K SUB 50 → SUB 40</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
  <style>
    :root {
      --bg: #0b1120;
      --bg-card: #111a2e;
      --bg-card-hover: #17233d;
      --bg-subtle: #1a2642;
      --border: rgba(148, 163, 184, 0.14);
      --text: #f1f5f9;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --accent-run: #38bdf8;
      --accent-row: #2dd4bf;
      --accent-trail: #fb923c;
      --accent-hike: #a78bfa;
      --accent-hr: #f43f5e;
      --accent-gold: #facc15;
      --accent-green: #4ade80;
      --shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
      --radius: 16px;
    }

    [data-theme="light"] {
      --bg: #f4f6fb;
      --bg-card: #ffffff;
      --bg-card-hover: #f8fafc;
      --bg-subtle: #eef2f9;
      --border: rgba(15, 23, 42, 0.09);
      --text: #0f172a;
      --text-muted: #475569;
      --text-dim: #64748b;
      --accent-run: #0284c7;
      --accent-row: #0d9488;
      --accent-trail: #ea580c;
      --accent-hike: #7c3aed;
      --accent-hr: #e11d48;
      --accent-gold: #ca8a04;
      --accent-green: #16a34a;
      --shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang TC", "Microsoft JhengHei", "Noto Sans TC", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      transition: background 0.25s, color 0.25s;
    }

    .container {
      max-width: 1320px;
      margin: 0 auto;
      padding: 28px 20px 64px;
    }

    /* Header */
    .hero {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-end;
      gap: 16px;
      margin-bottom: 22px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }
    .hero-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent-run);
      background: rgba(56, 189, 248, 0.14);
      padding: 5px 12px;
      border-radius: 999px;
      margin-bottom: 10px;
    }
    .hero h1 {
      font-size: clamp(25px, 3.4vw, 36px);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.2;
    }
    .hero-sub {
      color: var(--text-muted);
      font-size: 14.5px;
      margin-top: 6px;
    }
    .hero-actions {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
    }
    .btn {
      background: var(--bg-card);
      color: var(--text);
      border: 1px solid var(--border);
      padding: 8px 14px;
      border-radius: 10px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      text-decoration: none;
    }
    .btn:hover {
      background: var(--bg-card-hover);
      border-color: var(--accent-run);
    }

    /* Update Banner */
    .update-banner {
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(74, 222, 128, 0.09));
      border: 1px solid rgba(56, 189, 248, 0.3);
      border-radius: 14px;
      padding: 14px 18px;
      margin-bottom: 22px;
      font-size: 13.5px;
    }
    .update-banner strong { color: var(--accent-run); }

    /* KPI Grid */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
      gap: 15px;
      margin-bottom: 24px;
    }
    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px 20px;
      box-shadow: var(--shadow);
      position: relative;
      overflow: hidden;
      transition: transform 0.2s;
    }
    .kpi-card:hover { transform: translateY(-2px); }
    .kpi-card::before {
      content: "";
      position: absolute;
      top: 0; left: 0; right: 0;
      height: 3px;
      background: var(--kpi-color, var(--accent-run));
    }
    .kpi-label {
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .kpi-value {
      font-size: 27px;
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.15;
    }
    .kpi-unit {
      font-size: 13px;
      font-weight: 600;
      color: var(--text-muted);
      margin-left: 4px;
    }
    .kpi-sub {
      font-size: 12px;
      color: var(--text-dim);
      margin-top: 7px;
    }

    /* Cards & Grids */
    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 22px;
      box-shadow: var(--shadow);
      margin-bottom: 22px;
    }
    .card-header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 18px;
    }
    .card-title {
      font-size: 17.5px;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .card-desc {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    /* 10K Goals Roadmap */
    .goals-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 16px;
      margin-bottom: 18px;
    }
    @media (max-width: 860px) {
      .goals-grid { grid-template-columns: 1fr; }
    }
    .goal-card {
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px 20px;
    }
    .goal-card.active-goal {
      border-color: rgba(56, 189, 248, 0.55);
      background: linear-gradient(160deg, rgba(56, 189, 248, 0.12), var(--bg-subtle) 65%);
    }
    .goal-stage {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 11.5px;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 999px;
      margin-bottom: 10px;
    }
    .goal-title {
      font-size: 28px;
      font-weight: 900;
      letter-spacing: -0.02em;
      line-height: 1.15;
    }
    .goal-pace {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-muted);
      margin-top: 4px;
    }
    .goal-bar-wrap {
      margin: 12px 0 8px;
      height: 8px;
      background: rgba(148, 163, 184, 0.18);
      border-radius: 999px;
      overflow: hidden;
    }
    .goal-bar {
      height: 100%;
      border-radius: 999px;
    }
    .goal-note {
      font-size: 12.5px;
      color: var(--text-muted);
      line-height: 1.55;
    }

    /* Pace Zones Strip */
    .zones-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 12px;
      padding-top: 14px;
      border-top: 1px dashed var(--border);
    }
    .zone-pill {
      background: var(--bg-subtle);
      border-radius: 11px;
      padding: 12px 14px;
      border-left: 4px solid var(--z-color, var(--accent-run));
    }
    .zone-pill h4 { font-size: 13px; font-weight: 700; margin-bottom: 3px; }
    .zone-pill .z-val { font-size: 15px; font-weight: 800; color: var(--text); }
    .zone-pill p { font-size: 12px; color: var(--text-muted); margin-top: 2px; }

    /* Training Plan */
    .plan-progress-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
      background: var(--bg-subtle);
      padding: 12px 16px;
      border-radius: 12px;
      font-size: 13px;
    }
    .plan-bar-track {
      flex: 1;
      min-width: 140px;
      height: 9px;
      background: rgba(148, 163, 184, 0.2);
      border-radius: 999px;
      overflow: hidden;
    }
    .plan-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, var(--accent-row), var(--accent-run));
      border-radius: 999px;
      transition: width 0.3s;
    }
    .week-block {
      margin-bottom: 18px;
      border: 1px solid var(--border);
      border-radius: 13px;
      overflow: hidden;
    }
    .week-header {
      background: var(--bg-subtle);
      padding: 11px 16px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      border-bottom: 1px solid var(--border);
    }
    .week-title { font-weight: 700; font-size: 14.5px; }
    .week-meta { font-size: 12.5px; color: var(--text-muted); }
    .plan-row {
      display: grid;
      grid-template-columns: 34px 92px 104px 1.45fr 1fr 168px;
      gap: 10px;
      align-items: center;
      padding: 11px 16px;
      border-bottom: 1px solid var(--border);
      font-size: 13px;
      transition: background 0.15s;
    }
    .plan-row:last-child { border-bottom: none; }
    .plan-row:hover { background: var(--bg-card-hover); }
    .plan-row.completed { opacity: 0.68; }
    .plan-row.completed .plan-workout { text-decoration: line-through; }
    .plan-check {
      width: 18px;
      height: 18px;
      accent-color: var(--accent-row);
      cursor: pointer;
    }
    .dist-select {
      width: 100%;
      background: var(--bg-subtle);
      color: var(--accent-run);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 6px 8px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
      outline: none;
    }
    .dist-select:hover, .dist-select:focus { border-color: var(--accent-run); }
    .week-subtotal {
      background: rgba(56, 189, 248, 0.08);
      border-top: 1px solid var(--border);
      padding: 10px 16px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      font-size: 13px;
    }
    .week-subtotal strong { color: var(--accent-run); font-size: 14px; }
    .week-subtotal .done-km { color: var(--accent-row); font-weight: 700; }
    @media (max-width: 880px) {
      .plan-row { grid-template-columns: 28px 1fr; gap: 6px; }
      .plan-row > :nth-child(n+3) { grid-column: 2; }
    }
    .type-pill {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 700;
      text-align: center;
    }
    .pill-easy { background: rgba(74, 222, 128, 0.16); color: var(--accent-green); }
    .pill-interval { background: rgba(244, 63, 94, 0.16); color: var(--accent-hr); }
    .pill-tempo { background: rgba(251, 146, 60, 0.16); color: var(--accent-trail); }
    .pill-lsd { background: rgba(56, 189, 248, 0.16); color: var(--accent-run); }
    .pill-test { background: rgba(250, 204, 21, 0.18); color: var(--accent-gold); }

    /* Progress Comparison Strip */
    .stage-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
      margin-bottom: 20px;
    }
    .stage-card {
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px 16px;
    }
    .stage-card.latest {
      border-color: rgba(74, 222, 128, 0.5);
      background: linear-gradient(155deg, rgba(74, 222, 128, 0.12), var(--bg-subtle) 65%);
    }
    .stage-month {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
      margin-bottom: 8px;
    }
    .stage-main {
      font-size: 22px;
      font-weight: 800;
      color: var(--text);
      margin-bottom: 6px;
    }
    .stage-metrics {
      font-size: 12.5px;
      color: var(--text-muted);
      line-height: 1.65;
    }

    /* Running Charts Grid */
    .charts-stack {
      display: grid;
      grid-template-columns: 1.25fr 1fr;
      gap: 20px;
    }
    @media (max-width: 980px) {
      .charts-stack { grid-template-columns: 1fr; }
    }
    .chart-panel {
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 13px;
      padding: 16px;
    }
    .chart-panel-title {
      font-size: 14.5px;
      font-weight: 700;
      margin-bottom: 3px;
    }
    .chart-panel-sub {
      font-size: 12px;
      color: var(--text-muted);
      margin-bottom: 12px;
    }
    .chart-wrap {
      position: relative;
      height: 330px;
      width: 100%;
    }
    .chart-legend-strip {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 10px;
      font-size: 11.5px;
      color: var(--text-muted);
    }

    /* Segmented Tabs */
    .tabs {
      display: inline-flex;
      background: var(--bg-subtle);
      padding: 4px;
      border-radius: 10px;
      gap: 4px;
      flex-wrap: wrap;
    }
    .tab-btn {
      border: none;
      background: transparent;
      color: var(--text-muted);
      padding: 6px 12px;
      border-radius: 7px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
    }
    .tab-btn.active {
      background: var(--bg-card);
      color: var(--text);
      box-shadow: 0 2px 6px rgba(0,0,0,0.18);
    }

    /* Heatmap */
    .heatmap-outer { overflow-x: auto; padding-bottom: 6px; }
    .heatmap-months {
      display: grid;
      grid-template-columns: repeat(54, 15px);
      gap: 4px;
      margin-left: 32px;
      margin-bottom: 6px;
      font-size: 11px;
      color: var(--text-muted);
    }
    .heatmap-body { display: flex; gap: 6px; }
    .heatmap-days {
      display: grid;
      grid-template-rows: repeat(7, 15px);
      gap: 4px;
      font-size: 10.5px;
      color: var(--text-dim);
      width: 26px;
      text-align: right;
      padding-right: 4px;
      line-height: 15px;
    }
    .heatmap-grid {
      display: grid;
      grid-template-rows: repeat(7, 15px);
      grid-auto-flow: column;
      grid-auto-columns: 15px;
      gap: 4px;
    }
    .hm-cell {
      width: 15px;
      height: 15px;
      border-radius: 3.5px;
      background: var(--bg-subtle);
      cursor: default;
      transition: transform 0.12s, outline 0.12s;
    }
    .hm-cell.has-data { cursor: pointer; }
    .hm-cell:hover { transform: scale(1.25); outline: 1.5px solid var(--text); z-index: 2; }
    .hm-legend {
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-top: 12px;
      font-size: 12px;
      color: var(--text-muted);
      align-items: center;
    }
    .legend-item { display: inline-flex; align-items: center; gap: 6px; }
    .legend-dot { width: 11px; height: 11px; border-radius: 3px; display: inline-block; }

    /* Tooltip */
    #tooltip {
      position: fixed;
      pointer-events: none;
      background: rgba(15, 23, 42, 0.96);
      color: #f8fafc;
      border: 1px solid rgba(148, 163, 184, 0.28);
      padding: 10px 13px;
      border-radius: 10px;
      font-size: 12.5px;
      line-height: 1.5;
      box-shadow: 0 12px 28px rgba(0,0,0,0.45);
      opacity: 0;
      transition: opacity 0.12s;
      z-index: 9999;
      max-width: 280px;
    }

    /* Personal Bests */
    .pb-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
    }
    .pb-card {
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 15px 16px;
    }
    .pb-tag { font-size: 11.5px; font-weight: 700; letter-spacing: 0.03em; margin-bottom: 4px; }
    .pb-val { font-size: 22px; font-weight: 800; margin-bottom: 3px; }
    .pb-meta { font-size: 12px; color: var(--text-muted); }

    /* Table */
    .table-controls {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 14px;
      align-items: center;
    }
    .input, .select {
      background: var(--bg-subtle);
      color: var(--text);
      border: 1px solid var(--border);
      padding: 8px 12px;
      border-radius: 9px;
      font-size: 13px;
      outline: none;
    }
    .input:focus, .select:focus { border-color: var(--accent-run); }
    .table-scroll {
      overflow-x: auto;
      max-height: 460px;
      overflow-y: auto;
      border-radius: 10px;
      border: 1px solid var(--border);
    }
    table.data-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      font-variant-numeric: tabular-nums;
    }
    table.data-table th {
      position: sticky;
      top: 0;
      background: var(--bg-subtle);
      color: var(--text-muted);
      text-align: left;
      padding: 11px 12px;
      font-weight: 700;
      cursor: pointer;
      user-select: none;
      white-space: nowrap;
      border-bottom: 1px solid var(--border);
      z-index: 1;
    }
    table.data-table th:hover { color: var(--text); }
    table.data-table td {
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
    }
    table.data-table tr:hover td { background: var(--bg-card-hover); }
    .badge {
      display: inline-block;
      padding: 3px 9px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 700;
    }
    .badge-interval { background: rgba(244, 63, 94, 0.16); color: var(--accent-hr); }
    .badge-tempo { background: rgba(251, 146, 60, 0.16); color: var(--accent-trail); }
    .badge-steady { background: rgba(56, 189, 248, 0.16); color: var(--accent-run); }
    .badge-easy { background: rgba(74, 222, 128, 0.16); color: var(--accent-green); }
    .badge-other { background: rgba(167, 139, 250, 0.16); color: var(--accent-hike); }
    .note-pill {
      font-size: 11px;
      color: var(--text-dim);
      background: var(--bg-subtle);
      padding: 2px 7px;
      border-radius: 6px;
    }

    footer {
      text-align: center;
      color: var(--text-dim);
      font-size: 12.5px;
      margin-top: 32px;
    }
  </style>
</head>
<body>
  <div id="tooltip"></div>
  <div class="container">
    <!-- Header -->
    <header class="hero">
      <div>
        <div class="hero-badge">🏃 10K RUNNING TRAINING HUB · ROAD TO SUB 40</div>
        <h1>跑步訓練與進度中心</h1>
        <p class="hero-sub">專注路跑訓練、配速與有氧效率追蹤 · 數據更新至 1/1/2027 · 累計 37 次路跑 / 112.1 km</p>
      </div>
      <div class="hero-actions">
        <a class="btn" href="#goals">🎯 10K 目標</a>
        <a class="btn" href="#jan-plan">📅 8 週課表</a>
        <a class="btn" href="#progress">🚀 進步追蹤</a>
        <a class="btn" href="#log">📋 跑步明細</a>
        <button class="btn" id="themeToggle" onclick="toggleTheme()">☀️ 淺色模式</button>
      </div>
    </header>

    <!-- Latest Session Highlight Banner -->
    <div class="update-banner">
      🆕 <strong>1/1/2027 元旦 Tempo 課表（共 6.33 km）</strong>：熱身 1.27 km (6:05/km) → <strong>主課表 4.05 km @ 5:02/km（步頻 179 spm、步幅 1.11 m｜手錶記錄 149 bpm，因 16–19°C 低溫光學心率可能偏低，實感約 Z3–Z4）</strong> → 緩和 1.01 km (7:38/km)。配速與步頻極穩，正式啟動 8 週 <strong>SUB 50</strong> 課表！
    </div>

    <!-- Running KPI Cards -->
    <section class="kpi-grid" id="runningKpis"></section>

    <!-- 10K Goals Roadmap -->
    <section class="card" id="goals">
      <div class="card-header">
        <div>
          <div class="card-title">🎯 10 公里進階目標路線圖（Road to SUB 40）</div>
          <div class="card-desc">以 27/12/2026 賽事 PB（9.82 km 實測 53:29 → 推算 10K <strong>54:28</strong>）與 1/1/2027 Tempo（4.05 km @ 5:02/km · HR 149）為基準</div>
        </div>
      </div>

      <!-- Current 10K PB Benchmark Banner -->
      <div style="background:linear-gradient(135deg, rgba(250,204,21,0.12), rgba(56,189,248,0.10)); border:1px solid rgba(250,204,21,0.35); border-radius:13px; padding:14px 18px; margin-bottom:16px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px;">
        <div>
          <div style="font-size:12px; font-weight:700; color:var(--accent-gold); letter-spacing:0.04em;">🏅 目前 10K 實戰 PB 基準（27/12/2026 賽事）</div>
          <div style="font-size:22px; font-weight:900; margin-top:2px;">推算 10K：<span style="color:var(--accent-gold);">54:28</span> <span style="font-size:13.5px; font-weight:600; color:var(--text-muted);">（賽道 9.82 km 實測 53:29 · 均速 5:27/km · HR 158）</span></div>
        </div>
        <div style="display:flex; flex-wrap:wrap; gap:10px; font-size:12.5px;">
          <span style="background:var(--bg-card); border:1px solid var(--border); padding:6px 11px; border-radius:9px;">距 SUB 50：<strong style="color:var(--accent-run);">-4:28</strong>（-27秒/km）</span>
          <span style="background:var(--bg-card); border:1px solid var(--border); padding:6px 11px; border-radius:9px;">距 SUB 45：<strong style="color:var(--accent-trail);">-9:28</strong>（-57秒/km）</span>
          <span style="background:var(--bg-card); border:1px solid var(--border); padding:6px 11px; border-radius:9px;">距 SUB 40：<strong style="color:var(--accent-gold);">-14:28</strong>（-1:27/km）</span>
        </div>
      </div>

      <div class="goals-grid">
        <div class="goal-card active-goal">
          <div class="goal-stage" style="background:rgba(56,189,248,0.2);color:var(--accent-run);">🔥 短期目標 · 2027 年上半年</div>
          <div class="goal-title" style="color:var(--accent-run);">SUB 50</div>
          <div class="goal-pace">目標均速 5:00 /km（總時間 &lt; 50:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 84%; background: linear-gradient(90deg, #2dd4bf, #38bdf8);"></div>
          </div>
          <div class="goal-note">
            <strong>目前進度：進入衝刺期（~84%）</strong><br/>
            1/1 已穩定跑出 4.05 km @ 5:02/km（步頻 179 spm）。透過 8 週專項課表把 5:00/km 續航延伸至 10 km，目標 21/2 順利破 50！
          </div>
        </div>

        <div class="goal-card">
          <div class="goal-stage" style="background:rgba(251,146,60,0.18);color:var(--accent-trail);">🚀 中期目標 · 2028 年上半年</div>
          <div class="goal-title" style="color:var(--accent-trail);">SUB 45</div>
          <div class="goal-pace">目標均速 4:30 /km（總時間 &lt; 45:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 48%; background: linear-gradient(90deg, #fb923c, #f97316);"></div>
          </div>
          <div class="goal-note">
            <strong>關鍵門檻：每公里再快 30 秒</strong><br/>
            需將週跑量提升至 40–50 km，透過 1000m 間歇（4:15–4:20/km）與 6–8 km 閾值跑（4:35/km）持續拉升乳酸閾值。
          </div>
        </div>

        <div class="goal-card">
          <div class="goal-stage" style="background:rgba(250,204,21,0.18);color:var(--accent-gold);">👑 長期目標 · 40 歲前</div>
          <div class="goal-title" style="color:var(--accent-gold);">SUB 40</div>
          <div class="goal-pace">目標均速 4:00 /km（總時間 &lt; 40:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 24%; background: linear-gradient(90deg, #facc15, #eab308);"></div>
          </div>
          <div class="goal-note">
            <strong>精英市民跑者殿堂</strong><br/>
            你在 11–12 月已展現 4:04–4:08/km 的短程速度天賦（步頻 182 spm）！未來搭配 55–65 km/週 系統化週期與肌力訓練即可衝刺。
          </div>
        </div>
      </div>

      <!-- Official Garmin HRR% 5-Zone Reference -->
      <div style="margin-top:16px; padding-top:16px; border-top:1px dashed var(--border);">
        <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; margin-bottom:12px;">
          <div style="font-size:14px; font-weight:700;">⌚ 個人 Garmin 心率區間（HRR % 儲備心率法）</div>
          <div style="font-size:12.5px; color:var(--text-muted);">靜止心率 <strong>54 bpm</strong> ｜ 最大心率 <strong>188 bpm</strong> ｜ 冬天低溫請以「配速＋體感」輔助，避免光學心率低估</div>
        </div>
        <div class="zones-grid" style="padding-top:0; border-top:none; grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));">
          <div class="zone-pill" style="--z-color: #94a3b8">
            <h4>⚪ Z1 恢復（50–60% HRR）</h4>
            <div class="z-val">121 – 134 bpm</div>
            <p>熱身、緩和、極輕鬆恢復跑。</p>
          </div>
          <div class="zone-pill" style="--z-color: var(--accent-green)">
            <h4>🟢 Z2 有氧打底（60–70% HRR）</h4>
            <div class="z-val">134 – 148 bpm</div>
            <p><strong>Easy / LSD</strong>｜6:30–7:20/km（搭配講話測試）。</p>
          </div>
          <div class="zone-pill" style="--z-color: var(--accent-run)">
            <h4>🔵 Z3 有氧節奏（70–80% HRR）</h4>
            <div class="z-val">148 – 161 bpm</div>
            <p>馬拉松配速感、Tempo 前段過渡區。</p>
          </div>
          <div class="zone-pill" style="--z-color: var(--accent-trail)">
            <h4>🟠 Z4 乳酸閾值（80–90% HRR）</h4>
            <div class="z-val">161 – 175 bpm</div>
            <p><strong>Tempo / 10K 實戰</strong>｜4:55–5:05/km。</p>
          </div>
          <div class="zone-pill" style="--z-color: var(--accent-hr)">
            <h4>🔴 Z5 最大攝氧（90–100% HRR）</h4>
            <div class="z-val">175 – 188 bpm</div>
            <p><strong>Interval 間歇</strong>｜4:15–4:45/km（配速為主）。</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 8-Week SUB 50 Training Plan -->
    <section class="card" id="jan-plan">
      <div class="card-header">
        <div>
          <div class="card-title">📅 8 週 SUB 50 專項訓練課表（28/12 – 21/2）</div>
          <div class="card-desc">「3 週建量 → W4 減量 → W5–6 巔峰 → W7–8 賽前減量＋10K 目標日」｜間歇純採 400 / 800 / 1000m｜可自訂每課距離，每週跑量小計即時連動</div>
        </div>
        <div class="tabs" id="planWeekTabs">
          <button class="tab-btn active" onclick="filterPlan('ALL', this)">全 8 週</button>
          <button class="tab-btn" onclick="filterPlan('W1', this)">W1</button>
          <button class="tab-btn" onclick="filterPlan('W2', this)">W2</button>
          <button class="tab-btn" onclick="filterPlan('W3', this)">W3</button>
          <button class="tab-btn" onclick="filterPlan('W4', this)">W4 減量</button>
          <button class="tab-btn" onclick="filterPlan('W5', this)">W5</button>
          <button class="tab-btn" onclick="filterPlan('W6', this)">W6 巔峰</button>
          <button class="tab-btn" onclick="filterPlan('W7', this)">W7</button>
          <button class="tab-btn" onclick="filterPlan('W8', this)">W8 目標日</button>
        </div>
      </div>

      <div class="plan-progress-bar">
        <strong id="planProgressText">8 週進度：已完成 3 / 31 課（10%）</strong>
        <div class="plan-bar-track"><div class="plan-bar-fill" id="planBarFill" style="width:10%"></div></div>
        <span id="planTotalKmText" style="font-weight:700;color:var(--accent-run);">計畫總跑量：246.3 km ｜ 已完成：16.8 km</span>
        <button class="btn" style="padding:5px 10px;font-size:12px;" onclick="resetPlanDistances()">↺ 重設預設距離</button>
      </div>

      <div id="janPlanContainer"></div>
    </section>

    <!-- Upgraded Running Progress Center -->
    <section class="card" id="progress">
      <div class="card-header">
        <div>
          <div class="card-title">🚀 跑步進步追蹤中心（同類課表：配速 × 心率對比）</div>
          <div class="card-desc">「Tempo 比 Tempo、Easy 比 Easy、Interval 比 Interval」｜同心率跑更快、或同配速心率更低，就是最真實的進步！</div>
        </div>
        <div class="tabs" id="runFilterTabs">
          <button class="tab-btn active" onclick="setRunFilter('tempo', this)">🟠 Tempo / 比賽（4:45–5:45）</button>
          <button class="tab-btn" onclick="setRunFilter('easy', this)">🟢 Easy / 有氧（≥ 5:45）</button>
          <button class="tab-btn" onclick="setRunFilter('interval', this)">🔴 Interval（&lt; 4:45）</button>
          <button class="tab-btn" onclick="setRunFilter('main', this)">🎯 全部主課表（≥ 2 km）</button>
        </div>
      </div>

      <!-- Monthly Stage Comparison Cards -->
      <div class="stage-grid" id="stageComparison"></div>

      <!-- Dual Intuitive Charts: Pace vs HR Trend + Pace-HR Quadrant -->
      <div class="charts-stack">
        <div class="chart-panel">
          <div class="chart-panel-title" id="pacePanelTitle">📈 同類課表：配速 vs 平均心率演進</div>
          <div class="chart-panel-sub">藍線越往上＝配速越快｜紅線越往下＝心率越省力（兩條線「上藍下紅」拉開代表進步！）</div>
          <div class="chart-wrap">
            <canvas id="paceChart"></canvas>
          </div>
          <div class="chart-legend-strip">
            <span class="legend-item"><span class="legend-dot" style="background:#38bdf8"></span>平均配速 (min/km，越上越快)</span>
            <span class="legend-item"><span class="legend-dot" style="background:#f43f5e"></span>平均心率 (bpm，越下越省力)</span>
            <span class="legend-item"><span class="legend-dot" style="background:rgba(56,189,248,0.28)"></span>距離 (km)</span>
          </div>
        </div>

        <div class="chart-panel">
          <div class="chart-panel-title" id="scatterPanelTitle">🎯 配速 × 心率散點對比（越往左上角越強！）</div>
          <div class="chart-panel-sub">橫軸＝平均心率（越左越低）｜縱軸＝平均配速（越上越快）｜亮色點為最近期紀錄</div>
          <div class="chart-wrap">
            <canvas id="scatterChart"></canvas>
          </div>
          <div class="chart-legend-strip">
            <span class="legend-item"><span class="legend-dot" style="background:#4ade80"></span>最新紀錄（2027/1）</span>
            <span class="legend-item"><span class="legend-dot" style="background:#38bdf8"></span>近期紀錄（2026/12）</span>
            <span class="legend-item"><span class="legend-dot" style="background:#94a3b8"></span>早期紀錄（2026/4–11）</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Running Personal Bests -->
    <section class="card">
      <div class="card-header">
        <div>
          <div class="card-title">🏆 路跑個人最佳與突破紀錄</div>
          <div class="card-desc">持續刷新中（已納入 1/1/2027 高效 Tempo 紀錄）</div>
        </div>
      </div>
      <div class="pb-grid">
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-hr)">⚡ 最快速度間歇（≥ 2 km）</div>
          <div class="pb-val">4:04 <span style="font-size:14px;font-weight:600">/km</span></div>
          <div class="pb-meta">18/11/2026 · 2.04 km · 步頻 182 spm（23/12 另跑 4.01 km @ 4:08/km）</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-green)">💎 最佳結構化 Tempo</div>
          <div class="pb-val">5:02 <span style="font-size:14px;font-weight:600">/km (4.05 km)</span></div>
          <div class="pb-meta">1/1/2027 · 步頻 179 spm · 步幅 1.11 m（錶記 149 bpm，冷天實感約 Z3–Z4）</div>
        </div>
        <div class="pb-card" style="border-color:rgba(250,204,21,0.45); background:linear-gradient(155deg, rgba(250,204,21,0.10), var(--bg-subtle) 65%);">
          <div class="pb-tag" style="color:var(--accent-gold)">🏅 10K 賽事 PB（依均速推算）</div>
          <div class="pb-val" style="color:var(--accent-gold)">54:28 <span style="font-size:13px;font-weight:600;color:var(--text-muted)">(9.82k 53:29)</span></div>
          <div class="pb-meta">27/12/2026 賽事 · 均速 5:27/km · 平均心率 158 bpm · 步頻 173 spm</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-trail)">⛰️ 單次最高路跑爬升</div>
          <div class="pb-val">283 <span style="font-size:14px;font-weight:600">m</span></div>
          <div class="pb-meta">9/11/2026 · 6.02 km 爬坡跑 · 41:10 · 150 bpm</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-row)">👟 最高平均步頻</div>
          <div class="pb-val">182 <span style="font-size:14px;font-weight:600">spm</span></div>
          <div class="pb-meta">18/11/2026（1/1 Tempo 亦達 179 spm，跑步經濟性優秀）</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-hr)">❤️ Garmin HRR% 心率設定</div>
          <div class="pb-val">54 / 188 <span style="font-size:14px;font-weight:600">bpm</span></div>
          <div class="pb-meta">靜止心率 54 · 最大心率 188（Z2: 134–148｜Z4: 161–175）</div>
        </div>
      </div>
    </section>

    <!-- Running Calendar Heatmap -->
    <section class="card">
      <div class="card-header">
        <div>
          <div class="card-title">🗓️ 路跑足跡熱力圖（2026/04 – 2027/01）</div>
          <div class="card-desc">只顯示路跑紀錄，顏色深淺代表當日總跑量，滑鼠移上可檢視詳情</div>
        </div>
      </div>
      <div class="heatmap-outer">
        <div class="heatmap-months" id="hmMonths"></div>
        <div class="heatmap-body">
          <div class="heatmap-days">
            <span>一</span><span></span><span>三</span><span></span><span>五</span><span></span><span>日</span>
          </div>
          <div class="heatmap-grid" id="hmGrid"></div>
        </div>
      </div>
      <div class="hm-legend">
        <span class="legend-item"><span class="legend-dot" style="background: var(--bg-subtle)"></span>休息日</span>
        <span class="legend-item"><span class="legend-dot" style="background: rgba(56,189,248,0.35)"></span>&lt; 4 km</span>
        <span class="legend-item"><span class="legend-dot" style="background: rgba(56,189,248,0.68)"></span>4 – 7 km</span>
        <span class="legend-item"><span class="legend-dot" style="background: #38bdf8"></span>7 – 10 km</span>
        <span class="legend-item"><span class="legend-dot" style="background: #2dd4bf"></span>≥ 10 km</span>
      </div>
    </section>

    <!-- Interactive Running Log Table -->
    <section class="card" id="log">
      <div class="card-header">
        <div>
          <div class="card-title">📋 路跑訓練明細（預設顯示 37 筆路跑）</div>
          <div class="card-desc">依配速自動標記課表類型（間歇 / 節奏 / 穩態 / 輕鬆），亦支援切換查看歷史跨項運動</div>
        </div>
      </div>
      <div class="table-controls">
        <select class="select" id="filterScope" onchange="renderTable()">
          <option value="RUN_MAIN">🎯 僅路跑主課表（≥ 2 km）</option>
          <option value="RUN_ALL" selected>🏃 全部路跑（37 筆）</option>
          <option value="ALL_SPORTS">📦 全部歷史運動（含划船/越野/行山 · 65 筆）</option>
        </select>
        <select class="select" id="filterMonth" onchange="renderTable()">
          <option value="ALL">全部月份</option>
          <option value="2027-01">2027 年 1 月（最新）</option>
          <option value="2026-12">2026 年 12 月</option>
          <option value="2026-11">2026 年 11 月</option>
          <option value="2026-10">2026 年 10 月</option>
          <option value="2026-06">2026 年 6 月</option>
          <option value="2026-05">2026 年 5 月</option>
          <option value="2026-04">2026 年 4 月</option>
          <option value="2026-03">2026 年 3 月</option>
        </select>
        <input class="input" type="text" id="searchBox" placeholder="搜尋日期 (如 1/1、27/12) 或備註..." oninput="renderTable()" />
        <span id="tableCount" style="font-size:12.5px; color:var(--text-muted); margin-left:auto;"></span>
      </div>
      <div class="table-scroll">
        <table class="data-table">
          <thead>
            <tr>
              <th onclick="sortTable('date')">日期時間 ↕</th>
              <th>課表強度</th>
              <th onclick="sortTable('dist_km')">距離 (km) ↕</th>
              <th onclick="sortTable('duration_sec')">時長 ↕</th>
              <th onclick="sortTable('pace_sec')">配速 ↕</th>
              <th onclick="sortTable('avg_hr')">平均/最高心率 ↕</th>
              <th>心率區間</th>
              <th onclick="sortTable('cadence')">步頻 ↕</th>
              <th>備註</th>
            </tr>
          </thead>
          <tbody id="tableBody"></tbody>
        </table>
      </div>
    </section>

    <footer>
      Updated on 1/1/2027 · Personal 10K Running Training Hub · 祝 2027 上半年順利 SUB 50！
    </footer>
  </div>

  <script>
    const RAW_DATA = __DATA_JSON__.map(r => {
      // Aerobic efficiency index = speed (m/min) / avg_hr
      let eff = null;
      if (r.type === "Running" && r.pace_sec && r.avg_hr) {
        const speedMPerMin = 1000 / (r.pace_sec / 60);
        eff = +(speedMPerMin / r.avg_hr).toFixed(2);
      }
      return { ...r, eff };
    });

    const RUN_DATA = RAW_DATA.filter(r => r.type === "Running");

    function fmtDM(isoDateTime, includeYear = false, includeTime = false) {
      const [ymd, hm] = isoDateTime.split(" ");
      const [y, m, d] = ymd.split("-").map(Number);
      let out = includeYear ? `${d}/${m}/${y}` : `${d}/${m}`;
      if (includeTime && hm) out += ` ${hm}`;
      return out;
    }

    function fmtDuration(sec) {
      const s = Math.round(sec);
      const h = Math.floor(s / 3600);
      const m = Math.floor((s % 3600) / 60);
      const rem = s % 60;
      if (h > 0) return `${h}:${String(m).padStart(2,'0')}:${String(rem).padStart(2,'0')}`;
      return `${m}:${String(rem).padStart(2,'0')}`;
    }

    function fmtPace(sec, type = "Running") {
      if (!sec) return "--";
      const m = Math.floor(sec / 60);
      const s = Math.round(sec % 60);
      const unit = type === "Rowing" ? "/500m" : "/km";
      return `${m}:${String(s).padStart(2,'0')}${unit}`;
    }

    function classifyRun(r) {
      if (r.type !== "Running") return { label: r.type, cls: "badge-other", color: "#a78bfa" };
      if (!r.pace_sec) return { label: "路跑", cls: "badge-steady", color: "#38bdf8" };
      if (r.pace_sec < 285) return { label: "間歇速度", cls: "badge-interval", color: "#f43f5e" };
      if (r.pace_sec <= 335) return { label: "節奏 Tempo", cls: "badge-tempo", color: "#fb923c" };
      if (r.pace_sec <= 390) return { label: "穩態有氧", cls: "badge-steady", color: "#38bdf8" };
      return { label: "輕鬆 Easy", cls: "badge-easy", color: "#4ade80" };
    }

    // --- 0. Running KPIs ---
    function buildRunningKpis() {
      const days = new Set(RUN_DATA.map(r => r.date.slice(0, 10))).size;
      const totalDist = RUN_DATA.reduce((a, b) => a + b.dist_km, 0);
      const totalHr = RUN_DATA.reduce((a, b) => a + b.duration_sec, 0) / 3600;
      const mainRuns = RUN_DATA.filter(r => r.dist_km >= 2.0);
      const hrs = RUN_DATA.filter(r => r.avg_hr).map(r => r.avg_hr);
      const avgHr = hrs.reduce((a, b) => a + b, 0) / hrs.length;
      const cads = RUN_DATA.filter(r => r.cadence).map(r => r.cadence);
      const avgCad = cads.reduce((a, b) => a + b, 0) / cads.length;
      const longest = RUN_DATA.reduce((a, b) => b.dist_km > a.dist_km ? b : a, RUN_DATA[0]);
      const fastestMain = mainRuns.filter(r => r.pace_sec).reduce((a, b) => b.pace_sec < a.pace_sec ? b : a);

      document.getElementById("runningKpis").innerHTML = `
        <div class="kpi-card" style="--kpi-color: var(--accent-run)">
          <div class="kpi-label">累計路跑距離 <span>📍</span></div>
          <div class="kpi-value">${totalDist.toFixed(1)}<span class="kpi-unit">km</span></div>
          <div class="kpi-sub">${RUN_DATA.length} 次路跑 · ${days} 個跑步日（主課表 ${mainRuns.length} 次）</div>
        </div>
        <div class="kpi-card" style="--kpi-color: var(--accent-row)">
          <div class="kpi-label">累計路跑時長 <span>⏱️</span></div>
          <div class="kpi-value">${totalHr.toFixed(1)}<span class="kpi-unit">小時</span></div>
          <div class="kpi-sub">合計 ${Math.round(totalHr * 60)} 分鐘 · 累計爬升 ${RUN_DATA.reduce((a,b)=>a+(b.ascent_m||0),0).toLocaleString()} m</div>
        </div>
        <div class="kpi-card" style="--kpi-color: var(--accent-hr)">
          <div class="kpi-label">平均心率 / 步頻 <span>💓</span></div>
          <div class="kpi-value">${Math.round(avgHr)}<span class="kpi-unit">bpm</span></div>
          <div class="kpi-sub">平均步頻 ${Math.round(avgCad)} spm · 1/1 Tempo 達 179 spm</div>
        </div>
        <div class="kpi-card" style="--kpi-color: var(--accent-gold)">
          <div class="kpi-label">10K 賽事 PB（推算） <span>🏅</span></div>
          <div class="kpi-value">54:28<span class="kpi-unit">/10K</span></div>
          <div class="kpi-sub">27/12 賽事 9.82 km 實測 53:29（5:27/km）</div>
        </div>
        <div class="kpi-card" style="--kpi-color: var(--accent-green)">
          <div class="kpi-label">最快主課配速 <span>⚡</span></div>
          <div class="kpi-value">${fmtPace(fastestMain.pace_sec).replace('/km','')}<span class="kpi-unit">/km</span></div>
          <div class="kpi-sub">${fmtDM(fastestMain.date, true)} · ${fastestMain.dist_km.toFixed(2)} km（23/12 4k @ 4:08）</div>
        </div>
        <div class="kpi-card" style="--kpi-color: var(--accent-green)">
          <div class="kpi-label">Garmin HRR% 基準 <span>⌚</span></div>
          <div class="kpi-value">54 / 188<span class="kpi-unit">bpm</span></div>
          <div class="kpi-sub">Z2: 134–148 ｜ Z3: 148–161 ｜ Z4: 161–175</div>
        </div>
      `;
    }

    // --- 1. 8-Week SUB 50 Training Plan (400 / 800 / 1000m Intervals only) ---
    const DIST_OPTIONS = {
      easy: [
        { label: "4.0 km", km: 4.0 },
        { label: "4.5 km", km: 4.5 },
        { label: "5.0 km", km: 5.0 },
        { label: "5.5 km", km: 5.5 },
        { label: "6.0 km", km: 6.0 },
        { label: "6.5 km", km: 6.5 },
        { label: "7.0 km", km: 7.0 },
        { label: "7.5 km", km: 7.5 },
        { label: "8.0 km", km: 8.0 }
      ],
      tempo: [
        { label: "Tempo 3.5k（總 5.5 km）", km: 5.5 },
        { label: "Tempo 4.0k（總 6.0 km）", km: 6.0 },
        { label: "Tempo 4.05k（實測 6.3 km）", km: 6.3 },
        { label: "Tempo 4.0k（總 7.0 km）", km: 7.0 },
        { label: "Tempo 4.5k（總 7.0 km）", km: 7.0 },
        { label: "Tempo 5.0k（總 8.0 km）", km: 8.0 },
        { label: "Tempo 5.5k（總 8.0 km）", km: 8.0 },
        { label: "Tempo 6.0k（總 9.5 km）", km: 9.5 },
        { label: "Tempo 7.0k（總 10.0 km）", km: 10.0 }
      ],
      interval: [
        { label: "3×400m 喚醒（總 4.5 km）", km: 4.5 },
        { label: "4×400m（總 5.0 km）", km: 5.0 },
        { label: "5×400m（總 5.5 km）", km: 5.5 },
        { label: "6×400m（總 6.0 km）", km: 6.0 },
        { label: "8×400m（總 6.5 km）", km: 6.5 },
        { label: "4×800m（總 6.0 km）", km: 6.0 },
        { label: "5×800m（總 7.0 km）", km: 7.0 },
        { label: "4×1000m（總 7.0 km）", km: 7.0 },
        { label: "5×1000m（總 8.0 km）", km: 8.0 },
        { label: "6×1000m（總 8.5 km）", km: 8.5 }
      ],
      lsd: [
        { label: "LSD 8.0 km", km: 8.0 },
        { label: "LSD 10.0 km", km: 10.0 },
        { label: "LSD 11.0 km", km: 11.0 },
        { label: "LSD 12.0 km", km: 12.0 },
        { label: "LSD 13.0 km", km: 13.0 },
        { label: "LSD 14.0 km", km: 14.0 },
        { label: "LSD 15.0 km", km: 15.0 },
        { label: "LSD 16.0 km", km: 16.0 }
      ],
      race: [
        { label: "10K 實戰（含熱身緩和 13.0 km）", km: 13.0 },
        { label: "10K 實戰（含熱身 12.0 km）", km: 12.0 },
        { label: "10K 實戰（淨 10.0 km）", km: 10.0 }
      ]
    };

    const JAN_PLAN = [
      {
        week: "W1",
        title: "Week 1（28/12 – 3/1）建立基準週",
        focus: "本週已順利完成 Easy、Interval、Tempo 三課，星期日 3/1 以 Zone 2 完成 10K LSD 收官",
        items: [
          { id: "w1-1229", date: "29/12 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 1, workout: "輕鬆跑（Z1–Z2 有氧打底）", target: "實測 7:09–7:56/km · HR 124–132 bpm（已完成！）" },
          { id: "w1-1230", date: "30/12 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 3, workout: "熱身 0.98k ＋ 間歇主課表 5.06k（移動時間 22:34）", target: "實測最高速 29.4 km/h（已完成！）" },
          { id: "w1-0101", date: "1/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 2, workout: "熱身 1.27k ＋ Tempo 主課表 ＋ 緩和 1.01k", target: "實測 5:02/km · 錶記 149 bpm（冷天實感 Z3–Z4 · 已完成！）" },
          { id: "w1-0103", date: "3/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 1, workout: "Zone 2 有氧長距離（平路為主，搭配講話測試）", target: "Z2: 134–148 bpm · 6:45–7:20/km" }
        ]
      },
      {
        week: "W2",
        title: "Week 2（4/1 – 10/1）穩步加量週（+12%）",
        focus: "400m 間歇拉至 8 趟建立速度肌耐力；Tempo 推進至 4.5 km、LSD 增至 11 km",
        items: [
          { id: "w2-0105", date: "5/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 3, workout: "輕鬆恢復跑（純 Z2，放鬆雙腿）", target: "Z2: 134–148 bpm · 6:45–7:25/km" },
          { id: "w2-0106", date: "6/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 4, workout: "熱身 1.5k ＋ 8×400m（組間慢跑/走 200m）＋ 緩和 1k", target: "4:15–4:25/km · Z4–Z5（165–182 bpm · 配速為主）" },
          { id: "w2-0108", date: "8/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 4, workout: "熱身 1.5k ＋ Tempo 4.5 km ＋ 緩和 1k", target: "4:58–5:05/km · Z3上緣–Z4（155–170 bpm）" },
          { id: "w2-0110", date: "10/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 2, workout: "Zone 2 有氧長距離（維持穩定節奏）", target: "Z2: 134–148 bpm · 6:40–7:15/km" }
        ]
      },
      {
        week: "W3",
        title: "Week 3（11/1 – 17/1）有氧推進週（+12%）",
        focus: "間歇升級為 5×800m 強化 VO2max；Tempo 達 5.0 km（半程 SUB 50 配速感）",
        items: [
          { id: "w3-0112", date: "12/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 5, workout: "輕鬆跑 ＋ 4×80m 輕鬆加速跑（Strides）", target: "Z2: 134–148 bpm · 6:40–7:15/km" },
          { id: "w3-0113", date: "13/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 6, workout: "熱身 1.5k ＋ 5×800m（組間慢跑 400m / 2分半）＋ 緩和 1.5k", target: "4:35–4:45/km · Z4上緣–Z5（170–182 bpm）" },
          { id: "w3-0115", date: "15/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 5, workout: "熱身 1.5k ＋ Tempo 5.0 km ＋ 緩和 1.5k", target: "4:58–5:02/km · Z4（161–172 bpm）" },
          { id: "w3-0117", date: "17/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 3, workout: "Zone 2 長距離推進（建議補水）", target: "Z2: 134–148 bpm · 6:40–7:15/km" }
        ]
      },
      {
        week: "W4",
        title: "Week 4（18/1 – 24/1）減量恢復週 Deload（防傷關鍵！）",
        focus: "絕不能省略！同步降量與降強度，讓肌肉與肌腱修復，把前 3 週訓練轉化為真實體能",
        items: [
          { id: "w4-0119", date: "19/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 2, workout: "輕鬆恢復跑（嚴守低心率，完全放鬆）", target: "Z1–Z2下緣: 125–140 bpm · 6:50–7:30/km" },
          { id: "w4-0120", date: "20/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 2, workout: "輕快維持跑：熱身 1.5k ＋ 5×400m（休 200m）＋ 緩和 1.5k", target: "4:20–4:30/km · Z4（保持輕快不力竭）" },
          { id: "w4-0122", date: "22/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 1, workout: "熱身 1k ＋ 輕 Tempo 4.0 km ＋ 緩和 1k", target: "5:00–5:05/km · Z3上緣–Z4（155–166 bpm）" },
          { id: "w4-0124", date: "24/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 1, workout: "減量版 Zone 2 有氧長距離", target: "Z2: 134–146 bpm · 6:45–7:20/km" }
        ]
      },
      {
        week: "W5",
        title: "Week 5（25/1 – 31/1）專項強化週",
        focus: "正式進入 1000m 專項間歇（5×1000m @ 4:45/km）＋ Tempo 5.5 km；若腿緊可微調 Easy 距離",
        items: [
          { id: "w5-0126", date: "26/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 6, workout: "有氧輕鬆跑（如感到疲勞可用右側選單縮至 5.5–6 km）", target: "Z2: 134–148 bpm · 6:40–7:15/km" },
          { id: "w5-0127", date: "27/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 8, workout: "熱身 1.5k ＋ 5×1000m（組間慢跑/走 2.5–3 分）＋ 緩和 1.5k", target: "4:45/km · Z4上緣–Z5（170–182 bpm）" },
          { id: "w5-0129", date: "29/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 6, workout: "熱身 1.5k ＋ Tempo 5.5 km ＋ 緩和 1k", target: "5:00/km · Z4（161–173 bpm）" },
          { id: "w5-0131", date: "31/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 4, workout: "Zone 2 長距離耐力跑（13 km）", target: "Z2: 134–148 bpm · 6:40–7:15/km" }
        ]
      },
      {
        week: "W6",
        title: "Week 6（1/2 – 7/2）巔峰週 Peak Week",
        focus: "全週期最高負荷！6×1000m ＋ 6 km 目標配速模擬跑 ＋ 14 km LSD（完訓即具備 SUB 50 實力）",
        items: [
          { id: "w6-0202", date: "2/2 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 7, workout: "有氧輕鬆跑（若疲勞可優先縮減本課至 5.5–6 km 保主課）", target: "Z2: 134–148 bpm · 6:40–7:15/km" },
          { id: "w6-0203", date: "3/2 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 9, workout: "熱身 1.5k ＋ 6×1000m（組間休 2.5–3 分）＋ 緩和 1k", target: "4:45/km · Z4上緣–Z5（170–183 bpm）" },
          { id: "w6-0205", date: "5/2 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 7, workout: "熱身 2k ＋ Tempo 6.0 km（或 2×3 km 模擬跑）＋ 緩和 1.5k", target: "5:00/km · Z4（161–174 bpm）" },
          { id: "w6-0207", date: "7/2 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 5, workout: "全週期最長 LSD（14 km，末 2 km 可自然微加速）", target: "前 12k 守 Z2（134–148 bpm）" }
        ]
      },
      {
        week: "W7",
        title: "Week 7（8/2 – 14/2）賽前減量 Taper 1（-20%）",
        focus: "開始減量釋放疲勞，4×1000m 保持速度神經敏銳度，切忌貪快或加量",
        items: [
          { id: "w7-0209", date: "9/2 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 5, workout: "輕鬆恢復跑（感受雙腿開始變輕盈）", target: "Z2: 134–146 bpm · 6:40–7:15/km" },
          { id: "w7-0210", date: "10/2 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 7, workout: "熱身 1.5k ＋ 4×1000m（維持速度感，不拼極限）＋ 緩和 1.5k", target: "4:45/km · Z4（165–176 bpm · 留餘力）" },
          { id: "w7-0212", date: "12/2 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 3, workout: "熱身 1.5k ＋ Tempo 4.0 km ＋ 緩和 1.5k", target: "5:00/km · Z3上緣–Z4（155–168 bpm）" },
          { id: "w7-0214", date: "14/2 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 2, workout: "減量版 Zone 2 有氧長距離", target: "Z2: 134–146 bpm · 6:40–7:15/km" }
        ]
      },
      {
        week: "W8",
        title: "Week 8（15/2 – 21/2）比賽／驗收週 Race Week 🏆",
        focus: "週五、週六完全休息儲備肝醣與能量，星期日 21/2 迎戰 10K SUB 50！",
        items: [
          { id: "w8-0216", date: "16/2 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 2, workout: "賽前輕鬆跑（保持血液循環，勿操勞）", target: "Z1–Z2: 128–142 bpm · 6:45–7:20/km" },
          { id: "w8-0218", date: "18/2 (四)", type: "喚醒跑", pill: "pill-interval", optKey: "interval", defaultIdx: 0, workout: "賽前喚醒跑：熱身 2k ＋ 3×400m @ 5:00/km 找感覺 ＋ 緩和 1.3k（週五六全休）", target: "主課 5:00/km · 輕快收工" },
          { id: "w8-0221", date: "21/2 (日)", type: "🏆 10K 目標日", pill: "pill-test", optKey: "race", defaultIdx: 0, workout: "🏆 10K SUB 50 實戰日（熱身 2k ＋ 10K 全力穩配 ＋ 緩和 1k）", target: "前 5k Z3–Z4（155–165）→ 後 5k Z4（165–175）→ 破 50:00！" }
        ]
      }
    ];

    let currentPlanFilter = "ALL";
    const STORAGE_KEY = "sub50_8w_plan_checks_v1";
    const DIST_STORAGE_KEY = "sub50_8w_plan_dists_v1";

    function loadPlanChecks() {
      const defaults = { "w1-1229": true, "w1-1230": true, "w1-0101": true };
      try {
        return Object.assign({}, defaults, JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}"));
      } catch { return defaults; }
    }
    function savePlanChecks(obj) { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(obj)); } catch {} }
    function loadPlanDists() { try { return JSON.parse(localStorage.getItem(DIST_STORAGE_KEY) || "{}"); } catch { return {}; } }
    function savePlanDists(obj) { try { localStorage.setItem(DIST_STORAGE_KEY, JSON.stringify(obj)); } catch {} }

    function getSelectedIdx(item, dists) {
      const opts = DIST_OPTIONS[item.optKey];
      const idx = item.id in dists ? Number(dists[item.id]) : item.defaultIdx;
      return (idx >= 0 && idx < opts.length) ? idx : item.defaultIdx;
    }

    function changePlanDist(id, idx) {
      const dists = loadPlanDists();
      dists[id] = Number(idx);
      savePlanDists(dists);
      renderJanPlan();
    }
    function resetPlanDistances() {
      try { localStorage.removeItem(DIST_STORAGE_KEY); } catch {}
      renderJanPlan();
    }
    function togglePlanItem(id) {
      const checks = loadPlanChecks();
      checks[id] = !checks[id];
      savePlanChecks(checks);
      renderJanPlan();
    }
    function filterPlan(week, btnEl) {
      currentPlanFilter = week;
      if (btnEl) {
        btnEl.parentElement.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        btnEl.classList.add("active");
      }
      renderJanPlan();
    }

    function renderJanPlan() {
      const checks = loadPlanChecks();
      const dists = loadPlanDists();

      let totalItems = 0, doneItems = 0, totalPlannedKm = 0, totalDoneKm = 0;
      JAN_PLAN.forEach(w => w.items.forEach(it => {
        const km = DIST_OPTIONS[it.optKey][getSelectedIdx(it, dists)].km;
        totalItems++;
        totalPlannedKm += km;
        if (checks[it.id]) { doneItems++; totalDoneKm += km; }
      }));

      const pct = Math.round((doneItems / totalItems) * 100);
      document.getElementById("planProgressText").textContent = `8 週課表進度：已完成 ${doneItems} / ${totalItems} 課（${pct}%）`;
      document.getElementById("planBarFill").style.width = `${pct}%`;
      document.getElementById("planTotalKmText").textContent = `計畫總跑量：${totalPlannedKm.toFixed(1)} km ｜ 已完成：${totalDoneKm.toFixed(1)} km`;

      const weeksToShow = currentPlanFilter === "ALL" ? JAN_PLAN : JAN_PLAN.filter(w => w.week === currentPlanFilter);
      document.getElementById("janPlanContainer").innerHTML = weeksToShow.map(w => {
        let weekKm = 0, weekDoneKm = 0, weekDoneCnt = 0;
        const rowsHtml = w.items.map(it => {
          const isDone = !!checks[it.id];
          const opts = DIST_OPTIONS[it.optKey];
          const selIdx = getSelectedIdx(it, dists);
          const km = opts[selIdx].km;
          weekKm += km;
          if (isDone) { weekDoneKm += km; weekDoneCnt++; }
          const optionsHtml = opts.map((o, idx) => `<option value="${idx}" ${idx === selIdx ? "selected" : ""}>${o.label}</option>`).join("");
          return `
            <div class="plan-row ${isDone ? "completed" : ""}">
              <div><input type="checkbox" class="plan-check" ${isDone ? "checked" : ""} onchange="togglePlanItem('${it.id}')" /></div>
              <div style="font-weight:700;">${it.date}</div>
              <div><span class="type-pill ${it.pill}">${it.type}</span></div>
              <div class="plan-workout">${it.workout}</div>
              <div style="color:var(--text-muted);font-size:12.5px;">${it.target}</div>
              <div><select class="dist-select" onchange="changePlanDist('${it.id}', this.value)">${optionsHtml}</select></div>
            </div>
          `;
        }).join("");

        return `
          <div class="week-block">
            <div class="week-header">
              <div class="week-title">${w.title}</div>
              <div class="week-meta">${w.focus}</div>
            </div>
            ${rowsHtml}
            <div class="week-subtotal">
              <div>📊 <strong>本週跑量小計：${weekKm.toFixed(1)} km</strong></div>
              <div>已完成：<span class="done-km">${weekDoneKm.toFixed(1)} km</span>（${weekDoneCnt} / ${w.items.length} 課）</div>
            </div>
          </div>
        `;
      }).join("");
    }

    // --- 2. Running Progress Center (Same-Type Pace vs HR Comparison) ---
    let currentRunFilter = "tempo";
    let paceChartInst = null;
    let scatterChartInst = null;

    function getHrZone(hr) {
      if (!hr) return "--";
      if (hr < 134) return "Z1";
      if (hr < 148) return "Z2";
      if (hr < 161) return "Z3";
      if (hr < 175) return "Z4";
      return "Z5";
    }

    function getThemeColors() {
      const isLight = document.documentElement.getAttribute("data-theme") === "light";
      return {
        text: isLight ? "#475569" : "#94a3b8",
        grid: isLight ? "rgba(15,23,42,0.08)" : "rgba(148,163,184,0.12)"
      };
    }

    function buildStageComparison() {
      const stages = [
        { ym: "2026-10", title: "2026 年 10 月 · 重啟期" },
        { ym: "2026-11", title: "2026 年 11 月 · 累積期" },
        { ym: "2026-12", title: "2026 年 12 月 · 突破期" },
        { ym: "2027-01", title: "2027 年 1 月 · SUB 50 衝刺", latest: true }
      ];
      document.getElementById("stageComparison").innerHTML = stages.map(st => {
        const allM = RUN_DATA.filter(r => r.ym === st.ym);
        const mainM = allM.filter(r => r.dist_km >= 2.0 && r.pace_sec);
        const totalKm = allM.reduce((a, b) => a + b.dist_km, 0);
        const avgPace = mainM.length ? mainM.reduce((a, b) => a + b.pace_sec, 0) / mainM.length : null;
        const hrs = mainM.filter(r => r.avg_hr).map(r => r.avg_hr);
        const avgHr = hrs.length ? hrs.reduce((a, b) => a + b, 0) / hrs.length : null;
        const cads = mainM.filter(r => r.cadence).map(r => r.cadence);
        const avgCad = cads.length ? cads.reduce((a, b) => a + b, 0) / cads.length : null;
        const maxDist = mainM.length ? Math.max(...mainM.map(r => r.dist_km)) : 0;

        return `
          <div class="stage-card ${st.latest ? "latest" : ""}">
            <div class="stage-month">
              <span>${st.title}</span>
              <span>${allM.length} 次</span>
            </div>
            <div class="stage-main">${totalKm.toFixed(1)} <span style="font-size:13px;font-weight:600;color:var(--text-muted)">km</span></div>
            <div class="stage-metrics">
              • 主課均速：<strong>${avgPace ? fmtPace(avgPace) : "--"}</strong><br/>
              • 平均心率：<strong>${avgHr ? Math.round(avgHr) + " bpm (" + getHrZone(avgHr) + ")" : "--"}</strong><br/>
              • 步頻 / 最長：<strong>${avgCad ? Math.round(avgCad) + " spm" : "--"}</strong> / <strong>${maxDist.toFixed(2)} km</strong>
            </div>
          </div>
        `;
      }).join("");
    }

    function setRunFilter(mode, btnEl) {
      currentRunFilter = mode;
      if (btnEl) {
        btnEl.parentElement.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        btnEl.classList.add("active");
      }
      buildRunningCharts();
    }

    function getFilteredRuns() {
      const valid = RUN_DATA.filter(r => r.pace_sec && r.dist_km >= 2.0);
      if (currentRunFilter === "tempo") return valid.filter(r => r.pace_sec >= 285 && r.pace_sec <= 345);
      if (currentRunFilter === "easy") return valid.filter(r => r.pace_sec > 345);
      if (currentRunFilter === "interval") return valid.filter(r => r.pace_sec < 285);
      return valid;
    }

    function buildRunningCharts() {
      const runs = getFilteredRuns();
      const titleMap = {
        tempo: "🟠 Tempo / 比賽課表（4:45–5:45/km）",
        easy: "🟢 Easy / 有氧慢跑（≥ 5:45/km）",
        interval: "🔴 Interval / 間歇速度（< 4:45/km）",
        main: "🎯 全部主課表（≥ 2 km）"
      };
      document.getElementById("pacePanelTitle").textContent = `📈 ${titleMap[currentRunFilter]}：配速 vs 心率演進（共 ${runs.length} 次）`;
      document.getElementById("scatterPanelTitle").textContent = `🎯 ${titleMap[currentRunFilter]}：配速 × 心率對比（越往左上越強！）`;

      const labels = runs.map(r => `${fmtDM(r.date)} (${r.dist_km.toFixed(1)}k)`);
      const pacesMin = runs.map(r => +(r.pace_sec / 60).toFixed(2));
      const hrs = runs.map(r => r.avg_hr);
      const tc = getThemeColors();

      // Dynamic Y bounds for clarity per category
      let pMin = 3.8, pMax = 8.8;
      if (currentRunFilter === "tempo") { pMin = 4.6; pMax = 6.0; }
      else if (currentRunFilter === "easy") { pMin = 5.5; pMax = 10.6; }
      else if (currentRunFilter === "interval") { pMin = 3.8; pMax = 4.8; }

      const goalLinesPlugin = {
        id: "goalLines",
        afterDatasetsDraw(chart) {
          const { ctx, chartArea: { left, right }, scales: { yPace } } = chart;
          if (!yPace) return;
          const drawLine = (val, color, text) => {
            const y = yPace.getPixelForValue(val);
            if (y < chart.chartArea.top || y > chart.chartArea.bottom) return;
            ctx.save();
            ctx.beginPath();
            ctx.setLineDash([6, 4]);
            ctx.strokeStyle = color;
            ctx.lineWidth = 1.4;
            ctx.moveTo(left, y);
            ctx.lineTo(right, y);
            ctx.stroke();
            ctx.fillStyle = color;
            ctx.font = "700 11px sans-serif";
            ctx.fillText(text, left + 6, y - 5);
            ctx.restore();
          };
          drawLine(5.0, "#38bdf8", "SUB 50 目標配速 (5:00/km)");
          drawLine(4.5, "rgba(251, 146, 60, 0.85)", "SUB 45 目標配速 (4:30/km)");
        }
      };

      if (paceChartInst) paceChartInst.destroy();
      paceChartInst = new Chart(document.getElementById("paceChart"), {
        type: "line",
        data: {
          labels,
          datasets: [
            {
              label: "平均配速",
              data: pacesMin,
              borderColor: "#38bdf8",
              backgroundColor: "rgba(56, 189, 248, 0.14)",
              borderWidth: 2.8,
              tension: 0.22,
              pointRadius: runs.map(r => r.date.startsWith("2027") ? 7.5 : 5.5),
              pointBackgroundColor: runs.map(r => r.date.startsWith("2027") ? "#4ade80" : "#38bdf8"),
              pointBorderColor: "#0b1120",
              pointBorderWidth: 1.5,
              yAxisID: "yPace"
            },
            {
              label: "平均心率 (bpm)",
              data: hrs,
              borderColor: "#f43f5e",
              borderDash: [5, 4],
              borderWidth: 2.2,
              tension: 0.22,
              pointRadius: 4.5,
              pointBackgroundColor: "#f43f5e",
              spanGaps: true,
              yAxisID: "yHR"
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: { mode: "index", intersect: false },
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                title: items => {
                  const r = runs[items[0].dataIndex];
                  return `${fmtDM(r.date, true)} · ${r.dist_km.toFixed(2)} km（${fmtDuration(r.duration_sec)}）`;
                },
                label: ctx => {
                  const r = runs[ctx.dataIndex];
                  if (ctx.datasetIndex === 0) return ` 配速：${fmtPace(r.pace_sec)}${r.cadence ? ` · 步頻 ${r.cadence} spm` : ""}`;
                  return r.avg_hr ? ` 心率：${r.avg_hr} bpm（Garmin ${getHrZone(r.avg_hr)}｜最高 ${r.max_hr || "--"}）` : " 心率：無紀錄";
                }
              }
            }
          },
          scales: {
            x: { ticks: { color: tc.text, maxRotation: 38 }, grid: { display: false } },
            yPace: {
              type: "linear",
              position: "left",
              reverse: true,
              min: pMin,
              max: pMax,
              ticks: {
                color: "#38bdf8",
                callback: v => `${Math.floor(v)}:${String(Math.round((v % 1)*60)).padStart(2,'0')}`
              },
              grid: { color: tc.grid },
              title: { display: true, text: "配速 (越上方越快)", color: "#38bdf8" }
            },
            yHR: {
              type: "linear",
              position: "right",
              min: 115,
              max: 185,
              ticks: { color: "#f43f5e" },
              grid: { display: false },
              title: { display: true, text: "平均心率 (bpm)", color: "#f43f5e" }
            }
          }
        },
        plugins: [goalLinesPlugin]
      });

      // Chart 2: Intuitive Pace vs HR Scatter (Top-Left = Faster Pace + Lower HR = Stronger!)
      const hrRuns = runs.filter(r => r.avg_hr);
      const scatterPts = hrRuns.map(r => ({
        x: r.avg_hr,
        y: +(r.pace_sec / 60).toFixed(2),
        rObj: r
      }));
      const ptColors = hrRuns.map(r => {
        if (r.date.startsWith("2027")) return "#4ade80";
        if (r.ym === "2026-12") return "#38bdf8";
        return "#94a3b8";
      });

      const scatterLabelsPlugin = {
        id: "scatterLabels",
        afterDatasetsDraw(chart) {
          const { ctx, chartArea: { top, bottom, left, right }, scales: { x, y } } = chart;
          // Draw Z2=148 and Z4=161 vertical lines
          const drawVLine = (val, color, label) => {
            const px = x.getPixelForValue(val);
            if (px < left || px > right) return;
            ctx.save();
            ctx.beginPath();
            ctx.setLineDash([4, 4]);
            ctx.strokeStyle = color;
            ctx.lineWidth = 1.2;
            ctx.moveTo(px, top);
            ctx.lineTo(px, bottom);
            ctx.stroke();
            ctx.fillStyle = color;
            ctx.font = "700 10px sans-serif";
            ctx.fillText(label, px + 4, top + 12);
            ctx.restore();
          };
          drawVLine(148, "rgba(74, 222, 128, 0.75)", "Z2上限 148");
          drawVLine(161, "rgba(251, 146, 60, 0.75)", "Z4閾值 161");

          // Draw date labels next to points
          const meta = chart.getDatasetMeta(0);
          ctx.save();
          ctx.font = "700 10.5px sans-serif";
          meta.data.forEach((pt, idx) => {
            const r = hrRuns[idx];
            ctx.fillStyle = r.date.startsWith("2027") ? "#4ade80" : tc.text;
            ctx.fillText(fmtDM(r.date), pt.x + 8, pt.y + 3);
          });
          ctx.restore();
        }
      };

      if (scatterChartInst) scatterChartInst.destroy();
      scatterChartInst = new Chart(document.getElementById("scatterChart"), {
        type: "scatter",
        data: {
          datasets: [{
            label: "心率 vs 配速",
            data: scatterPts,
            backgroundColor: ptColors,
            borderColor: "#0b1120",
            borderWidth: 1.5,
            pointRadius: hrRuns.map(r => Math.max(5.5, Math.min(11, r.dist_km * 1.15)))
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: ctx => {
                  const r = ctx.raw.rObj;
                  return [
                    `${fmtDM(r.date, true)} · ${r.dist_km.toFixed(2)} km`,
                    `配速：${fmtPace(r.pace_sec)} ｜ 心率：${r.avg_hr} bpm (${getHrZone(r.avg_hr)})`
                  ];
                }
              }
            }
          },
          scales: {
            x: {
              min: 118,
              max: 185,
              ticks: { color: tc.text },
              grid: { color: tc.grid },
              title: { display: true, text: "平均心率 bpm（越往左越低心率）", color: tc.text }
            },
            y: {
              reverse: true,
              min: pMin,
              max: pMax,
              ticks: {
                color: "#38bdf8",
                callback: v => `${Math.floor(v)}:${String(Math.round((v % 1)*60)).padStart(2,'0')}`
              },
              grid: { color: tc.grid },
              title: { display: true, text: "平均配速（越往上越快）", color: "#38bdf8" }
            }
          }
        },
        plugins: [scatterLabelsPlugin]
      });
    }

    // --- 3. Running Heatmap (2026-04-01 to 2027-01-03) ---
    function buildHeatmap() {
      const byDay = {};
      RUN_DATA.forEach(r => {
        const d = r.date.slice(0, 10);
        if (!byDay[d]) byDay[d] = [];
        byDay[d].push(r);
      });

      const grid = document.getElementById("hmGrid");
      const monthsEl = document.getElementById("hmMonths");
      grid.innerHTML = "";
      monthsEl.innerHTML = "";

      const start = new Date(2026, 3, 1); // Apr 1, 2026
      const startDow = (start.getDay() + 6) % 7;
      const end = new Date(2027, 0, 3);

      for (let i = 0; i < startDow; i++) {
        const empty = document.createElement("div");
        empty.style.visibility = "hidden";
        grid.appendChild(empty);
      }

      const monthCols = {};
      let colIdx = 0, cellIdx = startDow;
      const tooltip = document.getElementById("tooltip");

      for (let d = new Date(start); d <= end; d.setDate(d.getDate() + 1)) {
        colIdx = Math.floor(cellIdx / 7);
        if (d.getDate() === 1) {
          monthCols[colIdx] = d.getFullYear() === 2027 ? "27/1" : `${d.getMonth() + 1}月`;
        }
        const iso = `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
        const list = byDay[iso] || [];
        const cell = document.createElement("div");
        cell.className = "hm-cell" + (list.length ? " has-data" : "");

        if (list.length) {
          const totalDist = list.reduce((a, b) => a + b.dist_km, 0);
          const totalDur = list.reduce((a, b) => a + b.duration_sec, 0);
          if (totalDist >= 10) cell.style.background = "#2dd4bf";
          else if (totalDist >= 7) cell.style.background = "#38bdf8";
          else if (totalDist >= 4) cell.style.background = "rgba(56,189,248,0.68)";
          else cell.style.background = "rgba(56,189,248,0.35)";

          cell.addEventListener("mousemove", e => {
            tooltip.innerHTML = `
              <div style="font-weight:700;margin-bottom:4px;">${fmtDM(iso, true)}（共 ${list.length} 段 · ${totalDist.toFixed(2)} km）</div>
              ${list.map(x => `<div>• ${x.dist_km.toFixed(2)} km @ <strong>${fmtPace(x.pace_sec)}</strong>${x.avg_hr ? ` · HR ${x.avg_hr}` : ""}</div>`).join("")}
              <div style="margin-top:4px;color:#cbd5e1;font-size:11.5px;">總時間 ${fmtDuration(totalDur)}</div>
            `;
            tooltip.style.opacity = 1;
            tooltip.style.left = Math.min(e.clientX + 14, window.innerWidth - 290) + "px";
            tooltip.style.top = (e.clientY - 12) + "px";
          });
          cell.addEventListener("mouseleave", () => { tooltip.style.opacity = 0; });
        } else {
          cell.addEventListener("mousemove", e => {
            tooltip.innerHTML = `<div>${fmtDM(iso, true)} · 休息日</div>`;
            tooltip.style.opacity = 1;
            tooltip.style.left = Math.min(e.clientX + 14, window.innerWidth - 200) + "px";
            tooltip.style.top = (e.clientY - 12) + "px";
          });
          cell.addEventListener("mouseleave", () => { tooltip.style.opacity = 0; });
        }
        grid.appendChild(cell);
        cellIdx++;
      }

      monthsEl.style.gridTemplateColumns = `repeat(${colIdx + 1}, 15px)`;
      for (let c = 0; c <= colIdx; c++) {
        const sp = document.createElement("span");
        sp.textContent = monthCols[c] || "";
        monthsEl.appendChild(sp);
      }
    }

    // --- 4. Activity Table ---
    let sortKey = "date";
    let sortAsc = false;

    function sortTable(key) {
      if (sortKey === key) sortAsc = !sortAsc;
      else { sortKey = key; sortAsc = false; }
      renderTable();
    }

    function renderTable() {
      const scope = document.getElementById("filterScope").value;
      const fMonth = document.getElementById("filterMonth").value;
      const q = document.getElementById("searchBox").value.trim().toLowerCase();

      let base = scope === "ALL_SPORTS" ? RAW_DATA : (scope === "RUN_MAIN" ? RUN_DATA.filter(r => r.dist_km >= 2.0) : RUN_DATA);
      let rows = base.filter(r => {
        if (fMonth !== "ALL" && r.ym !== fMonth) return false;
        if (q && !(r.date.toLowerCase().includes(q) || fmtDM(r.date, true, true).toLowerCase().includes(q) || r.type.toLowerCase().includes(q) || (r.note || "").toLowerCase().includes(q))) return false;
        return true;
      });

      rows.sort((a, b) => {
        let va = a[sortKey], vb = b[sortKey];
        if (va === null || va === undefined) va = -1;
        if (vb === null || vb === undefined) vb = -1;
        if (typeof va === "string") return sortAsc ? va.localeCompare(vb) : vb.localeCompare(va);
        return sortAsc ? va - vb : vb - va;
      });

      document.getElementById("tableCount").textContent = `顯示 ${rows.length} 筆紀錄`;

      document.getElementById("tableBody").innerHTML = rows.map(r => {
        const cls = classifyRun(r);
        const hrText = r.avg_hr ? `${r.avg_hr} / ${r.max_hr || "--"}` : "--";
        return `
          <tr>
            <td>${fmtDM(r.date, true, true)}</td>
            <td><span class="badge ${cls.cls}">${cls.label}</span></td>
            <td><strong>${r.dist_km.toFixed(2)}</strong></td>
            <td>${fmtDuration(r.duration_sec)}</td>
            <td><strong>${fmtPace(r.pace_sec, r.type)}</strong></td>
            <td>${hrText}</td>
            <td><strong>${getHrZone(r.avg_hr)}</strong></td>
            <td>${r.cadence ? r.cadence + " spm" : "--"}</td>
            <td>${r.note ? `<span class="note-pill">${r.note}</span>` : ""}</td>
          </tr>
        `;
      }).join("");
    }

    function toggleTheme() {
      const root = document.documentElement;
      const isDark = root.getAttribute("data-theme") === "dark";
      root.setAttribute("data-theme", isDark ? "light" : "dark");
      document.getElementById("themeToggle").textContent = isDark ? "🌙 深色模式" : "☀️ 淺色模式";
      buildRunningCharts();
    }

    // Init
    buildRunningKpis();
    renderJanPlan();
    buildStageComparison();
    buildRunningCharts();
    buildHeatmap();
    renderTable();
  </script>
</body>
</html>
"""

html_out = html_template.replace("__DATA_JSON__", data_json)
out_path = r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report\index.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_out)

print(f"Updated {out_path} ({len(html_out):,} bytes)")
