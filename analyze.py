import json
from datetime import datetime
from collections import defaultdict

# All 62 records from Activities (2) (Rows 2-63), cleaned with exact values
# Format: (row_num, type, date_str, dist_km, cal, duration_sec, avg_hr, max_hr, cadence, pace_sec_per_unit, ascent_m, steps, strokes, min_temp, max_temp, note)
# Note on pace_sec_per_unit:
#   Running / Trail Running / Hiking: seconds per km
#   Rowing: seconds per 500m

def parse_hms(s):
    parts = s.split(':')
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    elif len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])
    return 0.0

def parse_pace(s):
    if not s or s == '--':
        return None
    if ':' in s:
        parts = s.split(':')
        return int(parts[0]) * 60 + int(parts[1])
    return None

raw_records = [
    # Running (Jan 2027 - New)
    (102, "Running", "2027-01-01 22:12", 1.01, 69, parse_hms("07:41.4"), 141, 151, 164, parse_pace("7:38"), 4, 1274, None, 16, 17, "緩和跑 Cool-down"),
    (103, "Running", "2027-01-01 21:47", 4.05, 220, parse_hms("0:20:23"), 149, 159, 179, parse_pace("5:02"), 14, 3642, None, 16, 19, "Tempo 主課表（16–19°C 冷天光學心率或偏低）"),
    (104, "Running", "2027-01-01 21:35", 1.27, 75, parse_hms("07:42.1"), 139, 155, 174, parse_pace("6:05"), 4, 1344, None, 20, 23, "熱身跑 Warm-up"),

    # Running (Dec 2026)
    (2, "Running", "2026-12-30 16:41", 5.06, None, parse_hms("0:51:14"), None, None, None, round(3600/5.9), 4, None, None, None, None, "Speed 5.9 km/h"),
    (3, "Running", "2026-12-30 16:20", 0.98, None, parse_hms("0:06:55"), None, None, None, round(3600/8.5), 3, None, None, None, None, "Speed 8.5 km/h"),
    (4, "Running", "2026-12-29 21:35", 4.01, 244, parse_hms("0:31:46"), 132, 144, 162, parse_pace("7:56"), 27, 5176, None, 18, 22, ""),
    (5, "Running", "2026-12-29 21:25", 0.47, 29, parse_hms("03:20.6"), 124, 136, 166, parse_pace("7:09"), None, 556, None, 23, 25, ""),
    (6, "Running", "2026-12-27 08:30", 9.82, 599, parse_hms("0:53:29"), 158, 182, 173, parse_pace("5:27"), 77, 9222, None, 13, 21, "🏅 10K 賽事 PB（9.82k 53:29｜推算 10K 54:28）"),
    (7, "Running", "2026-12-27 07:45", 2.02, 139, parse_hms("0:12:59"), 152, 159, 174, parse_pace("6:26"), 14, 2256, None, 14, 20, ""),
    (8, "Running", "2026-12-24 20:01", 5.02, 324, parse_hms("0:39:37"), 139, 152, 162, parse_pace("7:54"), 157, 6426, None, 23, 25, ""),
    (9, "Running", "2026-12-23 17:45", 0.97, 75, parse_hms("06:31.2"), 165, 176, 164, parse_pace("6:43"), 2, 1086, None, 24, 25, ""),
    (10, "Running", "2026-12-23 16:56", 4.01, 197, parse_hms("0:16:36"), 162, 188, 171, parse_pace("4:08"), 21, 2890, None, 24, 25, "間歇/速度訓練"),
    (11, "Running", "2026-12-23 16:42", 1.00, 62, parse_hms("05:53.9"), 143, 155, 168, parse_pace("5:54"), None, 1002, None, 24, 25, ""),
    (12, "Running", "2026-12-20 09:06", 4.60, 313, parse_hms("0:27:50"), 157, 172, 167, parse_pace("6:03"), 41, 4638, None, 15, 23, ""),

    # Running (Nov 2026)
    (13, "Running", "2026-11-28 18:06", 3.06, 207, parse_hms("0:18:28"), 154, 165, 170, parse_pace("6:02"), 19, 3142, None, 21, 23, ""),
    (14, "Running", "2026-11-28 17:52", 1.22, 76, parse_hms("07:32.2"), 139, 154, 170, parse_pace("6:10"), 4, 1274, None, 23, 24, ""),
    (15, "Running", "2026-11-23 10:44", 5.21, 375, parse_hms("0:40:01"), 146, 153, 166, parse_pace("7:41"), 60, 6630, None, 25, 26, ""),
    (16, "Running", "2026-11-23 10:33", 0.91, 63, parse_hms("06:16.1"), 142, 158, 172, parse_pace("6:53"), 5, 1078, None, 25, 26, ""),
    (17, "Running", "2026-11-22 10:37", 2.15, 148, parse_hms("0:11:58"), 162, 177, 177, parse_pace("5:34"), 13, 2124, None, 23, 25, ""),
    (18, "Running", "2026-11-22 10:28", 1.10, 74, parse_hms("06:56.3"), 142, 153, 172, parse_pace("6:17"), 6, 1204, None, 24, 28, ""),
    (19, "Running", "2026-11-18 21:55", 2.04, 73, parse_hms("08:18.2"), 133, 167, 182, parse_pace("4:04"), 8, 1516, None, 22, 23, "間歇/速度訓練"),
    (20, "Running", "2026-11-18 21:39", 1.09, 70, parse_hms("06:59.4"), 134, 143, 174, parse_pace("6:25"), 6, 1224, None, 24, 26, ""),
    (21, "Running", "2026-11-14 17:20", 8.01, 587, parse_hms("0:50:08"), 159, 177, 171, parse_pace("6:15"), 37, 8592, None, 25, 26, ""),
    (22, "Running", "2026-11-14 17:10", 1.05, 63, parse_hms("06:23.8"), 134, 151, 172, parse_pace("6:07"), 5, 1110, None, 26, 27, ""),
    (23, "Running", "2026-11-11 17:38", 4.13, 181, parse_hms("0:17:56"), 147, 168, 170, parse_pace("4:21"), 14, 3056, None, 22, 23, "間歇/速度訓練"),
    (24, "Running", "2026-11-11 17:15", 1.01, 67, parse_hms("06:36.5"), 140, 155, 160, parse_pace("6:33"), 2, 1072, None, 24, 25, ""),
    (25, "Running", "2026-11-11 16:59", 0.42, 25, parse_hms("02:32.6"), 139, 158, 168, parse_pace("6:03"), 2, 442, None, 25, 26, ""),
    (26, "Running", "2026-11-09 22:09", 6.02, 425, parse_hms("0:41:10"), 150, 164, 163, parse_pace("6:50"), 283, 6700, None, 19, 25, "爬坡跑"),
    (27, "Running", "2026-11-07 22:52", 5.02, 318, parse_hms("0:28:36"), 155, 179, 166, parse_pace("5:42"), 126, 4736, None, 25, 28, ""),
    (28, "Running", "2026-11-01 23:05", 4.20, 273, parse_hms("0:32:30"), 136, 149, 160, parse_pace("7:44"), 111, 5204, None, 28, 29, ""),

    # Running (Oct 2026)
    (29, "Running", "2026-10-28 22:46", 4.01, 274, parse_hms("0:24:45"), 158, 179, 164, parse_pace("6:10"), 103, 4058, None, 26, 30, ""),
    (30, "Running", "2026-10-12 22:08", 2.32, 143, parse_hms("0:13:00"), 158, 173, 167, parse_pace("5:36"), 23, 2154, None, 27, 29, ""),
    (31, "Running", "2026-10-10 10:27", 2.60, 207, parse_hms("0:15:37"), 178, 197, 164, parse_pace("6:00"), 46, 2560, None, 29, 31, "全年最高心率 197"),
    (32, "Running", "2026-10-10 09:49", 1.68, 105, parse_hms("09:59.3"), 149, 168, 165, parse_pace("5:57"), 20, 1646, None, 28, 30, ""),

    # Spring / Early Summer (Mar - Jun 2026)
    (33, "Rowing", "2026-06-14 09:41", 9.385, 792, parse_hms("2:07:07"), 127, 181, None, parse_pace("6:46"), None, None, 1555, 29, 32, ""),
    (34, "Rowing", "2026-06-11 19:37", 5.771, 551, parse_hms("1:08:02"), 135, 174, None, parse_pace("5:54"), None, None, 1162, 27, 30, ""),
    (35, "Rowing", "2026-06-01 19:32", 4.773, 494, parse_hms("1:01:26"), 138, 178, None, parse_pace("6:26"), None, None, 886, 29, 30, ""),
    (36, "Rowing", "2026-05-28 19:56", 3.501, 339, parse_hms("0:38:54"), 137, 179, None, parse_pace("5:33"), None, None, 639, 30, 32, ""),
    # Row 37: Trail Running (column shifted, dist = 167.933 / 12.867 = 13.05 km)
    (37, "Trail Running", "2026-05-25 08:54", 13.05, 1183, parse_hms("2:47:56"), 134, 167, 104, parse_pace("12:52"), 436, 18446, None, 30, 34, "距離由時間/配速推算 (原欄位移位)"),
    # Row 38: Rowing (dist "860" -> 8.860 km from 18 laps & 1:49:19 @ 6:10/500m)
    (38, "Rowing", "2026-05-24 09:41", 8.860, 869, parse_hms("1:49:19"), 142, 185, None, parse_pace("6:10"), None, None, 1690, 30, 33, "距離由配速/圈數還原 8,860m"),
    (39, "Rowing", "2026-05-18 19:27", 5.314, 453, parse_hms("1:03:56"), 125, 157, None, parse_pace("6:01"), None, None, 1151, 25, 27, ""),
    (40, "Rowing", "2026-05-14 19:31", 6.002, 504, parse_hms("1:09:01"), 131, 182, None, parse_pace("5:45"), None, None, 876, 29, 30, ""),
    (41, "Running", "2026-05-12 21:26", 2.59, 195, parse_hms("0:26:25"), 121, 144, 126, parse_pace("10:13"), 114, 3426, None, 29, 30, ""),
    (42, "Rowing", "2026-05-11 22:14", 6.000, 705, parse_hms("1:30:00"), None, None, None, parse_pace("7:30"), None, None, None, None, None, ""),
    # Row 43: Trail Running (column shifted, dist = 247.10 / 16.15 = 15.30 km)
    (43, "Trail Running", "2026-05-10 09:05", 15.30, 1280, parse_hms("4:07:06"), 115, 172, 86, parse_pace("16:09"), 649, 23220, None, 25, 29, "距離由時間/配速推算 (原欄位移位)"),
    (44, "Rowing", "2026-05-07 19:41", 5.135, 368, parse_hms("1:07:06"), 115, 151, None, parse_pace("6:32"), None, None, 1067, 28, 30, ""),
    (45, "Running", "2026-05-06 21:01", 4.75, 311, parse_hms("0:40:13"), 135, 156, 159, parse_pace("8:28"), 63, 6430, None, 25, 27, ""),
    (46, "Rowing", "2026-05-04 19:31", 6.002, 450, parse_hms("1:06:12"), 125, 161, None, parse_pace("5:31"), None, None, 1241, 24, 26, ""),
    # Row 47: Trail Running (column shifted, dist = 142.017 / 15.10 = 9.41 km)
    (47, "Trail Running", "2026-05-03 09:11", 9.41, 1465, parse_hms("2:22:01"), 163, 187, 96, parse_pace("15:06"), 693, 15366, None, 29, 33, "距離由時間/配速推算 (原欄位移位)"),
    (48, "Hiking", "2026-05-02 16:02", 3.15, 257, parse_hms("1:02:08"), 99, 131, 67, parse_pace("19:45"), 98, 4730, None, 27, 30, ""),
    (49, "Rowing", "2026-04-30 19:32", 10.096, 662, parse_hms("1:35:36"), 136, 182, None, parse_pace("4:44"), None, None, 1782, 23, 28, ""),
    (50, "Running", "2026-04-28 21:49", 3.21, 218, parse_hms("0:18:07"), 171, 183, 166, parse_pace("5:39"), 28, 3020, None, 26, 29, ""),
    (51, "Rowing", "2026-04-16 19:35", 9.380, 633, parse_hms("1:14:05"), 147, 178, None, parse_pace("3:57"), None, None, 2243, 27, 30, ""),
    (52, "Rowing", "2026-04-13 19:30", 10.202, 721, parse_hms("1:32:00"), None, None, None, parse_pace("4:31"), None, None, None, None, None, "時長由配速/距離還原 1:32:00"),
    # Row 53: Hiking (column shifted, dist = 210.983 / 12.233 = 17.25 km)
    (53, "Hiking", "2026-04-12 08:31", 17.25, 1416, parse_hms("3:30:59"), None, None, None, parse_pace("12:14"), 350, None, None, None, None, "距離由時間/配速推算 (原欄位移位)"),
    (54, "Rowing", "2026-04-09 19:44", 9.500, 666, parse_hms("1:25:00"), None, None, None, parse_pace("4:28"), None, None, None, None, None, ""),
    (55, "Rowing", "2026-04-07 08:34", 10.178, 1114, parse_hms("2:22:18"), None, None, None, parse_pace("6:59"), None, None, None, None, None, ""),
    (56, "Rowing", "2026-04-02 19:46", 8.000, 705, parse_hms("1:30:00"), None, None, None, parse_pace("5:38"), None, None, None, None, None, ""),
    (57, "Rowing", "2026-03-30 19:50", 8.000, 627, parse_hms("1:20:00"), None, None, None, parse_pace("5:00"), None, None, None, None, None, ""),
    (58, "Rowing", "2026-03-26 19:51", 8.000, 627, parse_hms("1:20:00"), None, None, None, parse_pace("5:00"), None, None, None, None, None, ""),
    (59, "Rowing", "2026-03-23 19:33", 8.000, 627, parse_hms("1:20:00"), None, None, None, parse_pace("5:00"), None, None, None, None, None, ""),
    (60, "Rowing", "2026-03-15 13:58", 0.200, 7, parse_hms("0:00:51"), None, None, None, parse_pace("2:08"), None, None, None, None, None, "200m 衝刺"),
    (61, "Rowing", "2026-03-12 20:02", 8.000, 627, parse_hms("1:20:00"), None, None, None, parse_pace("5:00"), None, None, None, None, None, ""),
    (62, "Rowing", "2026-03-05 20:04", 8.000, 587, parse_hms("1:15:00"), None, None, None, parse_pace("4:41"), None, None, None, None, None, ""),
    (63, "Rowing", "2026-03-03 20:05", 8.000, 627, parse_hms("1:20:00"), None, None, None, parse_pace("5:00"), None, None, None, None, None, ""),
]

records = []
for r in raw_records:
    dt = datetime.strptime(r[2], "%Y-%m-%d %H:%M")
    records.append({
        "row": r[0],
        "type": r[1],
        "date": r[2],
        "year": dt.year,
        "month": dt.month,
        "ym": dt.strftime("%Y-%m"),
        "day_of_week": dt.weekday(), # 0=Mon .. 6=Sun
        "hour": dt.hour,
        "dist_km": round(r[3], 3),
        "calories": r[4],
        "duration_sec": round(r[5], 1),
        "avg_hr": r[6],
        "max_hr": r[7],
        "cadence": r[8],
        "pace_sec": r[9],
        "ascent_m": r[10],
        "steps": r[11],
        "strokes": r[12],
        "min_temp": r[13],
        "max_temp": r[14],
        "note": r[15]
    })

# Sort chronologically
records.sort(key=lambda x: x["date"])

# Overall stats
total_sessions = len(records)
unique_days = len(set(r["date"][:10] for r in records))
total_dist = sum(r["dist_km"] for r in records)
total_dur_hr = sum(r["duration_sec"] for r in records) / 3600
total_cal = sum(r["calories"] for r in records if r["calories"] is not None)
total_ascent = sum(r["ascent_m"] for r in records if r["ascent_m"] is not None)
total_steps = sum(r["steps"] for r in records if r["steps"] is not None)
total_strokes = sum(r["strokes"] for r in records if r["strokes"] is not None)

print(f"Total sessions: {total_sessions}, Active days: {unique_days}")
print(f"Total distance: {total_dist:.2f} km")
print(f"Total duration: {total_dur_hr:.2f} hours ({sum(r['duration_sec'] for r in records)/60:.1f} min)")
print(f"Total calories (60 recorded): {total_cal:,} kcal")
print(f"Total ascent: {total_ascent:,} m")
print(f"Total steps: {total_steps:,}")
print(f"Total rowing strokes (11 recorded): {total_strokes:,}")

print("\n--- By Activity Type ---")
by_type = defaultdict(lambda: {"count": 0, "dist": 0.0, "dur_sec": 0.0, "cal": 0, "ascent": 0, "hrs": []})
for r in records:
    t = by_type[r["type"]]
    t["count"] += 1
    t["dist"] += r["dist_km"]
    t["dur_sec"] += r["duration_sec"]
    if r["calories"]: t["cal"] += r["calories"]
    if r["ascent_m"]: t["ascent"] += r["ascent_m"]
    if r["avg_hr"]: t["hrs"].append(r["avg_hr"])

for k, v in by_type.items():
    avg_hr = sum(v["hrs"])/len(v["hrs"]) if v["hrs"] else 0
    print(f"{k:15s}: {v['count']:2d} sessions | {v['dist']:7.2f} km | {v['dur_sec']/3600:5.2f} hr | {v['cal']:6,d} kcal | ascent {v['ascent']:4d}m | avgHR {avg_hr:.1f}")

print("\n--- By Month ---")
for m in range(1, 13):
    mr = [r for r in records if r["month"] == m]
    if mr:
        dist = sum(r["dist_km"] for r in mr)
        dur = sum(r["duration_sec"] for r in mr) / 3600
        cal = sum(r["calories"] or 0 for r in mr)
        types = defaultdict(int)
        for r in mr: types[r["type"]] += 1
        print(f"Month {m:2d}: {len(mr):2d} sessions | {dist:6.2f} km | {dur:5.2f} hr | {cal:5,d} kcal | {dict(types)}")
    else:
        print(f"Month {m:2d}:  0 sessions")

# Running progression (Oct - Dec vs Apr - May)
run_records = [r for r in records if r["type"] == "Running"]
print("\n--- Running Highlights ---")
fastest_run = min([r for r in run_records if r["dist_km"] >= 2.0 and r["pace_sec"]], key=lambda x: x["pace_sec"])
longest_run = max(run_records, key=lambda x: x["dist_km"])
print(f"Fastest run (>=2km): {fastest_run['date']} {fastest_run['dist_km']}km @ {fastest_run['pace_sec']//60}:{fastest_run['pace_sec']%60:02d}/km")
print(f"Longest run: {longest_run['date']} {longest_run['dist_km']}km @ {longest_run['pace_sec']//60}:{longest_run['pace_sec']%60:02d}/km")

# Save JSON
with open(r"C:\Users\hk\.gemini\antigravity\scratch\2026-sports-report\cleaned_data.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print("\nSaved cleaned_data.json successfully.")
