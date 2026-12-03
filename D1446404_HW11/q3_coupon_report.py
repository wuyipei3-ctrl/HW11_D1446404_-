student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# 測試一
print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    raw = record["raw_orders"]
    visits = record["visits"]
    if raw is None:
        counts["缺漏"] += 1
        print(record["id"], "缺漏", "兌換:", None, "單筆轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] += 1
            print(record["id"], "格式錯誤", "兌換:", None, "單筆轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                counts["範圍錯誤"] += 1
                print(record["id"], "範圍錯誤", "兌換:", None, "單筆轉換率:", None)
            else:
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                rate = (orders / visits) if visits > 0 else None
                print(record["id"], "有效", "兌換:", orders, "單筆轉換率:", rate)

agg_rate = (total_orders / total_visits) if total_visits > 0 else None
print("筆數統計:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", agg_rate)

# 測試二（將 records[5]["visits"] 改為 3，從零重算）
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    raw = record["raw_orders"]
    visits = record["visits"]
    if raw is None:
        counts["缺漏"] += 1
        print(record["id"], "缺漏", "兌換:", None, "單筆轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] += 1
            print(record["id"], "格式錯誤", "兌換:", None, "單筆轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                counts["範圍錯誤"] += 1
                print(record["id"], "範圍錯誤", "兌換:", None, "單筆轉換率:", None)
            else:
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                rate = (orders / visits) if visits > 0 else None
                print(record["id"], "有效", "兌換:", orders, "單筆轉換率:", rate)

agg_rate = (total_orders / total_visits) if total_visits > 0 else None
print("筆數統計:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", agg_rate)