import os
from macro_basket_data import BENCHMARK_DATA

YEARS = [2015, 2016, 2018, 2020, 2022, 2024, 2026]
SERIES_CFG = [
    ("SBER_TR", "Sberbank (Total Return)", "#3fb950"),
    ("GOLD_1G", "Gold (CBR 1g)", "#d29922"),
    ("SHOVEL_INDEX", "Shovel Index (Retail)", "#f85149"),
    ("BREAD_LOAF", "Wheat Bread (0.5kg)", "#58a6ff"),
]


def _build_normalized_points():
    series = []
    for code, label, color in SERIES_CFG:
        prices = BENCHMARK_DATA[code]["prices_rub"]
        base = float(prices[YEARS[0]])
        vals = [round((float(prices[y]) / base) * 100.0, 1) for y in YEARS]
        series.append({"code": code, "label": label, "color": color, "vals": vals})
    return series
def render_svg_chart(out_path: str = "assets/purchasing_power_chart.svg"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    series = _build_normalized_points()
    w, h, pad_l, pad_r, pad_t, pad_b = 860, 420, 70, 210, 65, 55
    max_v = max(max(s["vals"]) for s in series) * 1.08
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    svg = [
        f'<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" rx="12" fill="#0d1117" stroke="#30363d"/>',
        '<text x="32" y="36" fill="#f0f6fc" font-family="Segoe UI, Arial" font-size="17" font-weight="600">Purchasing Power &amp; Asset Growth Index (2015 = 100%)</text>',
        '<text x="32" y="54" fill="#8b949e" font-family="Segoe UI, Arial" font-size="12">Verified Data Matrix: CBR, MOEX Total Return, Rosstat &amp; Shovel Index</text>',
    ]
    for g in range(5):
        val = (max_v / 4.0) * g
        gy = pad_t + ph - (val / max_v) * ph
        svg.append(f'<line x1="{pad_l}" y1="{gy:.1f}" x2="{pad_l+pw}" y2="{gy:.1f}" stroke="#21262d" stroke-width="1"/>')
        svg.append(f'<text x="{pad_l-10}" y="{gy+4:.1f}" fill="#8b949e" font-family="Segoe UI, Arial" font-size="11" text-anchor="end">{val:.0f}%</text>')
    for idx, yr in enumerate(YEARS):
        gx = pad_l + (idx / (len(YEARS) - 1)) * pw
        svg.append(f'<text x="{gx:.1f}" y="{pad_t+ph+22}" fill="#8b949e" font-family="Segoe UI, Arial" font-size="11" text-anchor="middle">{yr}</text>')
    for s_idx, s in enumerate(series):
        pts = [f"{pad_l + (i/(len(YEARS)-1))*pw:.1f},{pad_t + ph - (v/max_v)*ph:.1f}" for i, v in enumerate(s["vals"])]
        svg.append(f'<polyline fill="none" stroke="{s["color"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="{" ".join(pts)}"/>')
        lx, ly = pad_l + pw + 18, pad_t + 28 + s_idx * 42
        svg.append(f'<circle cx="{lx}" cy="{ly-4}" r="5" fill="{s["color"]}"/>')
        svg.append(f'<text x="{lx+12}" y="{ly}" fill="#c9d1d9" font-family="Segoe UI, Arial" font-size="12" font-weight="600">{s["label"]}</text>')
        svg.append(f'<text x="{lx+12}" y="{ly+15}" fill="{s["color"]}" font-family="Segoe UI, Arial" font-size="11">2026: {s["vals"][-1]:.0f}%</text>')
    svg.append('</svg>')
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    return out_path


if __name__ == "__main__":
    print("SVG_RENDERED:", render_svg_chart())
