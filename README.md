# Purchasing Power & LLM Fact-Audit Engine

![Data Audit](https://shields.io)
![Zero Secrets](https://shields.io)
![Python 3.10+](https://shields.io)

![Purchasing Power Chart](assets/purchasing_power_chart.png)


**What happens when you convert 100 shovels from 2016 into Sberbank Total Return shares or Bitcoin in 2026 — and how do you stop an LLM from hallucinating historical prices?**

This repository bridges **cross-asset purchasing power analytics** with **deterministic fact-anchored auditing** for financial AI pipelines.

## Core Capabilities
- **4-Layer Verified Data Matrix (`macro_basket_data.py`):** Macro FX (CBR), Financial Markets (Equities Total Return, Gold, BTC), Consumer Basket (Fuel, Milk, Bread), and the viral **"Shovel Index"** — each stamped with source provenance.
- **Cross-Asset Time Converter (`cross_converter_engine.py`):** Convert any real-world good or financial asset into any other across a 10+ year cycle, plus a *"Salary Then vs. Now"* purchasing power calculator.
- **LLM Hallucination Meter (`hallucination_meter.py`):** Parses numerical claims and years from raw LLM outputs or articles and grades them (`VERIFIED`, `DRIFT_WARNING`, `HALLUCINATION`) against verified benchmarks.
## Example Output (`python showcase_demo.py`)
```text
=== SALARY PURCHASING POWER (45,000 RUB in 2016 -> 2026 Equivalent) ===
  - USD (CBR Official):       55,889 RUB (x1.24)
  - Gasoline AI-92 (1L):      79,231 RUB (x1.76)
  - Wheat Bread (Loaf):       97,042 RUB (x2.16)
  - Gold (1g):               141,381 RUB (x3.14)
  - Shovel Index (Retail):   161,250 RUB (x3.58)

=== LLM FACT-AUDIT ("Hallucination Meter") ===
  Input:  "In 2016 USD was 67 RUB, and a shovel cost 900 RUB."
  Result: claims_verified:1/2 -> USD: VERIFIED (67.03) | Shovel: HALLUCINATION (+150.0% vs 360.0)
```

## Quick Start
```bash
git clone https://github.com<your-username>/purchasing-power-audit-engine.git
cd purchasing-power-audit-engine
python showcase_demo.py
```
