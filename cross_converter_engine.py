from typing import List, Dict, Any
from macro_basket_data import BENCHMARK_DATA, get_asset_price


def convert_pair(amount_from: float, code_from: str, year_from: int, code_to: str, year_to: int) -> Dict[str, Any]:
    src = get_asset_price(code_from, year_from)
    dst = get_asset_price(code_to, year_to)
    rub_value = float(amount_from) * src["price_rub"]
    qty_to = rub_value / dst["price_rub"]
    audit_flag = "VERIFIED" if (src["audit"] == "VERIFIED" and dst["audit"] == "VERIFIED") else "MIXED_AUDIT"
    return {
        "from": f"{amount_from:.4g} {src['unit']} {src['name']} ({year_from})",
        "to": f"{qty_to:.4g} {dst['unit']} {dst['name']} ({year_to})",
        "qty_to": round(qty_to, 6),
        "rub_equivalent": round(rub_value, 2),
        "audit_stamp": f"{audit_flag} [{src['source']} -> {dst['source']}]",
    }


def convert_chain(initial_rub: float, steps: List[tuple]) -> Dict[str, Any]:
    cur_rub = float(initial_rub)
    trail, audits = [], set()
    for code, year in steps:
        asset = get_asset_price(code, year)
        qty = cur_rub / asset["price_rub"]
        trail.append(f"{year}: {qty:.3g} {asset['unit']} ({asset['name']})")
        audits.add(asset["audit"])
        cur_rub = qty * asset["price_rub"]
    return {"initial_rub": initial_rub, "steps": trail, "audit_status": "VERIFIED" if audits == {"VERIFIED"} else "CURATED_INCLUDED"}
def salary_then_and_now(salary_rub: float, base_year: int, target_year: int = 2026) -> Dict[str, Any]:
    benchmarks = ["BREAD_LOAF", "AI92_1L", "GOLD_1G", "USD_RUB", "SHOVEL_INDEX"]
    equivalents = {}
    for code in benchmarks:
        p_then = get_asset_price(code, base_year)
        p_now = get_asset_price(code, target_year)
        units_then = float(salary_rub) / p_then["price_rub"]
        needed_rub_now = units_then * p_now["price_rub"]
        equivalents[code] = {
            "metric": p_now["name"],
            "units_then": round(units_then, 1),
            "needed_salary_now_rub": round(needed_rub_now, 0),
            "multiplier": round(p_now["price_rub"] / p_then["price_rub"], 2),
        }
    return {"base_year": base_year, "target_year": target_year, "salary_then_rub": salary_rub, "equivalents": equivalents}
