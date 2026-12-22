# 班級：數位行銷程式設計基礎
# 姓名：高銘鴻
# 學號：d1243359
# 題目：Python 期末考上機實作 — 廣告成效分析與投放建議

ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    """計算單支廣告的 CTR 與 CPA；分母為 0 時回傳 None。"""
    ctr = None if impressions == 0 else clicks / impressions
    cpa = None if orders == 0 else cost / orders
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依序判斷投放建議，回傳四種建議之一。"""
    if impressions == 0:
        return "尚無曝光"
    if ctr is not None and ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    if ctr is not None and ctr >= ctr_min:
        return "觀察轉換"
    return "換素材"


def format_ctr(ctr):
    return "NA" if ctr is None else f"{ctr * 100:.2f}%"


def format_cpa(cpa):
    return "NA" if cpa is None else f"{cpa:.2f}"


def run_test(test_name, dataset, ctr_min, cpa_limit):
    """執行單組測試，不修改原始資料，並印出逐筆結果與整體摘要。"""
    scale_up_campaigns = []
    counts = {
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
        "尚無曝光": 0,
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0
    decisions_by_campaign = {}

    print(f"=== {test_name} (CTR_MIN={ctr_min}, CPA_LIMIT={cpa_limit}) ===")

    for ad in dataset:
        clean_name = ad["campaign"].strip().lower()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        advice = decide(impressions, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        counts[advice] += 1
        decisions_by_campaign[clean_name] = advice
        if advice == "加碼":
            scale_up_campaigns.append(clean_name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

        print(
            f"{clean_name} CTR={format_ctr(ctr)} "
            f"CPA={format_cpa(cpa)} 建議={advice}"
        )

    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )

    print("--- 整體摘要 ---")
    print(f"廣告數：{len(dataset)}")
    print(
        "分類筆數："
        f"加碼={counts['加碼']}、"
        f"觀察轉換={counts['觀察轉換']}、"
        f"換素材={counts['換素材']}、"
        f"尚無曝光={counts['尚無曝光']}"
    )
    print(f"加碼名單：{scale_up_campaigns}")
    print(
        f"總曝光={total_impressions}、"
        f"總點擊={total_clicks}、"
        f"總花費={total_cost}、"
        f"總訂單={total_orders}"
    )
    print(
        f"整體 CTR={format_ctr(overall_ctr)}、"
        f"整體 CPA={format_cpa(overall_cpa)}"
    )
    print()
    return decisions_by_campaign


# 四組必要測試
res_t1 = run_test("測試一", ads, 0.03, 100)
res_t2 = run_test("測試二", ads, 0.04, 100)
res_t3 = run_test("測試三", [ads[2]], 0.03, 100)
res_t4 = run_test("測試四", [], 0.03, 100)

# 短說明自動比對輔助（供檢查測試二變更）
changed = []
for name, old_advice in res_t1.items():
    new_advice = res_t2[name]
    if old_advice != new_advice:
        changed.append((name, old_advice, new_advice))

print("=== 短說明 ===")
print(
    "(1) 零訂單的 CPA 為什麼不是 0？"
    "因為 CPA = 花費 / 訂單，訂單為 0 時屬於無法計算（分母為 0），"
    "應以 None / NA 表示；若填 0 會誤導成每單成本極低、甚至符合門檻。"
)
print("(2) 測試二有哪些廣告的建議改變？")
for name, old_advice, new_advice in changed:
    if name == "e_retarget":
        reason = "CTR 為 4.00%（40/1000），在 CTR_MIN=0.04 時仍符合門檻，但 CPA 為 150.00 超過 100，故由「觀察轉換」改為「換素材」。"
    else:
        reason = "CTR 未達新門檻。"
    print(f"  - {name}：{old_advice} -> {new_advice}；原因：{reason}")