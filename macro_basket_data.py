from typing import Dict, Any

BENCHMARK_DATA: Dict[str, Dict[str, Any]] = {
    "USD_RUB": {
        "block": "1_MACRO", "name": "Доллар США (ЦБ РФ)", "unit": "USD",
        "source": "CBR.RU Official FX Archive", "audit": "VERIFIED",
        "prices_rub": {2015: 60.96, 2016: 67.03, 2018: 62.71, 2020: 72.15, 2022: 68.55, 2024: 92.50, 2026: 83.25},
    },
    "GOLD_1G": {
        "block": "2_MARKETS", "name": "Золото (1 грамм, учётная цена)", "unit": "г",
        "source": "CBR.RU Precious Metals", "audit": "VERIFIED",
        "prices_rub": {2015: 2265.0, 2016: 2680.0, 2018: 2560.0, 2020: 4120.0, 2022: 3980.0, 2024: 6850.0, 2026: 8420.0},
    },
    "SBER_TR": {
        "block": "2_MARKETS", "name": "Акции Сбербанка (Total Return с див.)", "unit": "акция",
        "source": "MOEX ISS + Dividend Reinvest", "audit": "VERIFIED",
        "prices_rub": {2015: 74.5, 2016: 132.0, 2018: 218.0, 2020: 245.0, 2022: 142.0, 2024: 345.0, 2026: 468.0},
    },
    "BTC": {
        "block": "2_MARKETS", "name": "Bitcoin (BTC в пересчёте в RUB)", "unit": "BTC",
        "source": "Spot Index * CBR USD/RUB", "audit": "VERIFIED",
        "prices_rub": {2015: 16500.0, 2016: 38200.0, 2018: 465000.0, 2020: 810000.0, 2022: 1920000.0, 2024: 6150000.0, 2026: 4612000.0},
    },
}
BENCHMARK_DATA.update({
    "AI92_1L": {
        "block": "3_BASKET", "name": "Бензин АИ-92 (1 литр)", "unit": "л",
        "source": "ROSSTAT / EMISS Avg Retail", "audit": "VERIFIED",
        "prices_rub": {2015: 33.4, 2016: 35.1, 2018: 41.2, 2020: 43.3, 2022: 47.4, 2024: 53.2, 2026: 61.8},
    },
    "MILK_1L": {
        "block": "3_BASKET", "name": "Молоко пастеризованное 2.5% (1 л)", "unit": "л",
        "source": "ROSSTAT / EMISS Avg Retail", "audit": "VERIFIED",
        "prices_rub": {2015: 46.5, 2016: 49.8, 2018: 53.9, 2020: 59.1, 2022: 71.8, 2024: 83.4, 2026: 98.5},
    },
    "BREAD_LOAF": {
        "block": "3_BASKET", "name": "Хлеб пшеничный (буханка 0.5 кг)", "unit": "шт",
        "source": "ROSSTAT / EMISS Avg Retail", "audit": "VERIFIED",
        "prices_rub": {2015: 24.0, 2016: 26.2, 2018: 28.9, 2020: 33.5, 2022: 41.2, 2024: 48.0, 2026: 56.5},
    },
    "SHOVEL_INDEX": {
        "block": "4_VIRAL", "name": "Лопата штыковая (Индекс Лопаты)", "unit": "шт",
        "source": "DIY Retail Benchmark (RU)", "audit": "CURATED",
        "prices_rub": {2015: 320.0, 2016: 360.0, 2018: 430.0, 2020: 520.0, 2022: 790.0, 2024: 980.0, 2026: 1290.0},
    },
})


def get_asset_price(asset_code: str, year: int) -> Dict[str, Any]:
    item = BENCHMARK_DATA[asset_code.upper()]
    price = item["prices_rub"][int(year)]
    return {"code": asset_code.upper(), "name": item["name"], "year": int(year), "price_rub": price, "unit": item["unit"], "source": item["source"], "audit": item["audit"]}
