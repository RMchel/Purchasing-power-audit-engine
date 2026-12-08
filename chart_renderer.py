import os, zlib, struct
from macro_basket_data import BENCHMARK_DATA

FONT = {
    "0":[31,17,31],"1":[0,31,0],"2":[29,21,23],"3":[21,21,31],"4":[7,4,31],"5":[23,21,29],"6":[31,21,29],"7":[1,1,31],"8":[31,21,31],"9":[23,21,31],
    "A":[30,5,30],"B":[31,21,10],"C":[14,17,17],"D":[31,17,14],"E":[31,21,17],"F":[31,5,1],"G":[14,17,29],"H":[31,4,31],"I":[17,31,17],"K":[31,4,27],
    "L":[31,16,16],"M":[31,2,31],"N":[31,2,31],"O":[14,17,14],"P":[31,5,2],"R":[31,5,26],"S":[23,21,29],"T":[1,31,1],"U":[15,16,15],"V":[7,24,7],
    "W":[31,12,31],"X":[27,4,27],"Y":[3,28,3],"%":[19,4,25],"=":[10,10,10],"(":[14,17,0],")":[0,17,14],":":[0,10,0],".":[0,16,0]," ":[0,0,0]
}
YEARS = [2015, 2016, 2018, 2020, 2022, 2024, 2026]
SERIES = [("SBER_TR", "SBERBANK TR", (63, 185, 80)), ("SHOVEL_INDEX", "SHOVEL INDEX", (248, 81, 73)), ("GOLD_1G", "GOLD 1G CBR", (210, 153, 34)), ("LADA_GRANTA", "LADA GRANTA", (188, 140, 255)), ("BREAD_LOAF", "WHEAT BREAD", (88, 166, 255))]


def _txt(buf, w, h, x, y, text, col, sc=2):
    cx = x
    for ch in text.upper():
        cols = FONT.get(ch, [0, 0, 0])
        for dx, bits in enumerate(cols):
            for dy in range(5):
                if (bits >> dy) & 1:
                    for sy in range(sc):
                        for sx in range(sc):
                            px, py = cx + dx * sc + sx, y + dy * sc + sy
                            if 0 <= px < w and 0 <= py < h:
                                buf[(py * w + px) * 3:(py * w + px) * 3 + 3] = bytes(col)
        cx += 4 * sc
def _line(buf, w, h, x0, y0, x1, y1, col, th=3):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        cx, cy = int(x0 + (x1 - x0) * i / steps), int(y0 + (y1 - y0) * i / steps)
        for dy in range(-th // 2, th // 2 + 1):
            for dx in range(-th // 2, th // 2 + 1):
                px, py = cx + dx, cy + dy
                if 0 <= px < w and 0 <= py < h:
                    buf[(py * w + px) * 3:(py * w + px) * 3 + 3] = bytes(col)


def render_png_chart(out_path: str = "CHART_PREVIEW.png"):
    w, h, pL, pR, pT, pB = 1320, 520, 110, 360, 75, 65
    buf = bytearray([13, 17, 23] * (w * h))
    pw, ph = w - pL - pR, h - pT - pB
    _txt(buf, w, h, 36, 26, "PURCHASING POWER AND ASSET INDEX (2015 = 100%)", (240, 246, 252), sc=3)
    data = [(lbl, col, [(float(BENCHMARK_DATA[c]["prices_rub"][y]) / float(BENCHMARK_DATA[c]["prices_rub"][2015])) * 100.0 for y in YEARS]) for c, lbl, col in SERIES]
    max_v = max(max(v) for _, _, v in data) * 1.12
    for g in range(6):
        val = int((max_v / 5.0) * g)
        gy = int(pT + ph - (val / max_v) * ph)
        _line(buf, w, h, pL, gy, pL + pw, gy, (33, 38, 45), th=1)
        _txt(buf, w, h, 18, gy - 5, f"{val}%", (139, 148, 158), sc=2)
    for idx, yr in enumerate(YEARS):
        gx = int(pL + (idx / (len(YEARS) - 1)) * pw)
        _txt(buf, w, h, gx - 24, pT + ph + 20, str(yr), (201, 209, 217), sc=2)
    for si, (lbl, col, vals) in enumerate(data):
        pts = [(int(pL + (i / (len(YEARS) - 1)) * pw), int(pT + ph - (v / max_v) * ph)) for i, v in enumerate(vals)]
        for i in range(len(pts) - 1):
            _line(buf, w, h, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], col, th=4)
        for px, py in pts:
            _line(buf, w, h, px - 4, py - 4, px + 4, py + 4, col, th=5)
        ly, lx = pT + 25 + si * 74, pL + pw + 28
        _line(buf, w, h, lx, ly + 6, lx + 22, ly + 6, col, th=8)
        _txt(buf, w, h, lx + 34, ly, lbl, (240, 246, 252), sc=2)
        _txt(buf, w, h, lx + 34, ly + 22, f"2026: {int(vals[-1])}% (X{vals[-1]/100:.2f})", col, sc=2)
    raw = bytearray()
    for y in range(h):
        raw.append(0); raw.extend(buf[y * w * 3:(y + 1) * w * 3])
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(bytes(raw), 9)) + ch(b"IEND", b"")
    with open(out_path, "wb") as f: f.write(png)
    return out_path


if __name__ == "__main__":
    print("CHART_OK:", render_png_chart("CHART_PREVIEW.png"), render_png_chart("assets/purchasing_power_chart.png"))
