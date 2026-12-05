#!/usr/bin/env python3
"""Night Wire - Friday 4 December 2026, dark full-bleed edition (b253)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
BG = (7, 10, 18); PANEL = (16, 22, 38); PANEL2 = (20, 28, 48)
INK = (245, 247, 252); MUT = (178, 190, 214); DIM = (132, 146, 176)
AMBER = (255, 176, 32); CYAN = (64, 224, 255); RED = (255, 82, 82)
GREEN = (72, 230, 160); VIOLET = (190, 140, 255); PINK = (255, 120, 190)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(s, b=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf"), s)
img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img, "RGBA")
# subtle starfield / grid texture on the dark ground
for i in range(0, W, 32):
    d.line([(i, 0), (i, H)], fill=(255, 255, 255, 10))
for i in range(0, H, 32):
    d.line([(0, i), (W, i)], fill=(255, 255, 255, 8))
for n in range(180):
    x = (n * 197) % W; y = (n * 131) % H
    d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, 46))

def wrap(text, font, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, leading=None, max_lines=9):
    leading = leading or font.size + 3
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += leading
    return y

def panel(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 9, fill=PANEL, outline=accent, width=2)
    d.rounded_rectangle([x, y, x + w, y + 6], 3, fill=accent)

def badge(x, y, num, accent):
    d.ellipse([x, y, x + 24, y + 24], fill=accent)
    t = str(num); f = F(13)
    d.text((x + 12 - d.textlength(t, font=f) / 2, y + 4), t, font=f, fill=(8, 10, 16))

# ---------- ticker + masthead ----------
d.rectangle([0, 0, W, 36], fill=AMBER)
d.text((12, 9), "TICKER   BTC ~$51,100  •  BRENT ~$93  •  GOLD ~$3,735/oz  •  "
       "SENSEX 83,796.94  •  STOXX 654.91  •  RBI 6.00%",
       font=F(14), fill=(20, 14, 0))
d.text((12, 44), "NIGHT WIRE", font=F(52), fill=INK)
d.text((382, 60), "FRIDAY 4 DECEMBER 2026", font=F(24), fill=CYAN)
d.text((384, 92), "WORLD NEWS IN ONE IMAGE  •  41 STORIES  •  SOURCES ON EVERY CARD",
       font=F(13), fill=MUT)
d.rectangle([12, 116, 1012, 119], fill=RED)

# ---------- miniature scenes, one per lead card ----------
def scene(kind, x, y, w, h, a):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=(10, 16, 30))
    cx, cy = x + w // 2, y + h // 2
    if kind == "blast":
        for r, c in [(26, RED), (18, AMBER), (10, (255, 240, 180))]:
            pts = [(cx + r * math.cos(i * 2.4), cy + r * 0.72 * math.sin(i * 2.4)) for i in range(14)]
            d.polygon(pts, fill=c)
        d.rectangle([x + 8, y + h - 10, x + w - 8, y + h - 5], fill=DIM)
    elif kind == "factory":
        d.rectangle([x + 18, cy, x + w - 18, y + h - 7], fill=(70, 90, 130))
        for i in range(3):
            d.rectangle([x + 28 + i * 34, y + 8, x + 40 + i * 34, cy + 4], fill=(95, 115, 155))
            d.ellipse([x + 24 + i * 34, y + 2, x + 46 + i * 34, y + 14], fill=(200, 210, 230, 150))
        d.polygon([(cx, y + 4), (cx - 9, cy - 4), (cx + 9, cy - 4)], fill=RED)
    elif kind == "tents":
        d.rectangle([x, y + h - 13, x + w, y + h], fill=(30, 90, 170))
        for i, tx in enumerate([x + 14, cx - 22, x + w - 58]):
            d.polygon([(tx, y + h - 12), (tx + 22, y + 12), (tx + 44, y + h - 12)],
                      fill=[AMBER, CYAN, GREEN][i])
        for i in range(6):
            d.line([(x + 12 + i * 26, y + 5), (x + 6 + i * 26, y + 16)], fill=CYAN, width=2)
    elif kind == "tanker":
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(24, 80, 150))
        d.polygon([(x + 16, cy + 8), (x + w - 16, cy + 8), (x + w - 30, y + h - 10),
                   (x + 30, y + h - 10)], fill=(150, 60, 60))
        d.rectangle([x + 34, cy - 4, x + w - 34, cy + 8], fill=(210, 170, 90))
        for i in range(3):
            fx = x + 44 + i * 42
            d.polygon([(fx, cy - 4), (fx + 8, y + 4), (fx + 16, cy - 4)], fill=AMBER)
        d.ellipse([cx - 6, y + h - 11, cx + 6, y + h - 1], fill=INK)
    elif kind == "phone":
        d.rounded_rectangle([cx - 42, y + 7, cx + 42, y + h - 7], 8, fill=(240, 244, 255))
        for i in range(3):
            d.rectangle([cx - 32, y + 15 + i * 10, cx + 30 - i * 14, y + 19 + i * 10], fill=DIM)
        d.line([(cx - 34, y + h - 8), (cx + 34, y + 8)], fill=RED, width=5)
    elif kind == "jobs":
        for i, bh in enumerate([30, 26, 34, 12]):
            bx = x + 26 + i * 36
            d.rectangle([bx, y + h - 8 - bh, bx + 22, y + h - 8],
                        fill=RED if i == 3 else GREEN)
        d.line([(x + 18, y + 12), (x + w - 22, y + h - 18)], fill=AMBER, width=4)
        d.polygon([(x + w - 22, y + h - 18), (x + w - 38, y + h - 20),
                   (x + w - 28, y + h - 32)], fill=AMBER)
    elif kind == "rate":
        d.ellipse([cx - 58, cy - 20, cx - 18, cy + 20], fill=AMBER)
        d.text((cx - 49, cy - 12), "%", font=F(24), fill=(30, 20, 0))
        d.line([(cx - 4, y + h - 10), (cx + 52, y + 10)], fill=GREEN, width=6)
        d.polygon([(cx + 52, y + 10), (cx + 30, y + 12), (cx + 48, y + 28)], fill=GREEN)
        d.text((cx + 2, cy + 8), "6.00", font=F(17), fill=INK)
    elif kind == "btc":
        d.ellipse([cx - 24, cy - 22, cx + 24, cy + 22], fill=(247, 147, 26))
        d.text((cx - 8, cy - 15), "B", font=F(28), fill=(40, 24, 0))
        pts = [(x + 14, y + 12), (cx - 34, y + 18), (cx + 36, cy + 8), (x + w - 14, y + h - 8)]
        d.line(pts, fill=RED, width=4)
    elif kind == "chip":
        d.rounded_rectangle([cx - 26, cy - 20, cx + 26, cy + 20], 5, fill=(36, 60, 110),
                            outline=CYAN, width=3)
        d.text((cx - 16, cy - 10), "AI", font=F(20), fill=CYAN)
        for i in range(5):
            px = cx - 22 + i * 11
            d.line([(px, cy - 20), (px, cy - 28)], fill=CYAN, width=3)
            d.line([(px, cy + 20), (px, cy + 28)], fill=CYAN, width=3)
        d.line([(x + 16, y + 10), (x + w - 18, y + 10)], fill=RED, width=3)
    elif kind == "court":
        for i in range(4):
            px = x + 30 + i * 34
            d.rectangle([px, y + 16, px + 12, y + h - 12], fill=(220, 226, 240))
        d.polygon([(x + 16, y + 16), (cx, y + 3), (x + w - 16, y + 16)], fill=AMBER)
        d.rectangle([x + 14, y + h - 12, x + w - 14, y + h - 6], fill=AMBER)
    elif kind == "sub":
        d.ellipse([x + 14, cy - 12, x + w - 14, cy + 16], fill=(90, 110, 150))
        d.rectangle([cx - 16, cy - 24, cx + 18, cy - 8], fill=(110, 130, 170))
        d.polygon([(x + w - 18, cy), (x + w - 4, cy - 14), (x + w - 4, cy + 14)], fill=DIM)
        for i in range(4):
            d.ellipse([x + 36 + i * 28, cy - 3, x + 44 + i * 28, cy + 5], fill=CYAN)
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(20, 70, 140))
    elif kind == "missile":
        d.line([(x + 16, y + h - 8), (cx + 18, y + 12)], fill=RED, width=5)
        d.polygon([(cx + 18, y + 12), (cx + 2, y + 16), (cx + 16, y + 28)], fill=AMBER)
        d.ellipse([cx + 8, y + 6, cx + 44, y + 34], outline=CYAN, width=4)
        for i in range(4):
            bx = x + w - 58 + i * 13
            d.rectangle([bx, y + h - 24 - (i % 2) * 10, bx + 9, y + h - 6], fill=(120, 140, 180))

def card(x, y, w, h, num, kicker, head, body, src, accent, kind):
    panel(x, y, w, h, accent)
    scene(kind, x + 7, y + 9, w - 14, 38, accent)
    badge(x + 9, y + 11, num, accent)
    kf = F(9); kw = d.textlength(kicker, font=kf)
    d.rounded_rectangle([x + w - 12 - kw, y + 12, x + w - 6, y + 27], 4, fill=(6, 9, 16))
    d.text((x + w - 9 - kw, y + 15), kicker, font=kf, fill=accent)
    yy = block(x + 8, y + 51, head, F(14), w - 16, INK, 16, 2)
    block(x + 8, yy + 1, body, F(10, False), w - 16, MUT, 12, 3)
    d.text((x + 8, y + h - 15), src, font=F(9), fill=DIM)

# ---------- lead cards around the central hero ----------
CW, GAP = 188, 8
XS = [12 + i * (CW + GAP) for i in range(4)]
card(XS[0], 124, CW, 138, 2, "RUSSIA · SAROV", "5 dead at nuclear-weapons centre",
     "Thu-night blast, revealed Fri: powder charge self-detonated. Radiation normal.", "Reuters · AP — OFFICIAL", RED, "blast")
card(XS[1], 124, CW, 138, 3, "UKRAINE · WAR", "Explosive plant hit in Dzerzhinsk",
     "Ukraine: Sverdlov plant struck overnight into Fri; 2 industrial sites damaged.", "Reuters · Ukraine GS — REPORTED", AMBER, "factory")
card(XS[2], 124, CW, 138, 4, "GAZA · AID", "Camps are 'disaster zones'",
     "Winter committee Fri urges higher ground. 22,500 tents flooded/damaged (Thu).", "Anadolu · ANTARA — REPORTED", CYAN, "tents")
card(XS[3], 124, CW, 138, 5, "IRAN · HORMUZ", "IRGC: 3 tankers hit mines, burned",
     "Fri claim: 2 north of Khasab, 1 near Musandam. Unverified independently.", "AP · Arab News — CLAIM", PINK, "tanker")

# ---------- HERO, centre ----------
HX, HY, HW, HH = 12, 268, 776, 228
panel(HX, HY, HW, HH, RED)
# hero scene: Papuan highland valley at dusk, houses, smoke, flood plain
sx, sy, sw, sh = HX + 8, HY + 10, 356, HH - 20
d.rounded_rectangle([sx, sy, sx + sw, sy + sh], 8, fill=(24, 20, 52))
d.ellipse([sx + 252, sy + 18, sx + 316, sy + 82], fill=(255, 150, 70))
for pts, c in [([(sx, sy + 150), (sx + 110, sy + 52), (sx + 220, sy + 150)], (38, 74, 66)),
               ([(sx + 120, sy + 158), (sx + 238, sy + 44), (sx + sw, sy + 158)], (28, 58, 62)),
               ([(sx, sy + sh), (sx, sy + 150), (sx + sw, sy + 158), (sx + sw, sy + sh)],
                (18, 44, 40))]:
    d.polygon(pts, fill=c)
for i in range(7):  # village houses with lit windows
    hx = sx + 26 + i * 46; hy = sy + 158 + (i % 3) * 12
    d.rectangle([hx, hy, hx + 30, hy + 22], fill=(92, 64, 44))
    d.polygon([(hx - 4, hy), (hx + 15, hy - 14), (hx + 34, hy)], fill=(140, 84, 48))
    d.rectangle([hx + 11, hy + 8, hx + 19, hy + 16], fill=AMBER)
for i in range(5):  # smoke columns
    px = sx + 60 + i * 58
    d.ellipse([px, sy + 66 - i * 6, px + 34, sy + 96 - i * 6], fill=(210, 214, 226, 110))
d.rectangle([sx, sy + sh - 16, sx + sw, sy + sh], fill=(28, 92, 160))
badge(HX + 16, HY + 16, 1, RED)
d.rounded_rectangle([HX + 44, HY + 16, HX + 286, HY + 40], 6, fill=(6, 9, 16))
d.text((HX + 52, HY + 21), "INDONESIA · PAPUA — LEAD STORY", font=F(13), fill=RED)
tx = HX + 378
d.text((tx, HY + 14), "INDONESIA · PAPUA", font=F(14), fill=RED)
d.text((tx + 238, HY + 15), "Reuters · AP — OFFICIAL", font=F(11), fill=DIM)
yy = block(tx, HY + 36, "64 dead in Papua–Kendari unrest toll", F(28), 382, INK, 31, 3)
yy = block(tx, yy + 5, "Police Friday: 62 in Papua + 2 Kendari, 69 injured, "
           "11,111 displaced; Wamena 39 dead. Riots 1–2 Dec.", F(13, False), 382, MUT, 17, 3)
for i, (big, small) in enumerate([("64", "TOTAL DEAD"), ("69", "INJURED"),
                                  ("11,111", "DISPLACED"), ("39", "WAMENA DEAD")]):
    bx = tx + i * 97
    d.rounded_rectangle([bx, HY + HH - 52, bx + 90, HY + HH - 12], 7,
                        fill=PANEL2, outline=RED, width=1)
    d.text((bx + 8, HY + HH - 48), big, font=F(20), fill=AMBER)
    d.text((bx + 8, HY + HH - 24), small, font=F(9), fill=MUT)
# source line sits beside the hero kicker, above the stat boxes

card(XS[0], 502, CW, 142, 6, "RUSSIA · UK/FRANCE", "Transcript row escalates",
     "UK envoy Casey calls Burnham–Macron transcript fake; France summons Russian official.", "Reuters · AP — CONFIRMED", VIOLET, "phone")
card(XS[1], 502, CW, 142, 7, "UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
     "Vs forecast +90,000. Jobless 4.1% to 4.0%; Oct revised +144,000.", "Reuters · BLS — OFFICIAL", GREEN, "jobs")
card(XS[2], 502, CW, 142, 8, "INDIA · RATES", "RBI hikes repo 50bp to 6.00%",
     "From 5.50%, MPC 5–1. Oct inflation 6.09%, above 6% cap.", "RBI · Reuters — OFFICIAL", AMBER, "rate")
card(XS[3], 502, CW, 142, 9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "~$51,100 Fri, lowest since Aug 2024. US BTC ETFs lost $715.6m Thu.", "CoinDesk · Reuters — TODAY", AMBER, "btc")
card(XS[0], 650, CW, 142, 10, "TECH · OPENAI", "OpenAI revenue flat ~$50bn",
     "WSJ: annualised to Nov, flat ~2 months, ~20% below Q4 target. Nvidia ~-4%.", "WSJ · Investopedia — REPORTED", CYAN, "chip")
card(XS[1], 650, CW, 142, 11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Fri, N. Korea drone case. Kim 23 yrs; Yeo 10 yrs.", "Reuters · Yonhap — CONFIRMED", VIOLET, "court")
card(XS[2], 650, CW, 142, 12, "NORTH KOREA · SUB", "Nuclear sub exterior nearing end",
     "S. Korean intel Fri: 8,700-ton boat, final construction stage. Reactor unclear.", "Reuters · Yonhap — REPORTED", CYAN, "sub")
card(XS[3], 650, CW, 142, 13, "SAUDI ARABIA · HOUTHI", "Missile intercepted toward Riyadh",
     "Houthi cruise missile stopped Fri, 2nd straight night. Debris injuring 4: Thu.", "Al Jazeera · SPA — REPORTED", RED, "missile")

# ---------- right strip: schematic map with pins 1-13 ----------
RX, RW = 796, 216
panel(RX, 124, RW, 346, CYAN)
d.text((RX + 10, 132), "WHERE IT HAPPENED", font=F(14), fill=CYAN)
d.text((RX + 10, 152), "schematic map · pins = card numbers", font=F(9, False), fill=DIM)
MX, MY, MW, MH = RX + 8, 172, RW - 16, 252
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 8, fill=(12, 34, 58))
# stylised continents (lon/lat-ish blobs, deliberately schematic)
LAND = [(42, 60), (128, 84), (168, 118), (148, 150), (168, 196), (128, 232),
        (92, 210), (70, 160), (46, 120)]
for cx0, cy0, rw, rh, c in [(0.20, 0.26, 0.30, 0.30, (44, 96, 84)),
                            (0.27, 0.62, 0.18, 0.30, (52, 110, 80)),
                            (0.55, 0.30, 0.34, 0.34, (58, 104, 88)),
                            (0.53, 0.58, 0.20, 0.28, (70, 116, 82)),
                            (0.82, 0.72, 0.20, 0.16, (84, 122, 84))]:
    pts = [(MX + (cx0 + (px - 100) / 220 * rw * 2) * MW,
            MY + (cy0 + (py - 145) / 220 * rh * 2) * MH) for px, py in LAND]
    d.polygon(pts, fill=c)
PINS = {1: (0.90, 0.66), 2: (0.63, 0.20), 3: (0.66, 0.26), 4: (0.58, 0.40),
        5: (0.68, 0.44), 6: (0.52, 0.22), 7: (0.16, 0.34), 8: (0.74, 0.50),
        9: (0.38, 0.52), 10: (0.11, 0.30), 11: (0.86, 0.36), 12: (0.89, 0.30),
        13: (0.62, 0.48)}
for num, (fx, fy) in PINS.items():
    px, py = MX + fx * MW, MY + fy * MH
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=INK, width=1)
    t = str(num); f = F(10)
    d.text((px - d.textlength(t, font=f) / 2, py - 6), t, font=f, fill=INK)
d.text((RX + 10, MY + MH + 8), "1 Papua · 7 US jobs · 10 OpenAI", font=F(10), fill=MUT)
d.text((RX + 10, MY + MH + 24), "5 Hormuz · 8 India · 13 Riyadh", font=F(10), fill=MUT)

# ---------- right strip: DATE CHECK quarantine ----------
panel(RX, 476, RW, 316, AMBER)
d.text((RX + 10, 484), "DATE CHECK", font=F(17), fill=AMBER)
d.text((RX + 10, 506), "NOT FRIDAY — QUARANTINE", font=F(11), fill=RED)
QUAR = ["Kyiv mall attack, 4 dead — Thu",
        "Gaza 22,500 tents figure — Thu",
        "Houthi debris injures 4 — Thu",
        "1-tanker Hormuz claim — Thu",
        "Sarov blast Thu night, told Fri",
        "Ethiopia: passed Thu, proclaimed Fri",
        "Canada emissions / Bill C-39 — Thu",
        "UBS billionaires report — Thu",
        "Europa Clipper flyby — Thu 20:14 UTC",
        "Nepal 3,915 declared dead — 3 Dec",
        "WMO El Niño warning — 3 Dec",
        "Huang Senate testimony — 3 Dec",
        "Check dates before believing."]
yy = 526
for q in QUAR:
    d.ellipse([RX + 10, yy + 5, RX + 16, yy + 11], fill=AMBER)
    yy = block(RX + 22, yy, q, F(10, False), RW - 32, MUT, 13, 3) + 4

# ---------- ALSO 14-41 ----------
panel(12, 798, 1000, 214, GREEN)
d.text((22, 806), "ALSO ON FRIDAY 4 DECEMBER — STORIES 14–41", font=F(16), fill=GREEN)
ALSO = [
 "14 OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters",
 "15 EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
 "16 Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws guilty, life jail, Hong Kong — AP · BBC",
 "18 Ethiopia parliament: amended constitution effective 8 Dec — Abay/Fana · EBC",
 "19 France/UK lead Paris talks, ~40 nations, Russia 'shadow fleet' — Reuters · Le Monde",
 "20 Estonia: would close Baltic Sea to Russia if EU/NATO attacked — RND · DW",
 "21 Kyiv day of mourning; sometimes 700 MW vs 1,600 MW needed — Reuters · SRN",
 "22 Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA · MEE",
 "23 Trump: Putin not expected at G20 Florida 14–15 Dec — AP · NY Post",
 "24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters · AP",
 "25 Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters",
 "26 France to back EU authorisation of Tesla assisted driving — Reuters",
 "27 Six EU public banks plan at least €500m defence infrastructure funds — Reuters",
 "28 Tesla sends assisted-driving upgrade to some China models — Reuters · CarNewsChina",
 "29 Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
 "30 AirAsia carbon surcharge RM2–RM15 on intl flights from 15 Jan — Reuters · AFP",
 "31 Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — Hindu BL · TradeBrains",
 "32 STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains — Reuters · Sharecast",
 "33 Brent ~$93, gold ~$3,735/oz in Friday snapshot — Moneycontrol · Hindu BL",
 "34 Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 — BBC · F1i",
 "35 Real Madrid extend captain Valverde to 30 June 2031 — Real Madrid · Reuters",
 "36 Andhra chase 204/5, beat Punjab 203/8, reach first final — IANS · UniqueScores",
 "37 KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters · ESPNcricinfo",
 "38 Amarinder Singh quits BJP, returns to Congress after 5 yrs — Hindu BL",
 "39 Esther Wanja Muthoni back in Kenya with baby; sentence quashed 28 Nov — People Daily",
 "40 M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Is., 10 km deep — USGS",
 "41 Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final vs Andhra Sun — Hollywoodbets",
]
for i, line in enumerate(ALSO):
    col, row = divmod(i, 14)
    d.text((22 + col * 498, 832 + row * 12.6), line, font=F(10, False), fill=INK)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, img.size, os.path.getsize(out))
