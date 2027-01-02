import csv
import glob
import json
import os
import subprocess
import sys
from datetime import datetime

BASE_DIR = r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report"
DOWNLOADS_DIR = os.path.join(os.path.expanduser("~"), "Downloads")
CLEANED_JSON = os.path.join(BASE_DIR, "cleaned_data.json")

def parse_hms(s):
    if not s or s.strip() in ("--", "--:--:--", ""):
        return 0.0
    s = s.strip()
    parts = s.split(":")
    try:
        if len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
        elif len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])
    except ValueError:
        return 0.0
    return 0.0

def parse_pace(s):
    if not s or s.strip() in ("--", ""):
        return None
    s = s.strip()
    if ":" in s:
        parts = s.split(":")
        try:
            return int(parts[0]) * 60 + int(float(parts[1]))
        except ValueError:
            return None
    try:
        # Handle km/h fallback (e.g. 5.9 km/h)
        kmh = float(s)
        if kmh > 0:
            return round(3600 / kmh)
    except ValueError:
        pass
    return None

def parse_int(s):
    if not s or s.strip() in ("--", ""):
        return None
    try:
        return int(float(s.strip().replace(",", "").replace("'", "")))
    except ValueError:
        return None

def parse_float(s):
    if not s or s.strip() in ("--", ""):
        return None
    try:
        return float(s.strip().replace(",", "").replace('"', "").replace("'", ""))
    except ValueError:
        return None

def parse_date(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%m/%d/%Y %H:%M", "%m/%d/%Y %H:%M:%S", "%d/%m/%Y %H:%M"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None

def find_latest_csv():
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        return sys.argv[1]
    patterns = [
        os.path.join(DOWNLOADS_DIR, "Activities*.csv"),
        os.path.join(DOWNLOADS_DIR, "activities*.csv"),
        os.path.join(BASE_DIR, "Activities*.csv"),
    ]
    candidates = []
    for p in patterns:
        candidates.extend(glob.glob(p))
    if not candidates:
        return None
    return max(candidates, key=os.path.getmtime)

def main():
    csv_path = find_latest_csv()
    if not csv_path:
        print(f"找不到 Garmin CSV 檔案！請先從 Garmin Connect 匯出 Activities.csv 到 {DOWNLOADS_DIR}")
        sys.exit(1)

    print(f"讀取 CSV：{csv_path}")

    with open(CLEANED_JSON, "r", encoding="utf-8") as f:
        existing = json.load(f)

    # Dedup key: (YYYY-MM-DD HH:MM, type)
    existing_keys = {(r["date"], r["type"]): r for r in existing}
    added = 0

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            act_type = (row.get("Activity Type") or "").strip()
            if not act_type:
                continue
            dt = parse_date(row.get("Date") or "")
            if not dt:
                continue
            date_iso = dt.strftime("%Y-%m-%d %H:%M")
            key = (date_iso, act_type)
            if key in existing_keys:
                continue

            dist = parse_float(row.get("Distance"))
            if dist is None:
                continue
            if act_type == "Rowing" and dist > 100:
                dist = round(dist / 1000.0, 3)
            else:
                dist = round(dist, 3)

            dur_sec = parse_hms(row.get("Time"))
            elapsed_sec = parse_hms(row.get("Elapsed Time"))
            # Fix Excel MM:SS.0 hour truncation if elapsed > dur + 1800
            if act_type == "Rowing" and elapsed_sec > dur_sec + 1800:
                dur_sec = elapsed_sec

            pace_sec = parse_pace(row.get("Avg Pace") or row.get("Avg Speed"))
            cal = parse_int(row.get("Calories"))
            avg_hr = parse_int(row.get("Avg HR"))
            max_hr = parse_int(row.get("Max HR"))
            cad = parse_int(row.get("Avg Run Cadence") or row.get("Avg Bike Cadence"))
            ascent = parse_int(row.get("Total Ascent"))
            steps = parse_int(row.get("Steps"))
            strokes = parse_int(row.get("Total Strokes"))
            min_t = parse_int(row.get("Min Temp"))
            max_t = parse_int(row.get("Max Temp"))

            rec = {
                "row": 1000 + added,
                "type": act_type,
                "date": date_iso,
                "year": dt.year,
                "month": dt.month,
                "ym": dt.strftime("%Y-%m"),
                "day_of_week": dt.weekday(),
                "hour": dt.hour,
                "dist_km": dist,
                "calories": cal,
                "duration_sec": round(dur_sec, 1),
                "avg_hr": avg_hr,
                "max_hr": max_hr,
                "cadence": cad,
                "pace_sec": pace_sec,
                "ascent_m": ascent,
                "steps": steps,
                "strokes": strokes,
                "min_temp": min_t,
                "max_temp": max_t,
                "note": ""
            }
            existing.append(rec)
            existing_keys[key] = rec
            added += 1
            print(f"  + 新增：{date_iso} | {act_type} | {dist} km | 配速 {pace_sec or '--'}s | HR {avg_hr or '--'}")

    if added == 0:
        print("沒有發現新的訓練紀錄（全部已存在於資料庫中）。仍將重新確認網頁與 Markdown 檔案。")
    else:
        existing.sort(key=lambda x: x["date"])
        with open(CLEANED_JSON, "w", encoding="utf-8") as f:
            json.dump(existing, f, ensure_ascii=False, indent=2)
        print(f"成功合併 {added} 筆新紀錄！目前累計 {len(existing)} 筆。")

    print("\n1. 重建 index.html ...")
    subprocess.run([sys.executable, os.path.join(BASE_DIR, "build_html.py")], check=True)

    print("\n2. 重建 TRAINING_CONTEXT.md（給 Gemini 溝通專用）...")
    subprocess.run([sys.executable, os.path.join(BASE_DIR, "build_markdown.py")], check=True)

    print("\n3. 推送更新到 GitHub Pages ...")
    subprocess.run([sys.executable, os.path.join(BASE_DIR, "deploy_github.py")], check=True)

    print("\n✅ 全部更新完成！約 30–60 秒後重新整理網頁即可看到最新進度。")

if __name__ == "__main__":
    main()
