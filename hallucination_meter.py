import re
from typing import List, Dict, Any
from macro_basket_data import BENCHMARK_DATA

ASSET_KEYWORDS = {
    "USD_RUB": ["доллар", "usd", "бакс"], "GOLD_1G": ["золот", "gold"],
    "SBER_TR": ["сбер", "sber"], "BTC": ["биткоин", "btc", "bitcoin"],
    "AI92_1L": ["бензин", "аи-92", "аи92"], "MILK_1L": ["молок"],
    "BREAD_LOAF": ["хлеб", "буханк"], "SHOVEL_INDEX": ["лопат"],
}


def extract_claims(text: str) -> List[Dict[str, Any]]:
    claims = []
    clean_txt = text.replace("\n", ". ").replace(";", ".")
    for seg in re.split(r"[.!?]+|,\s+", clean_txt):
        years = [int(y) for y in re.findall(r"\b(2015|2016|2018|2020|2022|2024|2026)\b", seg)]
        nums = [float(n.replace(" ", "").replace(",", ".")) for n in re.findall(r"\b\d[\d\s]{0,9}(?:[.,]\d+)?\b", seg)]
        nums = [x for x in nums if x not in years]
        low = seg.lower()
        for code, keys in ASSET_KEYWORDS.items():
            if any(k in low for k in keys) and years and nums:
                claims.append({"asset": code, "year": years[0], "claimed_value": nums[0], "fragment": seg.strip()})
    return claims
def audit_text_claims(text: str, tolerance_pct: float = 12.0) -> Dict[str, Any]:
    claims = extract_claims(text)
    results, passed = [], 0
    for cl in claims:
        meta = BENCHMARK_DATA[cl["asset"]]
        actual = float(meta["prices_rub"][cl["year"]])
        diff_pct = ((cl["claimed_value"] - actual) / actual) * 100.0
        abs_diff = abs(diff_pct)
        if abs_diff <= tolerance_pct:
            status = "VERIFIED"
            passed += 1
        elif abs_diff <= 30.0:
            status = "DRIFT_WARNING"
        else:
            status = "HALLUCINATION"
        results.append({
            "asset": meta["name"], "year": cl["year"], "claimed": cl["claimed_value"],
            "actual_rub": actual, "diff_pct": round(diff_pct, 1), "status": status, "source": meta["source"]
        })
    score = f"{passed}/{len(results)}" if results else "0/0"
    return {"audit_badge": f"claims_verified:{score}", "total_claims": len(results), "details": results}
