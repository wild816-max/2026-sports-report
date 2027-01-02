import json
from datetime import datetime

BASE_DIR = r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report"

def fmt_dm(iso_dt, include_year=True, include_time=False):
    parts = iso_dt.split(" ")
    y, m, d = [int(x) for x in parts[0].split("-")]
    out = f"{d}/{m}/{y}" if include_year else f"{d}/{m}"
    if include_time and len(parts) > 1:
        out += f" {parts[1]}"
    return out

def fmt_dur(sec):
    s = int(round(sec))
    h, rem = divmod(s, 3600)
    m, rem = divmod(rem, 60)
    return f"{h}:{m:02d}:{rem:02d}" if h > 0 else f"{m}:{rem:02d}"

def fmt_pace(sec):
    if not sec:
        return "--"
    m, s = divmod(int(round(sec)), 60)
    return f"{m}:{s:02d}/km"

def hr_zone(hr):
    if not hr:
        return "--"
    if hr < 134: return "Z1"
    if hr < 148: return "Z2"
    if hr < 161: return "Z3"
    if hr < 175: return "Z4"
    return "Z5"

def classify_run(r):
    p = r.get("pace_sec")
    if not p: return "路跑"
    if p < 285: return "間歇速度"
    if p <= 345: return "Tempo/比賽"
    if p <= 390: return "穩態有氧"
    return "Easy/輕鬆"

def main():
    with open(f"{BASE_DIR}\\cleaned_data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    runs = [r for r in data if r["type"] == "Running"]
    runs.sort(key=lambda x: x["date"])
    main_runs = [r for r in runs if r["dist_km"] >= 2.0]
    latest_date = fmt_dm(runs[-1]["date"], include_year=True) if runs else "--"

    total_dist = sum(r["dist_km"] for r in runs)
    total_hr = sum(r["duration_sec"] for r in runs) / 3600
    hrs = [r["avg_hr"] for r in runs if r.get("avg_hr")]
    avg_hr = sum(hrs) / len(hrs) if hrs else 0
    cads = [r["cadence"] for r in runs if r.get("cadence")]
    avg_cad = sum(cads) / len(cads) if cads else 0

    # Monthly summary (Oct 2026 onwards)
    months = sorted(set(r["ym"] for r in runs if r["ym"] >= "2026-10"))
    month_rows = []
    for ym in months:
        m_all = [r for r in runs if r["ym"] == ym]
        m_main = [r for r in m_all if r["dist_km"] >= 2.0 and r.get("pace_sec")]
        dist = sum(r["dist_km"] for r in m_all)
        avg_p = sum(r["pace_sec"] for r in m_main) / len(m_main) if m_main else None
        m_hrs = [r["avg_hr"] for r in m_main if r.get("avg_hr")]
        avg_h = sum(m_hrs) / len(m_hrs) if m_hrs else None
        max_d = max((r["dist_km"] for r in m_main), default=0)
        month_rows.append(
            f"| {ym} | {len(m_all)} 次 ({len(m_main)} 主課) | {dist:.1f} km | {fmt_pace(avg_p)} | "
            f"{f'{round(avg_h)} bpm ({hr_zone(avg_h)})' if avg_h else '--'} | {max_d:.2f} km |"
        )

    # Recent 15 running sessions (newest first)
    recent_rows = []
    for r in reversed(runs[-15:]):
        hr_str = f"{r['avg_hr']} / {r['max_hr'] or '--'}" if r.get("avg_hr") else "--"
        temp_str = f"{r['min_temp']}–{r['max_temp']}°C" if r.get("min_temp") else "--"
        cad_str = f"{r['cadence']} spm" if r.get("cadence") else "--"
        recent_rows.append(
            f"| {fmt_dm(r['date'], True, True)} | {classify_run(r)} | {r['dist_km']:.2f} km | {fmt_dur(r['duration_sec'])} | "
            f"{fmt_pace(r.get('pace_sec'))} | {hr_str} ({hr_zone(r.get('avg_hr'))}) | "
            f"{cad_str} | {temp_str} | {r.get('note') or ''} |"
        )

    md = f"""# 🏃 個人跑步訓練檔案與進度報告（給 Gemini 教練參考）

> **資料更新日期**：{latest_date} ｜ **線上儀表板**：https://wild816-max.github.io/2026-sports-report/  
> **使用說明**：此文件整理我的體能基準、Garmin 心率區間、10K 進階目標、8 週 SUB 50 課表與近期訓練數據，供你了解我的現況並協助微調課表與覆盤。

---

## 1. 跑者基本檔案與訓練偏好

- **主要紀錄裝置**：Garmin 手錶（自動同步至 Strava），日期習慣使用 **`日/月` 格式**（例如 `3/1` = 1月3日）。
- **體能背景**：
  - 2026 上半年（3–6 月）以低衝擊有氧划船（23 次 / 166.3 km）與越野跑（3 次 / 爬升 1,778 m）打底；7–9 月休整；10 月起全面專注路跑。
  - 截至 {latest_date} 累計路跑：**{len(runs)} 次**（主課表 ≥2 km 共 {len(main_runs)} 次）、總距離 **{total_dist:.1f} km**、總時長 **{total_hr:.1f} 小時**、平均心率 **{round(avg_hr)} bpm**、平均步頻 **{round(avg_cad)} spm**。
- **固定訓練結構（每週 4 練，高強度不連續）**：
  - **週二**：Easy（Zone 2 輕鬆跑）
  - **週三**：Interval（間歇跑 — **固定只用 `400m`、`800m` 或 `1000m`，不用 500m**）
  - **週五**：Tempo（節奏跑，搭配熱身＋主課表＋緩和三段式紀錄）
  - **週日**：LSD（Zone 2 長距離有氧）
  - **週一、四、六**：休息／恢復
- **數據解讀重要備註**：
  - 我習慣用**「同類課表對比配速 vs 心率」**（Tempo 比 Tempo、Easy 比 Easy、Interval 比 Interval）檢視進步。
  - **低溫光學心率誤差提醒**：冬天氣溫低（如 `1/1` 16–19°C）時，Garmin 腕式光學心率可能低估約 8–15 bpm（例如 `1/1` Tempo 5:02/km 錶記 149 bpm，體感實際應在 Z3 上緣～Z4）。因此冬天強度課以**配速＋體感為主**，Easy/LSD 搭配**講話測試**。

---

## 2. Garmin 官方心率區間（HRR % 儲備心率法）

- **靜止心率 (RHR)**：`54 bpm` ｜ **最大心率 (Max HR)**：`188 bpm`

| 心率區間 | HRR % | 心率範圍 (bpm) | 對應課表與訓練配速參考 |
|---|---:|---|---|
| **Z1 恢復** | 50–60% | `121 – 134` | 熱身、緩和、極輕鬆恢復跑 |
| **Z2 有氧打底** | 60–70% | **`134 – 148`** | **Easy / LSD**（`6:30 – 7:20 /km` ＋ 講話測試） |
| **Z3 有氧節奏** | 70–80% | `148 – 161` | 馬拉松配速感、Tempo 前段過渡 |
| **Z4 乳酸閾值** | 80–90% | **`161 – 175`** | **Tempo / 10K 實戰**（`4:55 – 5:05 /km`） |
| **Z5 最大攝氧** | 90–100% | **`175 – 188`** | **Interval 間歇**（`4:15 – 4:45 /km`，配速為主） |

---

## 3. 10 公里實戰 PB 與三階段目標

### 🏅 目前 10K 實戰 PB 基準
- **27/12/2026 賽事紀錄**：賽道實測 `9.82 km` 用時 **`53:29`**（均速 `5:27/km`，平均心率 `158 bpm` / 最高 `182 bpm`，步頻 `173 spm`）。
- **依等速推算滿 10.00 km PB**：**`54:28`**。

### 🎯 10K 進階路線圖
| 階段 | 時程 | 目標成績 | 目標均速 | 與目前 PB (54:28) 差距 |
|---|---|---|---|---|
| **短期目標** | 2027 年上半年（目前執行 8 週課表，目標日 `21/2`） | **SUB 50** | `5:00 /km` | `-4:28`（-27 秒/km） |
| **中期目標** | 2028 年上半年 | **SUB 45** | `4:30 /km` | `-9:28`（-57 秒/km） |
| **長期目標** | 40 歲前 | **SUB 40** | `4:00 /km` | `-14:28`（-1 分 27 秒/km） |

### 🏆 其他關鍵速度／耐力參考
- **最快間歇速度**：`18/11/2026` 2.04 km @ **`4:04/km`**（步頻 182 spm）；`23/12/2026` 4.01 km @ **`4:08/km`**。
- **最新結構化 Tempo**：`1/1/2027` 4.05 km @ **`5:02/km`**（步頻 179 spm、步幅 1.11 m，錶記 149 bpm，冷天實感約 Z3–Z4）。

---

## 4. 目前執行中：8 週 SUB 50 專項課表（28/12 – 21/2）

> 結構：3 週建量 → W4 減量恢復（Deload）→ W5–W6 巔峰專項 → W7–W8 兩週賽前減量（Taper）＋ `21/2` 10K 實戰日。  
> 註：W5–W6 若雙腿疲勞，原則為**優先縮減 Easy 跑 1–2 km，保住 Interval / Tempo / LSD 三大主課**。

| 週次 | 日期 | 週二 Easy (Z2) | 週三 Interval（純 400/800/1000） | 週五 Tempo（5:00/km） | 週日 LSD / 目標日 | 預計週跑量 |
|---|---|---|---|---|---|---:|
| **W1 基準** | 28/12–3/1 | ✅ 4.5 km（已完成） | ✅ 6.0 km（已完成） | ✅ 主課 4.05k（實測 6.3 km） | 10.0 km (Z2: 134–148) | **26.8 km** |
| **W2 加量** | 4/1–10/1 | 5.5 km | **8×400m** @ 4:15–4:25（總 6.5k） | 主課 4.5k（總 7.0k） | 11.0 km (Z2) | **30.0 km** |
| **W3 推進** | 11/1–17/1 | 6.5 km ＋ 4×80m | **5×800m** @ 4:35–4:45（總 7.0k） | 主課 5.0k（總 8.0k） | 12.0 km (Z2) | **33.5 km** |
| **W4 減量** | 18/1–24/1 | 5.0 km (Z1–Z2) | **5×400m** 輕快（總 5.5k） | 主課 4.0k（總 6.0k） | 10.0 km (Z2) | **26.5 km** |
| **W5 強化** | 25/1–31/1 | 7.0 km（疲勞可縮） | **5×1000m** @ 4:45（總 8.0k） | 主課 5.5k（總 8.0k） | 13.0 km (Z2) | **36.0 km** |
| **W6 巔峰** | 1/2–7/2 | 7.5 km（疲勞可縮） | **6×1000m** @ 4:45（總 8.5k） | 主課 6.0k / 2×3k（總 9.5k） | 14.0 km (末 2k 微加速) | **39.5 km** |
| **W7 減量** | 8/2–14/2 | 6.5 km | **4×1000m** @ 4:45 留餘力（總 7.0k） | 主課 4.0k（總 7.0k） | 11.0 km (Z2) | **31.5 km** |
| **W8 目標日** | 15/2–21/2 | 5.0 km | *(週四)* 喚醒 **3×400m** @ 5:00（4.5k） | *(週五六全休)* | 🏆 **21/2 10K SUB 50**（含熱身緩和 13k） | **22.5 km** |

---

## 5. 近期月度跑量與進度統計

| 月份 | 次數（主課表） | 月總跑量 | 主課表平均配速 | 主課表平均心率 | 單次最長距離 |
|---|---:|---:|---:|---:|---:|
{chr(10).join(month_rows)}

---

## 6. 最近 15 筆路跑明細（由新到舊）

| 日期時間 | 課表強度 | 距離 | 時長 | 配速 | 平均/最高心率 (區間) | 步頻 | 氣溫 | 備註 |
|---|---|---:|---:|---:|---|---:|---|---|
{chr(10).join(recent_rows)}
"""

    out_path = f"{BASE_DIR}\\TRAINING_CONTEXT.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Generated {out_path} ({len(md):,} chars)")

if __name__ == "__main__":
    main()
