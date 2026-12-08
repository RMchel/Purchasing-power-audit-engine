import os
from macro_basket_data import BENCHMARK_DATA

YEARS = [2015, 2016, 2018, 2020, 2022, 2024, 2026]
SERIES_CFG = [
    ("SBER_TR", "Sberbank (Total Return)", "#3fb950"),
    ("GOLD_1G", "Gold (CBR 1g)", "#d29922"),
    ("SHOVEL_INDEX", "Shovel Index (Retail)", "#f85149"),
    ("BREAD_LOAF", "Wheat Bread (0.5kg)", "#58a6ff"),
]


def render_png_chart(out_path: str = "assets/purchasing_power_chart.png"):
    import matplotlib.pyplot as plt
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=160)
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#0d1117")
    for code, label, color in SERIES_CFG:
        prices = BENCHMARK_DATA[code]["prices_rub"]
        base = float(prices[YEARS[0]])
        vals = [(float(prices[y]) / base) * 100.0 for y in YEARS]
        ax.plot(YEARS, vals, marker="o", linewidth=2.5, color=color, label=f"{label} ({vals[-1]:.0f}%)")
    ax.set_title("Purchasing Power & Asset Growth Index (2015 = 100%)", fontsize=13, fontweight="bold", color="#f0f6fc", pad=14)
    ax.set_ylabel("Growth Index (%)", color="#8b949e")
    ax.grid(True, linestyle="--", alpha=0.22, color="#8b949e")
    ax.legend(frameon=True, facecolor="#161b22", edgecolor="#30363d", fontsize=9.5, loc="upper left")
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    plt.tight_layout()
    plt.savefig(out_path, dpi=160, facecolor="#0d1117")
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    print("PNG_RENDERED:", render_png_chart())
