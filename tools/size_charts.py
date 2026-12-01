"""Draws two images from wardrobe/sizes.json:
wardrobe/size-charts.jpg (charts per store) and wardrobe/size-model.jpg (chosen sizes on a 2D figure).
Run: python3 tools/size_charts.py"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS = json.load(open(os.path.join(ROOT, "wardrobe/sizes.json"), encoding="utf-8"))["charts"]
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f = lambda b, s: ImageFont.truetype(FB if b else F, s)
BG = "#f4f1ec"


def draw_charts():
    W, pad = 1500, 40; colw = (W - 3 * pad) // 2
    ch = lambda t: 110 + 48 * (len(t["rows"]) + 1) + 20
    cols, hs = [[], []], [0, 0]
    for t in CHARTS:
        i = 0 if hs[0] <= hs[1] else 1; cols[i].append(t); hs[i] += ch(t) + pad
    H = 170 + max(hs) + 70
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((pad, 32), "Size charts · by store", font=f(1, 44), fill="#222")
    d.text((pad, 96), "Measurements in cm, laid flat · highlighted row = chosen size", font=f(0, 24), fill="#555")
    for ci, col in enumerate(cols):
        x = pad + ci * (colw + pad); y = 170
        for t in col:
            h = ch(t); c = t["color"]
            d.rounded_rectangle([x, y, x + colw, y + h], 16, fill="white", outline="#ddd")
            d.rounded_rectangle([x, y, x + 12, y + h], 6, fill=c)
            d.text((x + 32, y + 20), t["store"], font=f(1, 30), fill=c); d.text((x + 32, y + 60), t["model"], font=f(0, 21), fill="#555")
            hd = ["Size"] + t["columns"]; ty = y + 105; first = 110; cw = (colw - 40 - first) / (len(hd) - 1)
            cx = lambda j: x + 24 + (0 if j == 0 else first + (j - 1) * cw)
            for j, hh in enumerate(hd): d.text((cx(j) + 8, ty + 10), hh if len(hd) < 5 else hh.split()[0], font=f(1, 22), fill="#888")
            d.line([x + 24, ty + 46, x + colw - 16, ty + 46], fill="#e5e5e5", width=2)
            for r in t["rows"]:
                ty += 48; hl = r[0] == t["selected"]
                if hl:
                    ov = Image.new("RGBA", (int(colw - 36), 42), c + "2e"); im.paste(ov, (int(x + 20), int(ty + 2)), ov)
                for j, v in enumerate(r): d.text((cx(j) + 8, ty + 10), str(v), font=f(j == 0 or hl, 24), fill="#222")
            y += h + pad
    chosen = {}
    for t in CHARTS:
        if t.get("selected"): chosen.setdefault(t["kind"], []).append(t["store"] + " " + t["selected"])
    names = {"tshirt": "T-shirt", "bottoms": "Joggers", "hoodie": "Hoodie", "jacket": "Jacket"}
    d.text((pad, H - 55), " · ".join(names[k] + ": " + ", ".join(v) for k, v in chosen.items()), font=f(0, 19), fill="#555")
    im.save(os.path.join(ROOT, "wardrobe/size-charts.jpg"), quality=90)


MEASUREMENTS = {"tshirt": ["Length", "Chest width", "Sleeve"], "hoodie": ["Length", "Chest width", "Sleeve", "Hem rib"],
        "bottoms": ["Length", "Hip", "Waist", "Thigh", "Hem"], "jacket": ["Length", "Chest width"]}
TITLES = {"tshirt": ("T-shirt", "A length · B chest width · C sleeve"), "hoodie": ("Sweatshirt / hoodie", "A length · B chest width · C sleeve · D hem rib"),
          "bottoms": ("Joggers / trousers", "A length · B hip · C waist · D thigh · E hem"), "jacket": ("Short jacket / zip hoodie", "A length · B chest width")}


def draw_figure():
    G, LINE, FILL = "#1e8449", "#333", "#eef0f2"
    W, PW, pad, DRAW = 1600, 760, 26, 640
    rows = {}
    for k in MEASUREMENTS:
        lst = [t for t in CHARTS if t["kind"] == k and t.get("selected")]; labels = [t["store"] + " " + t["selected"] for t in lst]
        out = []
        for t, lb in zip(lst, labels):
            if labels.count(lb) > 1: lb += " (" + t["model"].split()[0] + ")"
            r = next((x for x in t["rows"] if x[0] == t["selected"]), None)
            if r is None: print("warning: chosen size not in chart, skipped:", lb); continue
            m = dict(zip(t["columns"], r[1:]))
            out.append([lb] + [m.get(h, "—") for h in MEASUREMENTS[k]])
        rows[k] = out
    ph = [DRAW + 50 * (max(len(rows["tshirt"]), len(rows["hoodie"])) + 1) + 40,
          DRAW + 50 * (max(len(rows["bottoms"]), len(rows["jacket"])) + 1) + 40]
    im = Image.new("RGB", (W, 140 + sum(ph) + 3 * pad), BG); d = ImageDraw.Draw(im)
    d.text((pad + 10, 30), "Chosen sizes · on the figure", font=f(1, 44), fill="#222")
    d.text((pad + 10, 92), "cm · laid flat · letters match the chart columns", font=f(0, 23), fill="#555")

    def dash(x1, y1, x2, y2, seg=10):
        L = math.hypot(x2 - x1, y2 - y1); n = int(L // seg)
        for i in range(0, n, 2):
            a = i / n; b = min((i + 1) / n, 1); d.line([x1 + (x2 - x1) * a, y1 + (y2 - y1) * a, x1 + (x2 - x1) * b, y1 + (y2 - y1) * b], fill=G, width=3)

    def lab(x, y, t):
        d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=G); bb = d.textbbox((0, 0), t, font=f(1, 26)); d.text((x - (bb[2] - bb[0]) / 2, y - 17), t, font=f(1, 26), fill="white")

    def shape(pts):
        d.polygon(pts, fill=FILL); d.line(pts + [pts[0]], fill=LINE, width=3)

    def panel(px, py, ph, k):
        d.rounded_rectangle([px, py, px + PW, py + ph], 18, fill="white", outline="#ddd")
        d.text((px + 28, py + 22), TITLES[k][0], font=f(1, 32), fill="#222"); d.text((px + 28, py + 66), TITLES[k][1], font=f(0, 23), fill="#666")
        hd = [""] + [chr(65 + i) for i in range(len(MEASUREMENTS[k]))]; ty = py + DRAW; cw = (PW - 56 - 290) / (len(hd) - 1)
        cx = lambda j: px + 28 + (0 if j == 0 else 290 + (j - 1) * cw)
        for j, h in enumerate(hd): d.text((cx(j), ty), h, font=f(1, 23), fill=G)
        d.line([px + 24, ty + 36, px + PW - 24, ty + 36], fill="#e5e5e5", width=2)
        for i, r in enumerate(rows[k]):
            yy = ty + 48 + i * 50
            if i % 2 == 0: d.rectangle([px + 22, yy - 6, px + PW - 22, yy + 38], fill="#f6f8f7")
            for j, v in enumerate(r): d.text((cx(j), yy), str(v), font=f(j == 0, 23), fill="#222")

    # t-shirt
    px, py = pad, 140; panel(px, py, ph[0], "tshirt"); c = px + 380; t = py + 130
    shape([(c-60,t),(c-140,t+20),(c-245,t+80),(c-200,t+160),(c-135,t+130),(c-135,t+370),(c+135,t+370),(c+135,t+130),(c+200,t+160),(c+245,t+80),(c+140,t+20),(c+60,t)])
    d.arc([c-60,t-40,c+60,t+40],0,180,fill=LINE,width=3)
    dash(c-135,t+150,c+135,t+150); lab(c,t+150,"B"); dash(c+175,t+15,c+175,t+370); lab(c+175,t+260,"A"); dash(c-140,t+22,c-222,t+120); lab(c-195,t+60,"C")
    # hoodie
    px = pad * 2 + PW; panel(px, py, ph[0], "hoodie"); c = px + 380; t = py + 215
    shape([(c-70,t),(c-150,t+25),(c-185,t+60),(c-250,t+330),(c-205,t+340),(c-150,t+120),(c-150,t+330),(c+150,t+330),(c+150,t+120),(c+205,t+340),(c+250,t+330),(c+185,t+60),(c+150,t+25),(c+70,t)])
    shape([(c-70,t),(c-85,t-70),(c,t-105),(c+85,t-70),(c+70,t)]); d.rectangle([c-150,t+300,c+150,t+330],outline=LINE,width=2)
    dash(c-150,t+150,c+150,t+150); lab(c,t+150,"B"); dash(c-150,t+345,c+150,t+345); lab(c,t+345,"D"); dash(c+270,t-10,c+270,t+330); lab(c+270,t+200,"A"); dash(c-160,t+40,c-232,t+320); lab(c-196,t+180,"C")
    # joggers
    px = pad; py = 140 + ph[0] + pad; panel(px, py, ph[1], "bottoms"); c = px + 330; t = py + 140
    shape([(c-110,t),(c+110,t),(c+130,t+80),(c+150,t+430),(c+20,t+430),(c,t+120),(c-20,t+430),(c-150,t+430),(c-130,t+80)])
    d.rectangle([c-110,t,c+110,t+30],outline=LINE,width=2); d.line([c,t+30,c,t+120],fill=LINE,width=2)
    dash(c-110,t+15,c+110,t+15); lab(c+150,t+15,"C"); dash(c-128,t+90,c+128,t+90); lab(c+170,t+95,"B"); dash(c-145,t+300,c-15,t+300); lab(c-185,t+300,"D")
    dash(c-150,t+445,c-20,t+445); lab(c-85,t+470,"E"); dash(c+200,t,c+200,t+430); lab(c+200,t+230,"A")
    # jacket
    px = pad * 2 + PW; panel(px, py, ph[1], "jacket"); c = px + 380; t = py + 150
    shape([(c-60,t),(c-150,t+20),(c-190,t+60),(c-250,t+300),(c-205,t+310),(c-150,t+120),(c-150,t+300),(c+150,t+300),(c+150,t+120),(c+205,t+310),(c+250,t+300),(c+190,t+60),(c+150,t+20),(c+60,t)])
    d.polygon([(c-60,t),(c-95,t+10),(c,t+70),(c+95,t+10),(c+60,t)], fill="#dfe3e6"); d.line([(c-60,t),(c-95,t+10),(c,t+70),(c+95,t+10),(c+60,t)], fill=LINE, width=3)
    d.line([c,t+60,c,t+300],fill=LINE,width=3); dash(c-150,t+150,c+150,t+150); lab(c-70,t+150,"B"); dash(c+270,t-10,c+270,t+300); lab(c+270,t+160,"A")
    im.save(os.path.join(ROOT, "wardrobe/size-model.jpg"), quality=90)


if __name__ == "__main__":
    draw_charts(); draw_figure(); print("updated wardrobe/size-charts.jpg and wardrobe/size-model.jpg")
