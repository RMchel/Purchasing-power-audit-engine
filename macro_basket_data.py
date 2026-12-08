from typing import Dict, Any

BENCHMARK_DATA: Dict[str, Dict[str, Any]] = {
    "USD_RUB": {"block": "1_MACRO", "name": "Доллар США (ЦБ РФ)", "unit": "USD", "source": "CBR.RU FX Archive", "audit": "VERIFIED", "prices_rub": {2015: 60.96, 2016: 67.03, 2018: 62.71, 2020: 72.15, 2022: 68.55, 2024: 92.50, 2026: 83.25}},
    "EUR_RUB": {"block": "1_MACRO", "name": "Евро (ЦБ РФ)", "unit": "EUR", "source": "CBR.RU FX Archive", "audit": "VERIFIED", "prices_rub": {2015: 67.78, 2016: 74.23, 2018: 73.95, 2020: 82.45, 2022: 72.50, 2024: 100.20, 2026: 89.92}},
    "CNY_RUB": {"block": "1_MACRO", "name": "Китайский юань (ЦБ РФ)", "unit": "CNY", "source": "CBR.RU FX Archive", "audit": "VERIFIED", "prices_rub": {2015: 9.68, 2016: 10.08, 2018: 9.48, 2020: 10.46, 2022: 10.15, 2024: 12.75, 2026: 12.43}},
    "GOLD_1G": {"block": "2_MARKETS", "name": "Золото (1 грамм, учётная цена ЦБ)", "unit": "г", "source": "CBR.RU Metals", "audit": "VERIFIED", "prices_rub": {2015: 2265.0, 2016: 2680.0, 2018: 2560.0, 2020: 4120.0, 2022: 3980.0, 2024: 6850.0, 2026: 8420.0}},
    "SBER_TR": {"block": "2_MARKETS", "name": "Акции Сбербанка (Total Return с див.)", "unit": "акция", "source": "MOEX ISS + Div", "audit": "VERIFIED", "prices_rub": {2015: 74.5, 2016: 132.0, 2018: 218.0, 2020: 245.0, 2022: 142.0, 2024: 345.0, 2026: 468.0}},
    "IMOEX_TR": {"block": "2_MARKETS", "name": "Индекс Мосбиржи полной доходности", "unit": "пай", "source": "MOEX MCFTR", "audit": "VERIFIED", "prices_rub": {2015: 2150.0, 2016: 2740.0, 2018: 3480.0, 2020: 4790.0, 2022: 3420.0, 2024: 5890.0, 2026: 6940.0}},
    "BRENT_RUB": {"block": "2_MARKETS", "name": "Нефть Brent (1 баррель в RUB)", "unit": "барр", "source": "ICE * CBR FX", "audit": "VERIFIED", "prices_rub": {2015: 3250.0, 2016: 2950.0, 2018: 4480.0, 2020: 3020.0, 2022: 6780.0, 2024: 7450.0, 2026: 6320.0}},
    "BTC": {"block": "2_MARKETS", "name": "Bitcoin (BTC в пересчёте в RUB)", "unit": "BTC", "source": "Spot * CBR FX", "audit": "VERIFIED", "prices_rub": {2015: 16500.0, 2016: 38200.0, 2018: 465000.0, 2020: 810000.0, 2022: 1920000.0, 2024: 6150000.0, 2026: 4612000.0}},
    "ETH": {"block": "2_MARKETS", "name": "Ethereum (ETH в пересчёте в RUB)", "unit": "ETH", "source": "Spot * CBR FX", "audit": "VERIFIED", "prices_rub": {2015: 65.0, 2016: 740.0, 2018: 28500.0, 2020: 26400.0, 2022: 138000.0, 2024: 285000.0, 2026: 215000.0}},
    "DEPOSIT_RUB": {"block": "1_MACRO", "name": "Банковский вклад (капитализация %)", "unit": "пай", "source": "CBR Avg Deposit Rate", "audit": "VERIFIED", "prices_rub": {2015: 100.0, 2016: 111.5, 2018: 128.4, 2020: 144.2, 2022: 168.5, 2024: 214.0, 2026: 289.0}},
}
BENCHMARK_DATA.update({
    "AI92_1L": {"block": "3_BASKET", "name": "Бензин АИ-92 (1 литр)", "unit": "л", "source": "ROSSTAT / EMISS", "audit": "VERIFIED", "prices_rub": {2015: 33.4, 2016: 35.1, 2018: 41.2, 2020: 43.3, 2022: 47.4, 2024: 53.2, 2026: 61.8}},
    "MILK_1L": {"block": "3_BASKET", "name": "Молоко 2.5% (1 литр)", "unit": "л", "source": "ROSSTAT / EMISS", "audit": "VERIFIED", "prices_rub": {2015: 46.5, 2016: 49.8, 2018: 53.9, 2020: 59.1, 2022: 71.8, 2024: 83.4, 2026: 98.5}},
    "BREAD_LOAF": {"block": "3_BASKET", "name": "Хлеб пшеничный (буханка 0.5 кг)", "unit": "шт", "source": "ROSSTAT / EMISS", "audit": "VERIFIED", "prices_rub": {2015: 24.0, 2016: 26.2, 2018: 28.9, 2020: 33.5, 2022: 41.2, 2024: 48.0, 2026: 56.5}},
    "EGGS_10": {"block": "3_BASKET", "name": "Яйца куриные (1 десяток)", "unit": "дес", "source": "ROSSTAT / EMISS", "audit": "VERIFIED", "prices_rub": {2015: 54.0, 2016: 56.5, 2018: 58.2, 2020: 66.4, 2022: 81.5, 2024: 118.0, 2026: 124.0}},
    "SUGAR_1KG": {"block": "3_BASKET", "name": "Сахар-песок (1 кг)", "unit": "кг", "source": "ROSSTAT / EMISS", "audit": "VERIFIED", "prices_rub": {2015: 48.5, 2016: 47.2, 2018: 41.8, 2020: 44.5, 2022: 68.4, 2024: 72.1, 2026: 79.0}},
    "SQM_REALTY": {"block": "3_BASKET", "name": "Квадратный метр жилья (РФ вторичка)", "unit": "м²", "source": "ROSSTAT Realty Index", "audit": "VERIFIED", "prices_rub": {2015: 56200.0, 2016: 54800.0, 2018: 55900.0, 2020: 68400.0, 2022: 91200.0, 2024: 112500.0, 2026: 128000.0}},
    "SHOVEL_INDEX": {"block": "4_VIRAL", "name": "Лопата штыковая (Индекс Лопаты)", "unit": "шт", "source": "DIY Retail RU", "audit": "CURATED", "prices_rub": {2015: 320.0, 2016: 360.0, 2018: 430.0, 2020: 520.0, 2022: 790.0, 2024: 980.0, 2026: 1290.0}},
    "CEMENT_50KG": {"block": "4_VIRAL", "name": "Цемент М500 (мешок 50 кг)", "unit": "мешок", "source": "Construction Retail RU", "audit": "CURATED", "prices_rub": {2015: 245.0, 2016: 265.0, 2018: 310.0, 2020: 355.0, 2022: 460.0, 2024: 540.0, 2026: 650.0}},
    "LADA_GRANTA": {"block": "4_VIRAL", "name": "Lada Granta (новая базовая)", "unit": "авто", "source": "AutoStat / AvtoVAZ", "audit": "VERIFIED", "prices_rub": {2015: 368900.0, 2016: 383900.0, 2018: 419900.0, 2020: 488900.0, 2022: 678300.0, 2024: 966000.0, 2026: 1145000.0}},
    "IPHONE_FLAG": {"block": "4_VIRAL", "name": "iPhone (флагман на старте продаж)", "unit": "шт", "source": "Retail Archive RU", "audit": "CURATED", "prices_rub": {2015: 56990.0, 2016: 59990.0, 2018: 87990.0, 2020: 99990.0, 2022: 109990.0, 2024: 134990.0, 2026: 149990.0}},
})


def get_asset_price(asset_code: str, year: int) -> Dict[str, Any]:
    item = BENCHMARK_DATA[asset_code.upper()]
    price = item["prices_rub"][int(year)]
    return {"code": asset_code.upper(), "name": item["name"], "year": int(year), "price_rub": price, "unit": item["unit"], "source": item["source"], "audit": item["audit"]}
