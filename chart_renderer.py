import os
import zlib
import struct
from macro_basket_data import BENCHMARK_DATA

YEARS = [2015, 2016, 2018, 2020, 2022, 2024, 2026]
SERIES_CFG = [
    ("SBER_TR", "Sberbank TR", (63, 185, 80)),
    ("GOLD_1G", "Gold 1g", (210, 153, 34)),
    ("SHOVEL_INDEX", "Shovel Index", (248, 81, 73)),
    ("BREAD_LOAF", "Bread Loaf", (88, 166, 255)),
]


def _write_png(path: str, w: int, h: int, buf: bytearray):
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw.extend(buf[y * stride:(y + 1) * stride])
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
def _draw_line(buf, w, h, x0, y0, x1, y1, col, thick=3):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        cx = int(x0 + (x1 - x0) * i / steps)
        cy = int(y0 + (y1 - y0) * i / steps)
        for dy in range(-thick // 2, thick // 2 + 1):
            for dx in range(-thick // 2, thick // 2 + 1):
                px, py = cx + dx, cy + dy
                if 0 <= px < w and 0 <= py < h:
                    idx = (py * w + px) * 3
                    buf[idx:idx + 3] = bytes(col)


def render_png_chart(out_path: str = "assets/purchasing_power_chart.png"):
    w, h, pad_l, pad_r, pad_t, pad_b = 840, 380, 50, 50, 40, 45
    buf = bytearray([13, 17, 23] * (w * h))
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b
    series = []
    for code, label, col in SERIES_CFG:
        pr = BENCHMARK_DATA[code]["prices_rub"]
        vals = [(float(pr[y]) / float(pr[YEARS[0]])) * 100.0 for y in YEARS]
        series.append((col, vals))
    max_v = max(max(v) for _, v in series) * 1.08
    for g in range(5):
        gy = int(pad_t + ph - (g / 4.0) * ph)
        _draw_line(buf, w, h, pad_l, gy, pad_l + pw, gy, (33, 38, 45), thick=1)
    for col, vals in series:
        pts = [(int(pad_l + (i / (len(YEARS) - 1)) * pw), int(pad_t + ph - (v / max_v) * ph)) for i, v in enumerate(vals)]
        for i in range(len(pts) - 1):
            _draw_line(buf, w, h, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], col, thick=3)
        for px, py in pts:
            _draw_line(buf, w, h, px - 3, py - 3, px + 3, py + 3, col, thick=4)
    _write_png(out_path, w, h, buf)
    return out_path


if __name__ == "__main__":
    print("PNG_RENDERED:", render_png_chart())
