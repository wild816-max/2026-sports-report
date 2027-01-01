import json

with open(r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report\cleaned_data.json", "r", encoding="utf-8") as f:
    data_json = f.read()

html_template = r"""<!DOCTYPE html>
<html lang="zh-Hant" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>2026–2027 運動全記錄 · 10K 進階目標與 1 月課表</title>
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
      margin-bottom: 24px;
      padding-bottom: 20px;
      border-bottom: 1px solid var(--border);
    }
    .hero-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 12px;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent-row);
      background: rgba(45, 212, 191, 0.12);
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
      gap: 10px;
      align-items: center;
      flex-wrap: wrap;
    }
    .btn {
      background: var(--bg-card);
      color: var(--text);
      border: 1px solid var(--border);
      padding: 9px 15px;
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

    /* New Update Callout */
    .update-banner {
      background: linear-gradient(135deg, rgba(56, 189, 248, 0.12), rgba(45, 212, 191, 0.09));
      border: 1px solid rgba(56, 189, 248, 0.3);
      border-radius: 14px;
      padding: 14px 18px;
      margin-bottom: 22px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      font-size: 13.5px;
    }
    .update-banner strong { color: var(--accent-run); }

    /* KPI Grid */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }
    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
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
      font-size: 28px;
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
      margin-top: 8px;
    }

    /* Cards & Grids */
    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 22px;
      box-shadow: var(--shadow);
      margin-bottom: 20px;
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

    .grid-2 {
      display: grid;
      grid-template-columns: 1.65fr 1fr;
      gap: 20px;
      margin-bottom: 20px;
    }
    .grid-2-equal {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
      margin-bottom: 20px;
    }
    @media (max-width: 960px) {
      .grid-2, .grid-2-equal { grid-template-columns: 1fr; }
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
      position: relative;
      overflow: hidden;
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
      transition: width 0.6s ease;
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
    .zone-pill h4 {
      font-size: 13px;
      font-weight: 700;
      margin-bottom: 3px;
    }
    .zone-pill .z-val {
      font-size: 15px;
      font-weight: 800;
      color: var(--text);
    }
    .zone-pill p {
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    /* Training Plan Table */
    .plan-progress-bar {
      display: flex;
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
    .week-title {
      font-weight: 700;
      font-size: 14.5px;
    }
    .week-meta {
      font-size: 12.5px;
      color: var(--text-muted);
    }
    .plan-row {
      display: grid;
      grid-template-columns: 34px 92px 104px 1.45fr 1fr 162px;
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
      transition: border-color 0.15s;
    }
    .dist-select:hover, .dist-select:focus {
      border-color: var(--accent-run);
    }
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
    .week-subtotal strong {
      color: var(--accent-run);
      font-size: 14px;
    }
    .week-subtotal .done-km {
      color: var(--accent-row);
      font-weight: 700;
    }
    @media (max-width: 880px) {
      .plan-row {
        grid-template-columns: 28px 1fr;
        gap: 6px;
      }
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

    .chart-wrap {
      position: relative;
      height: 310px;
      width: 100%;
    }
    .chart-wrap-sm {
      position: relative;
      height: 245px;
      width: 100%;
    }

    /* Calendar Heatmap */
    .heatmap-outer {
      overflow-x: auto;
      padding-bottom: 6px;
    }
    .heatmap-months {
      display: grid;
      grid-template-columns: repeat(54, 15px);
      gap: 4px;
      margin-left: 32px;
      margin-bottom: 6px;
      font-size: 11px;
      color: var(--text-muted);
    }
    .heatmap-body {
      display: flex;
      gap: 6px;
    }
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
    .legend-item {
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .legend-dot {
      width: 11px;
      height: 11px;
      border-radius: 3px;
      display: inline-block;
    }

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

    /* Sport Breakdown List */
    .sport-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 14px;
    }
    .sport-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 12px;
      border-radius: 10px;
      background: var(--bg-subtle);
      font-size: 13px;
    }
    .sport-left {
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 600;
    }
    .sport-right {
      text-align: right;
      font-variant-numeric: tabular-nums;
    }
    .sport-right small {
      display: block;
      color: var(--text-muted);
      font-size: 11.5px;
    }

    /* Weekday x Hour Matrix */
    .matrix-wrap { overflow-x: auto; }
    .matrix-table {
      width: 100%;
      border-collapse: separate;
      border-spacing: 5px;
      font-size: 12px;
      text-align: center;
    }
    .matrix-table th {
      color: var(--text-muted);
      font-weight: 600;
      padding: 4px;
    }
    .matrix-cell {
      height: 36px;
      border-radius: 8px;
      font-weight: 700;
      transition: transform 0.15s;
    }
    .matrix-cell:hover { transform: scale(1.06); }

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
    .pb-tag {
      font-size: 11.5px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 4px;
    }
    .pb-val {
      font-size: 22px;
      font-weight: 800;
      margin-bottom: 3px;
    }
    .pb-meta {
      font-size: 12px;
      color: var(--text-muted);
    }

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
    .badge-Running { background: rgba(56, 189, 248, 0.16); color: var(--accent-run); }
    .badge-Rowing { background: rgba(45, 212, 191, 0.16); color: var(--accent-row); }
    .badge-Trail { background: rgba(251, 146, 60, 0.16); color: var(--accent-trail); }
    .badge-Hiking { background: rgba(167, 139, 250, 0.16); color: var(--accent-hike); }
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
        <div class="hero-badge">📊 2026–2027 FITNESS ANALYTICS & 10K ROADMAP</div>
        <h1>運動全記錄 · 10K 目標與 1 月課表</h1>
        <p class="hero-sub">數據更新至 1/1/2027 · 累計 65 次訓練、50 個活躍日 · 涵蓋划船、路跑、越野跑與行山</p>
      </div>
      <div class="hero-actions">
        <a class="btn" href="#goals">🎯 10K 目標</a>
        <a class="btn" href="#jan-plan">📅 1 月課表</a>
        <button class="btn" id="themeToggle" onclick="toggleTheme()">☀️ 切換淺色模式</button>
      </div>
    </header>

    <!-- Latest Session Highlight Banner -->
    <div class="update-banner">
      <div>
        🆕 <strong>1/1/2027 元旦 Tempo 課表已匯入（共 6.33 km）</strong>：熱身 1.27 km (6:05/km) → <strong>主課表 4.05 km @ 5:02/km（平均心率僅 149 bpm、步頻 179 spm！）</strong> → 緩和 1.01 km (7:38/km)。你的有氧效率大幅躍升，距離 <strong>SUB 50</strong> 只差臨門一腳！
      </div>
    </div>

    <!-- KPI Cards -->
    <section class="kpi-grid">
      <div class="kpi-card" style="--kpi-color: var(--accent-run)">
        <div class="kpi-label">總訓練次數 <span>🏃</span></div>
        <div class="kpi-value">65<span class="kpi-unit">次</span></div>
        <div class="kpi-sub">50 個活躍日（2026年 62 次 ＋ 2027年 3 次）</div>
      </div>
      <div class="kpi-card" style="--kpi-color: var(--accent-row)">
        <div class="kpi-label">總累計距離 <span>📍</span></div>
        <div class="kpi-value">336.6<span class="kpi-unit">km</span></div>
        <div class="kpi-sub">划船 166.3 km · 路跑 112.1 km · 越野/行山 58.2 km</div>
      </div>
      <div class="kpi-card" style="--kpi-color: var(--accent-trail)">
        <div class="kpi-label">總運動時長 <span>⏱️</span></div>
        <div class="kpi-value">56.3<span class="kpi-unit">小時</span></div>
        <div class="kpi-sub">合計 3,379 分鐘 · 平均每次 52.0 分鐘</div>
      </div>
      <div class="kpi-card" style="--kpi-color: var(--accent-hr)">
        <div class="kpi-label">總熱量消耗 <span>🔥</span></div>
        <div class="kpi-value">26,180<span class="kpi-unit">kcal</span></div>
        <div class="kpi-sub">63 筆有效紀錄 · 約等於 3.40 kg 體脂</div>
      </div>
      <div class="kpi-card" style="--kpi-color: var(--accent-hike)">
        <div class="kpi-label">累計總爬升 <span>⛰️</span></div>
        <div class="kpi-value">3,692<span class="kpi-unit">m</span></div>
        <div class="kpi-sub">超過 3.8 座大帽山高度 · 越野跑佔 48%</div>
      </div>
      <div class="kpi-card" style="--kpi-color: var(--accent-gold)">
        <div class="kpi-label">步數 & 划槳數 <span>⚡</span></div>
        <div class="kpi-value">17.4<span class="kpi-unit">萬步</span></div>
        <div class="kpi-sub">173,672 步 ＋ 14,292 槳（11 次紀錄）</div>
      </div>
    </section>

    <!-- 10K Goals Roadmap -->
    <section class="card" id="goals">
      <div class="card-header">
        <div>
          <div class="card-title">🎯 10 公里進階目標路線圖（Road to SUB 40）</div>
          <div class="card-desc">以 27/12/2026 實測（9.82 km @ 5:27/km）與 1/1/2027 Tempo（4.05 km @ 5:02/km · HR 149）為基準校準</div>
        </div>
      </div>

      <div class="goals-grid">
        <!-- Short-term -->
        <div class="goal-card active-goal">
          <div class="goal-stage" style="background:rgba(56,189,248,0.2);color:var(--accent-run);">🔥 短期目標 · 2027 年上半年</div>
          <div class="goal-title" style="color:var(--accent-run);">SUB 50</div>
          <div class="goal-pace">目標均速 5:00 /km（總時間 &lt; 50:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 84%; background: linear-gradient(90deg, #2dd4bf, #38bdf8);"></div>
          </div>
          <div class="goal-note">
            <strong>目前進度：極接近達標（~84%）</strong><br/>
            1/1 已能用 149 bpm（偏低心率）穩跑 4.05 km @ 5:02/km。只要將 5:00/km 續航力從 4 km 延伸至 8–10 km，並把週跑量穩定在 28–35 km，預計 2027 年 3–4 月即可破 50！
          </div>
        </div>

        <!-- Mid-term -->
        <div class="goal-card">
          <div class="goal-stage" style="background:rgba(251,146,60,0.18);color:var(--accent-trail);">🚀 中期目標 · 2028 年上半年</div>
          <div class="goal-title" style="color:var(--accent-trail);">SUB 45</div>
          <div class="goal-pace">目標均速 4:30 /km（總時間 &lt; 45:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 48%; background: linear-gradient(90deg, #fb923c, #f97316);"></div>
          </div>
          <div class="goal-note">
            <strong>關鍵門檻：每公里再快 30 秒</strong><br/>
            需要將週跑量提升至 40–50 km，並透過持續的 1000m 間歇（4:15–4:20/km）與 6–8 km 閾值跑（4:35/km）把乳酸閾值往上推升。
          </div>
        </div>

        <!-- Long-term -->
        <div class="goal-card">
          <div class="goal-stage" style="background:rgba(250,204,21,0.18);color:var(--accent-gold);">👑 長期目標 · 40 歲前</div>
          <div class="goal-title" style="color:var(--accent-gold);">SUB 40</div>
          <div class="goal-pace">目標均速 4:00 /km（總時間 &lt; 40:00）</div>
          <div class="goal-bar-wrap">
            <div class="goal-bar" style="width: 24%; background: linear-gradient(90deg, #facc15, #eab308);"></div>
          </div>
          <div class="goal-note">
            <strong>精英市民跑者殿堂</strong><br/>
            你在 11–12 月已展現 4:04–4:08/km 的短程速度天賦（步頻 182 spm）！未來需搭配系統化週期訓練（55–65 km/週）、肌力訓練與夏季不中斷的有氧堆疊。
          </div>
        </div>
      </div>

      <!-- Calibrated Pace Zones -->
      <div class="zones-grid">
        <div class="zone-pill" style="--z-color: var(--accent-green)">
          <h4>🟢 Easy / LSD（Zone 2 有氧打底）</h4>
          <div class="z-val">6:30 – 7:20 /km · 130–145 bpm</div>
          <p>能順暢講完整句子的配速；千萬別跑太快，專心累積有氧引擎。</p>
        </div>
        <div class="zone-pill" style="--z-color: var(--accent-trail)">
          <h4>🟠 Tempo（節奏跑 / 乳酸閾值）</h4>
          <div class="z-val">4:55 – 5:05 /km · 152–166 bpm</div>
          <p>略微吃力但可控的 SUB 50 目標配速感，逐步拉長連續距離（4→6 km）。</p>
        </div>
        <div class="zone-pill" style="--z-color: var(--accent-hr)">
          <h4>🔴 Interval（間歇跑 / VO2max）</h4>
          <div class="z-val">4:10 – 4:30 /km · 172–186 bpm</div>
          <p>400m 可跑 4:05–4:15/km；800m–1000m 控制在 4:20–4:30/km，組間慢跑或步行恢復。</p>
        </div>
        <div class="zone-pill" style="--z-color: var(--accent-run)">
          <h4>🔵 熱身 & 緩和（每次強度課必做）</h4>
          <div class="z-val">1–1.5 km @ 6:15–7:30 /km</div>
          <p>延續你 1/1 非常優秀的「熱身＋主課表＋緩和」三段式結構，預防受傷。</p>
        </div>
      </div>
    </section>

    <!-- January 2027 Training Plan -->
    <section class="card" id="jan-plan">
      <div class="card-header">
        <div>
          <div class="card-title">📅 2027 年 1 月份專屬訓練課表（SUB 50 啟動計畫）</div>
          <div class="card-desc">延續本週「週二 Easy · 週三 Interval · 週五 Tempo · 週日 LSD」四練節奏（週一/四/六休息），採「3 週漸進加量 ＋ 第 5 週減量驗收 5K」週期</div>
        </div>
        <div class="tabs" id="planWeekTabs">
          <button class="tab-btn active" onclick="filterPlan('ALL', this)">全月檢視</button>
          <button class="tab-btn" onclick="filterPlan('W1', this)">W1 收官</button>
          <button class="tab-btn" onclick="filterPlan('W2', this)">W2 基礎</button>
          <button class="tab-btn" onclick="filterPlan('W3', this)">W3 進階</button>
          <button class="tab-btn" onclick="filterPlan('W4', this)">W4 強化</button>
          <button class="tab-btn" onclick="filterPlan('W5', this)">W5 減量測驗</button>
        </div>
      </div>

      <div class="plan-progress-bar" style="flex-wrap:wrap;">
        <strong id="planProgressText">已完成 3 / 20 課（15%）</strong>
        <div class="plan-bar-track" style="min-width:140px;"><div class="plan-bar-fill" id="planBarFill" style="width:15%"></div></div>
        <span id="planTotalKmText" style="font-weight:700;color:var(--accent-run);">計畫總跑量：142.8 km ｜ 已完成：16.8 km</span>
        <button class="btn" style="padding:5px 10px;font-size:12px;" onclick="resetPlanDistances()">↺ 重設預設距離</button>
      </div>

      <div id="janPlanContainer"></div>
    </section>

    <!-- Annual Heatmap -->
    <section class="card">
      <div class="card-header">
        <div>
          <div class="card-title">🗓️ 2026–2027 運動足跡熱力圖</div>
          <div class="card-desc">滑鼠移至任意色塊即可檢視當日運動詳情；最右側已更新 2027/01/01 元旦 Tempo 紀錄</div>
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
        <span class="legend-item"><span class="legend-dot" style="background: var(--accent-row)"></span>划船 Rowing</span>
        <span class="legend-item"><span class="legend-dot" style="background: var(--accent-run)"></span>路跑 Running</span>
        <span class="legend-item"><span class="legend-dot" style="background: var(--accent-trail)"></span>越野跑 Trail</span>
        <span class="legend-item"><span class="legend-dot" style="background: var(--accent-hike)"></span>行山 Hiking</span>
        <span class="legend-item"><span class="legend-dot" style="background: #f43f5e"></span>同日多項/分段課表</span>
      </div>
    </section>

    <!-- Monthly Trend + Activity Mix -->
    <section class="grid-2">
      <div class="card" style="margin-bottom:0">
        <div class="card-header">
          <div>
            <div class="card-title">📈 月度運動趨勢（2026/03 – 2027/01）</div>
            <div class="card-desc">2026/5 月為全年體能高峰（89.1 km）；2027/1 月元旦首日即開跑 6.33 km</div>
          </div>
          <div class="tabs" id="monthlyTabs">
            <button class="tab-btn active" onclick="updateMonthlyChart('dist', this)">距離 (km)</button>
            <button class="tab-btn" onclick="updateMonthlyChart('dur', this)">時長 (hr)</button>
            <button class="tab-btn" onclick="updateMonthlyChart('cal', this)">熱量 (kcal)</button>
            <button class="tab-btn" onclick="updateMonthlyChart('count', this)">次數</button>
          </div>
        </div>
        <div class="chart-wrap">
          <canvas id="monthlyChart"></canvas>
        </div>
      </div>

      <div class="card" style="margin-bottom:0">
        <div class="card-header">
          <div>
            <div class="card-title">🍩 運動項目佔比</div>
            <div class="card-desc">划船貢獻 49.4% 距離，路跑佔 56.9% 總次數</div>
          </div>
          <div class="tabs" id="mixTabs">
            <button class="tab-btn active" onclick="updateMixChart('dist', this)">距離</button>
            <button class="tab-btn" onclick="updateMixChart('dur', this)">時長</button>
            <button class="tab-btn" onclick="updateMixChart('cal', this)">熱量</button>
            <button class="tab-btn" onclick="updateMixChart('count', this)">次數</button>
          </div>
        </div>
        <div class="chart-wrap-sm">
          <canvas id="mixChart"></canvas>
        </div>
        <div class="sport-list" id="sportBreakdown"></div>
      </div>
    </section>

    <!-- Running Progression + Time-of-Day Matrix -->
    <section class="grid-2-equal">
      <div class="card" style="margin-bottom:0">
        <div class="card-header">
          <div>
            <div class="card-title">🏃 路跑配速與心率演進（共 37 次）</div>
            <div class="card-desc">注意最右側 01/01：5:02/km 配速下心率僅 149 bpm，有氧效率創下新高！</div>
          </div>
        </div>
        <div class="chart-wrap">
          <canvas id="runningChart"></canvas>
        </div>
      </div>

      <div class="card" style="margin-bottom:0">
        <div class="card-header">
          <div>
            <div class="card-title">⏰ 訓練習慣：星期 × 時段分佈</div>
            <div class="card-desc">平日晚間（17–23 點）為主力訓練時段，週末早晨專攻長距離 LSD 與越野</div>
          </div>
        </div>
        <div class="matrix-wrap" id="timeMatrix"></div>
        <div style="margin-top:16px; font-size:12.5px; color:var(--text-muted); line-height:1.7;">
          • <strong>本週建立的黃金結構</strong>：週二 Easy → 週三 Interval → 週五 Tempo → 週日 LSD。<br/>
          • <strong>恢復間隔完美</strong>：每次高強度（Interval / Tempo / LSD）隔日皆安排休息日，能最大化吸收訓練刺激並降低傷病風險。
        </div>
      </div>
    </section>

    <!-- Personal Bests -->
    <section class="card">
      <div class="card-header">
        <div>
          <div class="card-title">🏆 個人最佳與高光時刻</div>
          <div class="card-desc">持續刷新中（已納入 2027/01/01 高效 Tempo 紀錄）</div>
        </div>
      </div>
      <div class="pb-grid">
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-run)">⚡ 最快路跑配速（≥2 km）</div>
          <div class="pb-val">4:04 <span style="font-size:14px;font-weight:600">/km</span></div>
          <div class="pb-meta">18/11/2026 · 2.04 km · 步頻 182 spm（23/12 4.01 km @ 4:08/km）</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-green)">💎 最佳有氧效率 Tempo</div>
          <div class="pb-val">5:02 <span style="font-size:14px;font-weight:600">/km @ 149 bpm</span></div>
          <div class="pb-meta">1/1/2027 · 4.05 km · 步頻 179 spm · 步幅 1.11 m</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-run)">🛣️ 最長單次路跑</div>
          <div class="pb-val">9.82 <span style="font-size:14px;font-weight:600">km</span></div>
          <div class="pb-meta">27/12/2026 · 53:29 · 配速 5:27/km · 平均心率 158 bpm</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-row)">🚣 最長單次划船</div>
          <div class="pb-val">10.20 <span style="font-size:14px;font-weight:600">km</span></div>
          <div class="pb-meta">13/4/2026 · 1:32:00 · 配速 4:31/500m</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-trail)">⛰️ 單次最高爬升 & 燃脂</div>
          <div class="pb-val">693 <span style="font-size:14px;font-weight:600">m</span> / 1,465 <span style="font-size:14px;font-weight:600">kcal</span></div>
          <div class="pb-meta">3/5/2026 越野跑 · 9.41 km · 2:22:01 · 平均心率 163 bpm</div>
        </div>
        <div class="pb-card">
          <div class="pb-tag" style="color:var(--accent-hr)">❤️ 實測最高心率</div>
          <div class="pb-val">197 <span style="font-size:14px;font-weight:600">bpm</span></div>
          <div class="pb-meta">10/10/2026 10:27 路跑 · 2.60 km（高溫 29–31°C）</div>
        </div>
      </div>
    </section>

    <!-- Interactive Activity Log Table -->
    <section class="card">
      <div class="card-header">
        <div>
          <div class="card-title">📋 完整運動明細（共 65 筆）</div>
          <div class="card-desc">支援依運動類型、月份篩選與點擊表頭排序</div>
        </div>
      </div>
      <div class="table-controls">
        <select class="select" id="filterType" onchange="renderTable()">
          <option value="ALL">全部運動類型</option>
          <option value="Running">Running（路跑 · 37）</option>
          <option value="Rowing">Rowing（划船 · 23）</option>
          <option value="Trail Running">Trail Running（越野跑 · 3）</option>
          <option value="Hiking">Hiking（行山 · 2）</option>
        </select>
        <select class="select" id="filterMonth" onchange="renderTable()">
          <option value="ALL">全部月份</option>
          <option value="2027-01">2027 年 1 月（新）</option>
          <option value="2026-12">2026 年 12 月</option>
          <option value="2026-11">2026 年 11 月</option>
          <option value="2026-10">2026 年 10 月</option>
          <option value="2026-06">2026 年 6 月</option>
          <option value="2026-05">2026 年 5 月</option>
          <option value="2026-04">2026 年 4 月</option>
          <option value="2026-03">2026 年 3 月</option>
        </select>
        <input class="input" type="text" id="searchBox" placeholder="搜尋日期或備註..." oninput="renderTable()" />
        <span id="tableCount" style="font-size:12.5px; color:var(--text-muted); margin-left:auto;"></span>
      </div>
      <div class="table-scroll">
        <table class="data-table">
          <thead>
            <tr>
              <th onclick="sortTable('date')">日期時間 ↕</th>
              <th onclick="sortTable('type')">類型 ↕</th>
              <th onclick="sortTable('dist_km')">距離 (km) ↕</th>
              <th onclick="sortTable('duration_sec')">時長 ↕</th>
              <th onclick="sortTable('pace_sec')">配速 ↕</th>
              <th onclick="sortTable('calories')">熱量 (kcal) ↕</th>
              <th onclick="sortTable('avg_hr')">平均/最高心率 ↕</th>
              <th onclick="sortTable('ascent_m')">爬升 (m) ↕</th>
              <th>備註</th>
            </tr>
          </thead>
          <tbody id="tableBody"></tbody>
        </table>
      </div>
    </section>

    <footer>
      Updated on 2027-01-01 · Personal Running & Sports Dashboard · 祝 2027 上半年順利 SUB 50！
    </footer>
  </div>

  <script>
    const RAW_DATA = __DATA_JSON__;

    const SPORT_COLORS = {
      "Running": "#38bdf8",
      "Rowing": "#2dd4bf",
      "Trail Running": "#fb923c",
      "Hiking": "#a78bfa"
    };
    const SPORT_LABELS = {
      "Running": "路跑 Running",
      "Rowing": "划船 Rowing",
      "Trail Running": "越野跑 Trail",
      "Hiking": "行山 Hiking"
    };

    // --- Distance Preset Options by Workout Category ---
    const DIST_OPTIONS = {
      easy: [
        { label: "3.0 km", km: 3.0 },
        { label: "4.0 km", km: 4.0 },
        { label: "4.5 km", km: 4.5 },
        { label: "5.0 km", km: 5.0 },
        { label: "5.5 km", km: 5.5 },
        { label: "6.0 km", km: 6.0 },
        { label: "7.0 km", km: 7.0 },
        { label: "8.0 km", km: 8.0 }
      ],
      tempo: [
        { label: "Tempo 3k（總 5.0 km）", km: 5.0 },
        { label: "Tempo 4k（總 6.0 km）", km: 6.0 },
        { label: "Tempo 4.05k（實測 6.3 km）", km: 6.3 },
        { label: "Tempo 4.5k（總 6.5 km）", km: 6.5 },
        { label: "Tempo 5k（總 7.0 km）", km: 7.0 },
        { label: "Tempo 6k（總 8.0 km）", km: 8.0 },
        { label: "Tempo 7k（總 9.0 km）", km: 9.0 },
        { label: "Tempo 8k（總 10.0 km）", km: 10.0 }
      ],
      interval: [
        { label: "4×400m（總 5.0 km）", km: 5.0 },
        { label: "6×400m（總 6.0 km）", km: 6.0 },
        { label: "8×400m（總 7.0 km）", km: 7.0 },
        { label: "4×800m（總 5.8 km）", km: 5.8 },
        { label: "5×800m（總 6.5 km）", km: 6.5 },
        { label: "4×1000m（總 6.5 km）", km: 6.5 },
        { label: "5×1000m（總 7.5 km）", km: 7.5 }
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
      test: [
        { label: "5K 測驗（總 7.0 km）", km: 7.0 },
        { label: "5K 測驗（總 9.0 km）", km: 9.0 },
        { label: "改跑 LSD 10.0 km", km: 10.0 },
        { label: "改跑 LSD 12.0 km", km: 12.0 },
        { label: "改跑 LSD 14.0 km", km: 14.0 }
      ]
    };

    // --- January 2027 Training Plan Data (D/M format, Week 1: 28/12 – 3/1) ---
    const JAN_PLAN = [
      {
        week: "W1",
        title: "Week 1（28/12 – 3/1）本週收官 · 建立四練節奏",
        focus: "本週已順利完成 Easy、Interval、Tempo 三課，星期日 3/1 以 Zone 2 完成 10K LSD 收官",
        items: [
          { id: "w1-1229", date: "29/12 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 2, workout: "輕鬆跑（純 Zone 2 有氧打底）", target: "實測 7:09–7:56/km · HR 124–132 bpm（已完成！）", defaultDone: true },
          { id: "w1-1230", date: "30/12 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 1, workout: "熱身 0.98k ＋ 間歇主課表 5.06k（移動時間 22:34）", target: "實測最高速 29.4 km/h（已完成！）", defaultDone: true },
          { id: "w1-0101", date: "1/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 2, workout: "熱身 1.27k ＋ Tempo 主課表 ＋ 緩和 1.01k", target: "實測 5:02/km · HR 149 bpm（已完成！）", defaultDone: true },
          { id: "w1-0103", date: "3/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 1, workout: "Zone 2 有氧長距離（平路為主，專注穩心率）", target: "6:45–7:20/km · HR 132–145 bpm", defaultDone: false }
        ]
      },
      {
        week: "W2",
        title: "Week 2（4/1 – 10/1）穩固基礎週 · 熟悉配速區間",
        focus: "週一/四/六完全休息；建立 400m 速度感與節奏耐力",
        items: [
          { id: "jan-05", date: "5/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 3, workout: "輕鬆恢復跑（純 Zone 2，放鬆小腿）", target: "6:50–7:30/km · HR 130–142 bpm" },
          { id: "jan-06", date: "6/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 1, workout: "熱身 1.5k ＋ 間歇主課表（組間慢跑/走 200m）＋ 緩和 1k", target: "主課表 4:05–4:15/km · 專注步頻 180+" },
          { id: "jan-08", date: "8/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 3, workout: "熱身 1k ＋ Tempo 主課表 ＋ 緩和 1k", target: "4:58–5:05/km · HR 152–164 bpm" },
          { id: "jan-10", date: "10/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 1, workout: "Zone 2 有氧長距離（維持穩定步頻 168+）", target: "6:40–7:15/km · HR 132–145 bpm" }
        ]
      },
      {
        week: "W3",
        title: "Week 3（11/1 – 17/1）負荷進階週 · 拉長間歇與 LSD",
        focus: "間歇拉長至 800m 提升 VO2max；Tempo 推進至 5 km（半場 10K 配速感）",
        items: [
          { id: "jan-12", date: "12/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 5, workout: "輕鬆跑 ＋ 4×80m 輕鬆加速跑（Strides）", target: "6:40–7:15/km · HR 130–143 bpm" },
          { id: "jan-13", date: "13/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 4, workout: "熱身 1.5k ＋ 間歇主課表（組間慢跑 400m / 2分半）＋ 緩和 1k", target: "主課表 4:20–4:30/km · 保持後段不掉速" },
          { id: "jan-15", date: "15/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 4, workout: "熱身 1k ＋ Tempo 主課表 ＋ 緩和 1k", target: "4:55–5:02/km · HR 155–166 bpm" },
          { id: "jan-17", date: "17/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 3, workout: "Zone 2 長距離進階（建議攜帶水或膠）", target: "6:40–7:15/km · HR 133–146 bpm" }
        ]
      },
      {
        week: "W4",
        title: "Week 4（18/1 – 24/1）強度高峰週 · 1000m 經典課表",
        focus: "全月最高負荷週：4×1000m ＋ 6 km Tempo，為 SUB 50 奠定強大心肺支撐",
        items: [
          { id: "jan-19", date: "19/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 5, workout: "輕鬆跑（嚴守低心率，為週三存體力）", target: "6:40–7:20/km · HR 130–143 bpm" },
          { id: "jan-20", date: "20/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 5, workout: "熱身 1.5k ＋ 間歇主課表（組間慢跑/走 3 分鐘）＋ 緩和 1k", target: "主課表 4:25–4:35/km · 均速穩定最重要" },
          { id: "jan-22", date: "22/1 (五)", type: "Tempo", pill: "pill-tempo", optKey: "tempo", defaultIdx: 5, workout: "熱身 1k ＋ Tempo 主課表（可拆 2×3k 休 2 分）＋ 緩和 1k", target: "4:58–5:05/km · HR 156–168 bpm" },
          { id: "jan-24", date: "24/1 (日)", type: "LSD", pill: "pill-lsd", optKey: "lsd", defaultIdx: 4, workout: "Zone 2 長距離（最後 2 km 可自然微加速至 6:00/km）", target: "前段 6:40–7:15/km · HR &lt; 148" }
        ]
      },
      {
        week: "W5",
        title: "Week 5（25/1 – 31/1）減量恢復 ＋ 5K 驗收測試週",
        focus: "跑量下修約 25% 讓身體超補償吸收，週日 31/1 進行 5K 測驗檢視 SUB 50 進度！",
        items: [
          { id: "jan-26", date: "26/1 (二)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 3, workout: "輕鬆恢復跑（純放鬆，檢視雙腿疲勞度）", target: "6:50–7:30/km · HR 128–140 bpm" },
          { id: "jan-27", date: "27/1 (三)", type: "Interval", pill: "pill-interval", optKey: "interval", defaultIdx: 0, workout: "減量輕間歇：熱身 1.5k ＋ 主課表 ＋ 緩和 1.5k", target: "4:15–4:25/km · 保持腳步輕快不力竭" },
          { id: "jan-29", date: "29/1 (五)", type: "Easy", pill: "pill-easy", optKey: "easy", defaultIdx: 2, workout: "賽前喚醒跑 ＋ 3×100m 加速跑（替代 Tempo 存體力）", target: "6:40–7:10/km · 輕鬆流汗即可" },
          { id: "jan-31", date: "31/1 (日)", type: "5K 測驗 / LSD", pill: "pill-test", optKey: "test", defaultIdx: 1, workout: "🌟 5K 驗收測驗（含熱身/緩和）或改跑輕鬆 LSD", target: "目標 5K &lt; 24:15（均速 4:50/km）即穩握 SUB 50！" }
        ]
      }
    ];

    let currentPlanFilter = "ALL";
    const STORAGE_KEY = "jan2027_plan_checks_v2";
    const DIST_STORAGE_KEY = "jan2027_plan_dists_v1";

    function loadPlanChecks() {
      const defaults = { "w1-1229": true, "w1-1230": true, "w1-0101": true };
      try {
        const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
        return Object.assign({}, defaults, saved);
      } catch {
        return defaults;
      }
    }

    function savePlanChecks(obj) {
      try { localStorage.setItem(STORAGE_KEY, JSON.stringify(obj)); } catch {}
    }

    function loadPlanDists() {
      try {
        return JSON.parse(localStorage.getItem(DIST_STORAGE_KEY) || "{}");
      } catch {
        return {};
      }
    }

    function savePlanDists(obj) {
      try { localStorage.setItem(DIST_STORAGE_KEY, JSON.stringify(obj)); } catch {}
    }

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

      let totalItems = 0, doneItems = 0;
      let totalPlannedKm = 0, totalDoneKm = 0;

      JAN_PLAN.forEach(w => w.items.forEach(it => {
        const opts = DIST_OPTIONS[it.optKey];
        const km = opts[getSelectedIdx(it, dists)].km;
        totalItems++;
        totalPlannedKm += km;
        if (checks[it.id]) {
          doneItems++;
          totalDoneKm += km;
        }
      }));

      const pct = Math.round((doneItems / totalItems) * 100);
      document.getElementById("planProgressText").textContent = `1 月課表進度：已完成 ${doneItems} / ${totalItems} 課（${pct}%）`;
      document.getElementById("planBarFill").style.width = `${pct}%`;
      document.getElementById("planTotalKmText").textContent = `計畫總跑量：${totalPlannedKm.toFixed(1)} km ｜ 已完成：${totalDoneKm.toFixed(1)} km`;

      const container = document.getElementById("janPlanContainer");
      const weeksToShow = currentPlanFilter === "ALL" ? JAN_PLAN : JAN_PLAN.filter(w => w.week === currentPlanFilter);

      container.innerHTML = weeksToShow.map(w => {
        let weekKm = 0, weekDoneKm = 0, weekDoneCnt = 0;
        const rowsHtml = w.items.map(it => {
          const isDone = !!checks[it.id];
          const opts = DIST_OPTIONS[it.optKey];
          const selIdx = getSelectedIdx(it, dists);
          const km = opts[selIdx].km;
          weekKm += km;
          if (isDone) {
            weekDoneKm += km;
            weekDoneCnt++;
          }
          const optionsHtml = opts.map((o, idx) =>
            `<option value="${idx}" ${idx === selIdx ? "selected" : ""}>${o.label}</option>`
          ).join("");

          return `
            <div class="plan-row ${isDone ? "completed" : ""}">
              <div><input type="checkbox" class="plan-check" ${isDone ? "checked" : ""} onchange="togglePlanItem('${it.id}')" /></div>
              <div style="font-weight:700;">${it.date}</div>
              <div><span class="type-pill ${it.pill}">${it.type}</span></div>
              <div class="plan-workout">${it.workout}</div>
              <div style="color:var(--text-muted);font-size:12.5px;">${it.target}</div>
              <div>
                <select class="dist-select" aria-label="選擇距離" onchange="changePlanDist('${it.id}', this.value)">
                  ${optionsHtml}
                </select>
              </div>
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

    function fmtPace(sec, type) {
      if (!sec) return "--";
      const m = Math.floor(sec / 60);
      const s = Math.round(sec % 60);
      const unit = type === "Rowing" ? "/500m" : "/km";
      return `${m}:${String(s).padStart(2,'0')}${unit}`;
    }

    // --- 1. Calendar Heatmap (2026-01-01 to 2027-01-03) ---
    function buildHeatmap() {
      const byDay = {};
      RAW_DATA.forEach(r => {
        const d = r.date.slice(0, 10);
        if (!byDay[d]) byDay[d] = [];
        byDay[d].push(r);
      });

      const grid = document.getElementById("hmGrid");
      const monthsEl = document.getElementById("hmMonths");
      grid.innerHTML = "";
      monthsEl.innerHTML = "";

      const start = new Date(2026, 0, 1);
      const startDow = (start.getDay() + 6) % 7;
      const end = new Date(2027, 0, 3);

      for (let i = 0; i < startDow; i++) {
        const empty = document.createElement("div");
        empty.style.visibility = "hidden";
        grid.appendChild(empty);
      }

      const monthCols = {};
      let colIdx = 0;
      let cellIdx = startDow;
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
          const types = [...new Set(list.map(x => x.type))];
          if (types.length > 1 || list.length >= 2) {
            cell.style.background = types.length > 1 ? "#f43f5e" : SPORT_COLORS[types[0]];
            if (list.length >= 2 && types.length === 1) {
              cell.style.boxShadow = `0 0 0 1.5px #f43f5e inset`;
            }
          } else {
            cell.style.background = SPORT_COLORS[types[0]];
          }
          const totalDist = list.reduce((a, b) => a + b.dist_km, 0);
          const totalDur = list.reduce((a, b) => a + b.duration_sec, 0);
          const totalCal = list.reduce((a, b) => a + (b.calories || 0), 0);

          cell.addEventListener("mousemove", e => {
            tooltip.innerHTML = `
              <div style="font-weight:700;margin-bottom:4px;">${fmtDM(iso, true)}（共 ${list.length} 次）</div>
              ${list.map(x => `<div>• ${SPORT_LABELS[x.type]}：<strong>${x.dist_km.toFixed(2)} km</strong> · ${fmtDuration(x.duration_sec)}</div>`).join("")}
              <div style="margin-top:5px;padding-top:5px;border-top:1px solid rgba(255,255,255,0.15);color:#cbd5e1;font-size:11.5px;">
                合計 ${totalDist.toFixed(2)} km · ${fmtDuration(totalDur)}${totalCal ? ` · ${totalCal} kcal` : ""}
              </div>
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

      for (let c = 0; c <= colIdx; c++) {
        const sp = document.createElement("span");
        sp.textContent = monthCols[c] || "";
        monthsEl.appendChild(sp);
      }
    }

    // --- 2. Monthly Chart (2026-03 to 2027-01) ---
    let monthlyChartInstance = null;
    let currentMonthlyMetric = "dist";
    const MONTH_KEYS = ["2026-03","2026-04","2026-05","2026-06","2026-07","2026-08","2026-09","2026-10","2026-11","2026-12","2027-01"];
    const MONTH_LABELS = ["26/3月","4月","5月","6月","7月","8月","9月","10月","11月","12月","27/1月"];

    function getThemeColors() {
      const isLight = document.documentElement.getAttribute("data-theme") === "light";
      return {
        text: isLight ? "#475569" : "#94a3b8",
        grid: isLight ? "rgba(15,23,42,0.07)" : "rgba(148,163,184,0.12)"
      };
    }

    function updateMonthlyChart(metric, btnEl) {
      currentMonthlyMetric = metric;
      if (btnEl) {
        btnEl.parentElement.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        btnEl.classList.add("active");
      }
      const types = ["Rowing", "Running", "Trail Running", "Hiking"];
      const tc = getThemeColors();

      const datasets = types.map(t => {
        const data = MONTH_KEYS.map(ym => {
          const rows = RAW_DATA.filter(r => r.ym === ym && r.type === t);
          if (metric === "dist") return +rows.reduce((a, b) => a + b.dist_km, 0).toFixed(2);
          if (metric === "dur") return +(rows.reduce((a, b) => a + b.duration_sec, 0) / 3600).toFixed(2);
          if (metric === "cal") return rows.reduce((a, b) => a + (b.calories || 0), 0);
          return rows.length;
        });
        return {
          label: SPORT_LABELS[t],
          data,
          backgroundColor: SPORT_COLORS[t],
          borderRadius: 5,
          maxBarThickness: 34
        };
      });

      const unitMap = { dist: "km", dur: "小時", cal: "kcal", count: "次" };

      if (monthlyChartInstance) monthlyChartInstance.destroy();
      monthlyChartInstance = new Chart(document.getElementById("monthlyChart"), {
        type: "bar",
        data: { labels: MONTH_LABELS, datasets },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: { mode: "index", intersect: false },
          plugins: {
            legend: { position: "bottom", labels: { color: tc.text, boxWidth: 12, padding: 14 } },
            tooltip: {
              callbacks: {
                footer: items => {
                  const sum = items.reduce((a, b) => a + b.parsed.y, 0);
                  return `當月合計：${metric === "count" || metric === "cal" ? Math.round(sum).toLocaleString() : sum.toFixed(2)} ${unitMap[metric]}`;
                }
              }
            }
          },
          scales: {
            x: { stacked: true, ticks: { color: tc.text }, grid: { display: false } },
            y: { stacked: true, ticks: { color: tc.text }, grid: { color: tc.grid }, title: { display: true, text: unitMap[metric], color: tc.text } }
          }
        }
      });
    }

    // --- 3. Activity Mix Donut ---
    let mixChartInstance = null;
    let currentMixMetric = "dist";

    function updateMixChart(metric, btnEl) {
      currentMixMetric = metric;
      if (btnEl) {
        btnEl.parentElement.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
        btnEl.classList.add("active");
      }
      const types = ["Rowing", "Running", "Trail Running", "Hiking"];
      const unitMap = { dist: "km", dur: "hr", cal: "kcal", count: "次" };
      const values = types.map(t => {
        const rows = RAW_DATA.filter(r => r.type === t);
        if (metric === "dist") return +rows.reduce((a, b) => a + b.dist_km, 0).toFixed(2);
        if (metric === "dur") return +(rows.reduce((a, b) => a + b.duration_sec, 0) / 3600).toFixed(2);
        if (metric === "cal") return rows.reduce((a, b) => a + (b.calories || 0), 0);
        return rows.length;
      });
      const total = values.reduce((a, b) => a + b, 0);

      if (mixChartInstance) mixChartInstance.destroy();
      mixChartInstance = new Chart(document.getElementById("mixChart"), {
        type: "doughnut",
        data: {
          labels: types.map(t => SPORT_LABELS[t]),
          datasets: [{
            data: values,
            backgroundColor: types.map(t => SPORT_COLORS[t]),
            borderWidth: 0,
            hoverOffset: 8
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: "66%",
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: ctx => {
                  const pct = ((ctx.parsed / total) * 100).toFixed(1);
                  const val = (metric === "cal" || metric === "count") ? ctx.parsed.toLocaleString() : ctx.parsed.toFixed(1);
                  return ` ${ctx.label}: ${val} ${unitMap[metric]} (${pct}%)`;
                }
              }
            }
          }
        }
      });

      const listEl = document.getElementById("sportBreakdown");
      listEl.innerHTML = types.map((t, i) => {
        const pct = ((values[i] / total) * 100).toFixed(1);
        const val = (metric === "cal" || metric === "count") ? values[i].toLocaleString() : values[i].toFixed(1);
        return `
          <div class="sport-row">
            <div class="sport-left">
              <span class="legend-dot" style="background:${SPORT_COLORS[t]}"></span>
              ${SPORT_LABELS[t]}
            </div>
            <div class="sport-right">
              <strong>${val} ${unitMap[metric]}</strong>
              <small>${pct}%</small>
            </div>
          </div>
        `;
      }).join("");
    }

    // --- 4. Running Progression Chart ---
    let runningChartInstance = null;

    function buildRunningChart() {
      const runs = RAW_DATA.filter(r => r.type === "Running" && r.pace_sec);
      const labels = runs.map(r => fmtDM(r.date));
      const pacesMin = runs.map(r => +(r.pace_sec / 60).toFixed(2));
      const hrs = runs.map(r => r.avg_hr);
      const radii = runs.map(r => Math.max(4, Math.min(11, r.dist_km * 1.15)));
      const tc = getThemeColors();

      if (runningChartInstance) runningChartInstance.destroy();
      runningChartInstance = new Chart(document.getElementById("runningChart"), {
        type: "line",
        data: {
          labels,
          datasets: [
            {
              label: "平均配速 (min/km)",
              data: pacesMin,
              borderColor: "#38bdf8",
              backgroundColor: "rgba(56, 189, 248, 0.15)",
              yAxisID: "yPace",
              tension: 0.25,
              pointRadius: radii,
              pointBackgroundColor: runs.map(r => r.date.startsWith("2027") ? "#4ade80" : "#38bdf8"),
              borderWidth: 2.2
            },
            {
              label: "平均心率 (bpm)",
              data: hrs,
              borderColor: "#f43f5e",
              backgroundColor: "rgba(244, 63, 94, 0.1)",
              yAxisID: "yHR",
              tension: 0.25,
              borderDash: [5, 4],
              pointRadius: 3.5,
              borderWidth: 2,
              spanGaps: true
            }
          ]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          interaction: { mode: "index", intersect: false },
          plugins: {
            legend: { position: "bottom", labels: { color: tc.text, boxWidth: 12 } },
            tooltip: {
              callbacks: {
                title: items => {
                  const r = runs[items[0].dataIndex];
                  return `${fmtDM(r.date, true, true)} · ${r.dist_km.toFixed(2)} km`;
                },
                label: ctx => {
                  const r = runs[ctx.dataIndex];
                  if (ctx.datasetIndex === 0) return ` 配速：${fmtPace(r.pace_sec, "Running")}`;
                  return r.avg_hr ? ` 平均心率：${r.avg_hr} bpm (最高 ${r.max_hr})` : " 心率：無紀錄";
                }
              }
            }
          },
          scales: {
            x: { ticks: { color: tc.text, maxRotation: 45, autoSkip: true, maxTicksLimit: 12 }, grid: { display: false } },
            yPace: {
              type: "linear",
              position: "left",
              reverse: true,
              min: 3.5,
              max: 11,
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
              min: 110,
              max: 190,
              ticks: { color: "#f43f5e" },
              grid: { display: false },
              title: { display: true, text: "心率 (bpm)", color: "#f43f5e" }
            }
          }
        }
      });
    }

    // --- 5. Weekday x Time-of-Day Matrix ---
    function buildTimeMatrix() {
      const days = ["週一", "週二", "週三", "週四", "週五", "週六", "週日"];
      const slots = [
        { label: "早晨 06–11", min: 6, max: 11 },
        { label: "午間 12–16", min: 12, max: 16 },
        { label: "傍晚 17–19", min: 17, max: 19 },
        { label: "夜間 20–23", min: 20, max: 23 }
      ];
      const counts = slots.map(() => Array(7).fill(0));
      let maxVal = 1;

      RAW_DATA.forEach(r => {
        const sIdx = slots.findIndex(s => r.hour >= s.min && r.hour <= s.max);
        if (sIdx >= 0) {
          counts[sIdx][r.day_of_week]++;
          if (counts[sIdx][r.day_of_week] > maxVal) maxVal = counts[sIdx][r.day_of_week];
        }
      });

      let html = `<table class="matrix-table"><thead><tr><th>時段 \\ 星期</th>${days.map(d => `<th>${d}</th>`).join("")}</tr></thead><tbody>`;
      slots.forEach((s, si) => {
        html += `<tr><th style="text-align:left;white-space:nowrap;">${s.label}</th>`;
        for (let di = 0; di < 7; di++) {
          const v = counts[si][di];
          const alpha = v === 0 ? 0.06 : 0.22 + (v / maxVal) * 0.72;
          const bg = v === 0 ? "var(--bg-subtle)" : `rgba(45, 212, 191, ${alpha.toFixed(2)})`;
          const color = v / maxVal > 0.55 ? "#042f2e" : (v === 0 ? "var(--text-dim)" : "var(--text)");
          html += `<td><div class="matrix-cell" style="background:${bg};color:${color};display:flex;align-items:center;justify-content:center;">${v || "·"}</div></td>`;
        }
        html += `</tr>`;
      });
      html += `</tbody></table>`;
      document.getElementById("timeMatrix").innerHTML = html;
    }

    // --- 6. Activity Table ---
    let sortKey = "date";
    let sortAsc = false;

    function sortTable(key) {
      if (sortKey === key) sortAsc = !sortAsc;
      else { sortKey = key; sortAsc = false; }
      renderTable();
    }

    function renderTable() {
      const fType = document.getElementById("filterType").value;
      const fMonth = document.getElementById("filterMonth").value;
      const q = document.getElementById("searchBox").value.trim().toLowerCase();

      let rows = RAW_DATA.filter(r => {
        if (fType !== "ALL" && r.type !== fType) return false;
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

      document.getElementById("tableCount").textContent = `顯示 ${rows.length} / ${RAW_DATA.length} 筆紀錄`;

      const tbody = document.getElementById("tableBody");
      tbody.innerHTML = rows.map(r => {
        const badgeClass = r.type === "Trail Running" ? "badge-Trail" : `badge-${r.type}`;
        const hrText = r.avg_hr ? `${r.avg_hr} / ${r.max_hr || "--"}` : "--";
        return `
          <tr>
            <td>${fmtDM(r.date, true, true)}</td>
            <td><span class="badge ${badgeClass}">${SPORT_LABELS[r.type]}</span></td>
            <td><strong>${r.dist_km.toFixed(2)}</strong></td>
            <td>${fmtDuration(r.duration_sec)}</td>
            <td>${fmtPace(r.pace_sec, r.type)}</td>
            <td>${r.calories ? r.calories.toLocaleString() : "--"}</td>
            <td>${hrText}</td>
            <td>${r.ascent_m ? r.ascent_m.toLocaleString() : "--"}</td>
            <td>${r.note ? `<span class="note-pill">${r.note}</span>` : ""}</td>
          </tr>
        `;
      }).join("");
    }

    // --- Theme Toggle ---
    function toggleTheme() {
      const root = document.documentElement;
      const isDark = root.getAttribute("data-theme") === "dark";
      root.setAttribute("data-theme", isDark ? "light" : "dark");
      document.getElementById("themeToggle").textContent = isDark ? "🌙 切換深色模式" : "☀️ 切換淺色模式";
      updateMonthlyChart(currentMonthlyMetric);
      updateMixChart(currentMixMetric);
      buildRunningChart();
    }

    // Init
    renderJanPlan();
    buildHeatmap();
    updateMonthlyChart("dist");
    updateMixChart("dist");
    buildRunningChart();
    buildTimeMatrix();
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
