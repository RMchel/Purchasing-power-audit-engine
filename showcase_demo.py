from cross_converter_engine import convert_pair, convert_chain, salary_then_and_now
from hallucination_meter import audit_text_claims


def run_full_showcase():
    print("=== 1. КРОСС-ОБМЕННИК (ЛОПАТА -> СБЕРБАНК TOTAL RETURN) ===")
    print(convert_pair(100, "SHOVEL_INDEX", 2016, "SBER_TR", 2026))

    print("\n=== 2. ЦЕПОЧКА ПОКУПАТЕЛЬНОЙ СПОСОБНОСТИ (100 000 RUB С 2015) ===")
    chain = convert_chain(100_000, [("BREAD_LOAF", 2015), ("GOLD_1G", 2018), ("BTC", 2020), ("SHOVEL_INDEX", 2026)])
    print(chain)

    print("\n=== 3. МОЯ ЗАРПЛАТА ТОГДА И СЕЙЧАС (45 000 RUB В 2016 -> 2026) ===")
    sal = salary_then_and_now(45_000, 2016, 2026)
    for k, v in sal["equivalents"].items():
        print(f"  - {v['metric']}: нужно {v['needed_salary_now_rub']:.0f} RUB (x{v['multiplier']})")

    print("\n=== 4. ГАЛЛЮЦИНОМЕТР (АУДИТ ЦИФР В ТЕКСТЕ LLM) ===")
    sample = "В 2016 году доллар стоил 67 рублей, а в 2016 лопата стоила 900 рублей."
    print(audit_text_claims(sample))


if __name__ == "__main__":
    run_full_showcase()
