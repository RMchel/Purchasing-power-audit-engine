# Purchasing Power & LLM Fact-Audit Studio

![Data Audit](https://shields.io)
![Assets](https://shields.io)
![Zero Dependencies](https://shields.io)

![Purchasing Power Chart](CHART_PREVIEW.png)

**Interactive cross-asset purchasing power studio (2015–2026) & deterministic LLM fact-auditor.**

Compare 20 verified macro, market, and real-world consumer benchmarks (CBR FX, Sberbank Total Return, Gold, Bitcoin, Gasoline, Bread, Lada Granta, Real Estate, and the viral **"Shovel Index"**), add your own items via the browser UI, and verify numerical claims in LLM outputs.

## Key Modules
- **`dashboard_app.py`** — Local dark-mode web studio (`127.0.0.1:8765`): 6-asset interactive chart builder, cross-asset swap calculator, custom item editor, and live LLM fact-checker.
- **`macro_basket_data.py`** — 20 verified historical series (2015–2026) with source provenance stamps.
- **`cross_converter_engine.py`** — Cross-asset converter and *"Salary Then vs. Now"* purchasing power calculator.
- **`hallucination_meter.py`** — Deterministic auditor that grades numerical claims (`VERIFIED`, `DRIFT_WARNING`, `HALLUCINATION`).

## Quick Start
```bash
python dashboard_app.py
```

### Run in Browser (No Install)
Click green **<> Code** -> **Codespaces** -> **Create codespace on main**, then run python dashboard_app.py (or **Code -> Download ZIP** and run locally).
