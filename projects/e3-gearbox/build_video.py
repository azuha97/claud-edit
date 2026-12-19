#!/usr/bin/env python3
"""Generate the HyperFrames composition for the E3 Gearbox Treatment ad.

Reads video/assets/audio/transcript.json (Whisper word timings of the VO),
corrects caption spelling against the approved script, and writes
video/index.html, video/compositions/*.html and video/assets/captions-words.json.

Re-run after replacing the VO:  python3 build_video.py
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE / "video"
COMP = V / "compositions"
W, H = 1080, 1920

# ---------------------------------------------------------------- captions
# Display text for each Whisper token, by position (118 tokens).
# "a|b" splits one token into two words; "+" merges the token into the previous word.
DISPLAY = [
    "Kereta", "auto", "awak", "menyentap", "bila", "masuk", "gear", "D|atau", "R?",
    "Atau", "RPM", "naik", "tinggi,", "tapi", "kereta", "lambat", "nak", "bergerak?",
    "Dah", "tukar", "minyak", "gearbox,", "tapi", "masalah", "masih", "sama.",
    "Selalunya,", "puncanya", "oil", "seal", "dalam", "gearbox", "yang", "dah", "keras", "dan", "mengecut.",
    "Bila", "seal", "tak", "kedap,", "tekanan", "minyak", "bocor,", "dan", "gear", "tak", "mencengkam", "dengan", "kemas.",
    "Sebab", "tu,", "cuba", "E3", "Gearbox", "Treatment.",
    "Formulanya", "meresap", "ke", "dalam", "seal,", "bantu", "ia", "kembang", "dan", "kedap", "semula.",
    "Pertukaran", "gear", "jadi", "lebih", "lembut,", "tanpa", "perlu", "buka", "gearbox.",
    "Cara", "guna", "senang:", "tuang", "dua", "botol", "terus", "ke", "lubang", "dipstick.", "+",
    "Sesuai", "untuk", "gearbox", "auto|biasa", "dan", "CVT.",
    "Ikhtiar", "dulu", "dengan", "E3,", "sebelum", "keluar", "ribuan", "ringgit", "untuk", "overhaul.",
    "Satu", "botol,", "RM69.", "+", "Ambil", "dua", "lebih", "jimat,", "cuma", "RM110.", "+",
    "Tekan", "beg", "kuning", "sekarang!",
]
# Whisper token index where each scene's sentence starts (scene 1..12).
SCENE_TOKEN = [0, 9, 18, 26, 37, 50, 56, 67, 76, 87, 93, 103]
TAIL = 2.5  # hold after the last word (closing lines need >= 2 s)


def load_words():
    raw = json.loads((V / "assets/audio/transcript.json").read_text())
    assert len(raw) == len(DISPLAY), f"transcript has {len(raw)} tokens, map has {len(DISPLAY)}"
    words = []
    for tok, disp in zip(raw, DISPLAY):
        s, e = float(tok["start"]), float(tok["end"])
        if disp == "+":
            words[-1]["end"] = e
            continue
        parts = disp.split("|")
        step = (e - s) / len(parts)
        for i, p in enumerate(parts):
            words.append({"text": p, "start": round(s + i * step, 3), "end": round(s + (i + 1) * step, 3)})
    for i, w in enumerate(words):
        w["id"] = f"w{i}"
    return raw, words


def group_words(words, stop):
    groups, cur = [], []
    for i, w in enumerate(words):
        if w["start"] >= stop:
            break
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        end_sentence = w["text"][-1] in ".?!:,"
        pause = nxt is None or nxt["start"] - w["end"] >= 0.15
        if end_sentence or pause or len(cur) == 3 or (nxt and nxt["start"] >= stop):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


# ---------------------------------------------------------------- scenes
WARN = '<svg class="ico" viewBox="0 0 64 64"><path d="M32 4 62 58H2Z" fill="#ffcc00" stroke="#000" stroke-width="3" stroke-linejoin="round"/><rect x="29" y="22" width="6" height="20" rx="2" fill="#000"/><circle cx="32" cy="49" r="3.6" fill="#000"/></svg>'
CHECK = '<svg class="ico" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#22c55e" stroke="#000" stroke-width="3"/><path d="M18 33l9 9 19-20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DROP = '<svg class="ico" viewBox="0 0 64 64"><path d="M32 4C22 20 12 31 12 42a20 20 0 0 0 40 0C52 31 42 20 32 4Z" fill="#ffc531" stroke="#000" stroke-width="3"/><path d="M22 42a10 10 0 0 0 8 10" fill="none" stroke="#fff8" stroke-width="4" stroke-linecap="round"/></svg>'
BASKET = '<svg class="basket" viewBox="0 0 64 64"><path d="M8 24h48l-6 30H14Z" fill="#111" /><path d="M20 24 28 8M44 24 36 8" stroke="#111" stroke-width="5" stroke-linecap="round"/><path d="M22 32v14M32 32v14M42 32v14" stroke="#ffd000" stroke-width="4" stroke-linecap="round"/></svg>'

SCENES = [
    # id, image, theme, icon, headline lines, extra kind
    ("s01", "s01.png", "neon", WARN, ["MASUK GEAR", "[r]TERSENTAP?[/r]"], "shake:1.13,3.43"),
    ("s02", "s02.png", "neon", "", ["RPM TINGGI,", "[r]KERETA[/r]", "[r]TAK GERAK![/r]"], "shake:1.1,1.6"),
    ("s03", "s03.png", "neon", "", ["TUKAR MINYAK", "[r]TAK SETTLE![/r]"], ""),
    ("s04", "s04.png", "blue", WARN, ["OIL SEAL", "[r]KERAS &[/r]", "[r]MENGECUT![/r]"], "push"),
    ("s05", "s05.png", "blue", "", ["TEKANAN", "MINYAK", "[r]BOCOR![/r]"], "shake:2.25,3.4"),
    ("s06", None, "gold", "", ["[g]E3[/g] GEARBOX", "TREATMENT"], "reveal"),
    ("s07", "s07.png", "gold", CHECK, ["OIL SEAL", "[gr]KEMBALI[/gr]", "[gr]KEDAP[/gr]"], ""),
    ("s08", "s08.png", "gold", "", ["GEAR LEMBUT", "[g]TANPA BUKA[/g]", "[g]SKRU[/g]"], ""),
    ("s09", "s09.png", "gold", DROP, ["TUANG [g]2 BOTOL[/g]", "KE LUBANG", "DIPSTICK"], ""),
    ("s10", "s10.png", "gold", "", ["SESUAI", "[gr]AUTO & CVT[/gr]"], "checks"),
    ("s11", "s11.png", "gold", "", ["ELAK OVERHAUL", "[r]RIBUAN[/r]", "[r]RINGGIT![/r]"], "shield"),
    ("s12", None, "gold", "", [], "price"),
]


def markup(line):
    for tag, cls in (("r", "acc-r"), ("g", "acc-g"), ("gr", "acc-gr")):
        line = line.replace(f"[{tag}]", f'<span class="{cls}">').replace(f"[/{tag}]", "</span>")
    return line


def plain_len(line):
    for t in ("[r]", "[/r]", "[g]", "[/g]", "[gr]", "[/gr]"):
        line = line.replace(t, "")
    return len(line)


def headline_html(sid, icon, lines, dur):
    if not lines:
        return ""
    longest = max(plain_len(l) + (2 if (icon and i == 0) else 0) for i, l in enumerate(lines))
    size = min(84, int(650 / (longest * 0.76)))
    rows = []
    for i, l in enumerate(lines):
        ico = icon if (icon and i == 0) else ""
        rows.append(f'<div class="hl-line">{ico}{markup(l)}</div>')
    return (
        f'<div id="{sid}-hl" class="hl clip" data-start="0.2" data-duration="{dur - 0.2:.3f}" data-track-index="1">'
        f'<div id="{sid}-hli" class="hl-inner" data-layout-allow-overflow style="font-size:{size}px">{"".join(rows)}</div></div>'
    )


def headline_js(sid, dur):
    return f"""
    tl.fromTo("#{sid}-hli", {{opacity: 0, scale: 1.3, filter: "blur(12px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "power3.out"}}, 0.2);
    tl.fromTo("#{sid}-hli", {{x: 0}}, {{keyframes: [{{x: -10, duration: 0.03}}, {{x: 8, duration: 0.03}}, {{x: -4, duration: 0.03}}, {{x: 0, duration: 0.03}}]}}, 0.42);
    tl.to("#{sid}-hli", {{opacity: 0, y: -12, duration: 0.14, ease: "power2.in"}}, {dur - 0.17:.3f});"""


def sparks_html(sid, n, seed):
    rnd = random.Random(seed)
    out, js = [], []
    for i in range(n):
        x, y = rnd.uniform(40, 1040), rnd.uniform(200, 1800)
        sz = rnd.uniform(3, 8)
        rise = rnd.uniform(140, 420)
        out.append(f'<div id="{sid}-sp{i}" class="spark" style="left:{x:.0f}px;top:{y:.0f}px;width:{sz:.1f}px;height:{sz:.1f}px"></div>')
        js.append((f"#{sid}-sp{i}", rise, rnd.uniform(0.25, 0.9)))
    return "".join(out), js


def bg_block(sid, img, push=False):
    s0, s1 = (1.14, 1.32) if push else (1.14, 1.22)
    html = (
        f'<div id="{sid}-bgw" class="bgw"><img id="{sid}-bg" class="bg" src="assets/img/{img}" alt="" /></div>'
        f'<div class="shade-top"></div><div class="shade-bot"></div>'
    )
    return html, (s0, s1)


def scene_file(sid, img, theme, icon, lines, extra, dur, abs_start, words):
    parts, js = [], []
    push = extra == "push"
    if img:
        h, (s0, s1) = bg_block(sid, img, push)
        parts.append(h)
        js.append(f'tl.fromTo("#{sid}-bgw", {{scale: {s0 + 0.12}, y: -90}}, {{scale: {s0}, y: -90, duration: 0.45, ease: "power3.out"}}, 0);')
        js.append(f'tl.to("#{sid}-bgw", {{scale: {s1}, y: -110, duration: {dur - 0.45:.3f}, ease: "none"}}, 0.45);')
    if extra.startswith("shake:"):
        for t in extra.split(":")[1].split(","):
            js.append(
                f'tl.to("#{sid}-shk", {{keyframes: [{{x: -16, y: 6, duration: 0.04}}, {{x: 14, y: -8, duration: 0.04}}, {{x: -10, y: 4, duration: 0.04}}, {{x: 6, y: -2, duration: 0.04}}, {{x: 0, y: 0, duration: 0.05}}]}}, {float(t):.2f});'
            )
    theme_glow = {"neon": "rgba(160,60,255,.55)", "blue": "rgba(40,140,255,.45)", "gold": "rgba(255,190,40,.55)"}[theme]

    if extra == "reveal":  # product reveal on black-gold
        sp, spj = sparks_html(sid, 26, 6)
        parts.append(f'<div class="goldbg"></div>{sp}')
        parts.append(f'<div id="{sid}-pw" class="prodw" style="top:380px;height:740px"><img id="{sid}-prod" class="prod" src="assets/img/produk-botol.png" alt="" /></div>')
        parts.append(f'<div id="{sid}-flare" class="flare"></div>')
        js.append(f'tl.fromTo("#{sid}-prod", {{scale: 0.55, opacity: 0, filter: "brightness(2.2)"}}, {{scale: 1, opacity: 1, filter: "brightness(1)", duration: 0.5, ease: "back.out(1.6)"}}, 0.02);')
        js.append(f'tl.to("#{sid}-prod", {{scale: 1.06, duration: {dur - 0.5:.3f}, ease: "none"}}, 0.52);')
        js.append(f'tl.fromTo("#{sid}-flare", {{opacity: 0.95, scale: 0.4}}, {{opacity: 0, scale: 2.4, duration: 0.6, ease: "power2.out"}}, 0.02);')
        for sel, rise, op in spj:
            js.append(f'tl.fromTo("{sel}", {{y: 0, opacity: 0}}, {{y: -{rise:.0f}, opacity: {op:.2f}, duration: {dur:.3f}, ease: "none"}}, 0);')

    if extra == "checks":
        t1 = words_time(words, "gearbox", after=abs_start) - abs_start
        t2 = words_time(words, "CVT.", after=abs_start) - abs_start
        parts.append(f'<div id="{sid}-c1" class="chk" style="left:250px;top:560px">{CHECK}</div>')
        parts.append(f'<div id="{sid}-c2" class="chk" style="left:700px;top:560px">{CHECK}</div>')
        for cid, t in (("c1", t1), ("c2", t2)):
            js.append(f'tl.fromTo("#{sid}-{cid}", {{scale: 0, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)"}}, {t:.3f});')

    if extra == "shield":
        parts.append(f'<div id="{sid}-pw" class="prodw" style="top:560px;height:500px"><img id="{sid}-prod" class="prod" src="assets/img/produk-botol.png" alt="" /></div>')
        js.append(f'tl.fromTo("#{sid}-prod", {{scale: 0.7, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.7)"}}, 0.1);')

    if extra == "price":
        sp, spj = sparks_html(sid, 30, 12)
        T = lambda txt: words_time(words, txt, after=abs_start) - abs_start
        t69, tambil, tjimat, t110, ttekan = T("RM69."), T("Ambil"), T("jimat,"), T("RM110."), T("Tekan")
        parts.append(f'<div class="goldbg"></div>{sp}')
        parts.append(f'<div id="{sid}-pw" class="prodw" style="top:300px;height:440px;left:120px;width:660px"><img id="{sid}-prod" class="prod" src="assets/img/produk-botol.png" alt="" /></div>')
        parts.append(f'<div id="{sid}-badge" class="badge"><div class="badge-t">JIMAT<br/><b>20%</b></div></div>')
        parts.append(f'<div id="{sid}-p1" class="pline" style="top:770px">1 BOTOL <span class="acc-g">RM69</span></div>')
        parts.append(f'<div id="{sid}-p2" class="pline" style="top:850px">2 BOTOL <span class="strike">RM138</span></div>')
        parts.append(f'<div id="{sid}-p3" class="pbig" style="top:925px">RM110</div>')
        parts.append(f'<div id="{sid}-cta" class="cta" style="top:1110px"><div id="{sid}-ctai" class="cta-i">{BASKET}<span>TEKAN BEG KUNING</span></div></div>')
        js.append(f'tl.fromTo("#{sid}-prod", {{scale: 0.6, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.6)"}}, 0.02);')
        js.append(f'tl.to("#{sid}-prod", {{scale: 1.05, duration: {dur - 0.5:.3f}, ease: "none"}}, 0.5);')
        js.append(f'tl.fromTo("#{sid}-p1", {{opacity: 0, x: -60}}, {{opacity: 1, x: 0, duration: 0.25, ease: "power3.out"}}, {t69:.3f});')
        js.append(f'tl.fromTo("#{sid}-p2", {{opacity: 0, x: 60}}, {{opacity: 1, x: 0, duration: 0.25, ease: "power3.out"}}, {tambil:.3f});')
        js.append(f'tl.fromTo("#{sid}-badge", {{scale: 0, rotation: -40, opacity: 0}}, {{scale: 1, rotation: -12, opacity: 1, duration: 0.35, ease: "back.out(2.2)"}}, {tjimat:.3f});')
        js.append(f'tl.fromTo("#{sid}-p3", {{opacity: 0, scale: 2.2}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "power4.out"}}, {t110:.3f});')
        js.append(f'tl.fromTo("#{sid}-shk", {{x: 0}}, {{keyframes: [{{x: -12, duration: 0.04}}, {{x: 10, duration: 0.04}}, {{x: -5, duration: 0.04}}, {{x: 0, duration: 0.05}}]}}, {t110 + 0.28:.3f});')
        js.append(f'tl.fromTo("#{sid}-ctai", {{opacity: 0, y: 40, scale: 0.8}}, {{opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)"}}, {ttekan:.3f});')
        js.append(f'tl.to("#{sid}-ctai", {{scale: 1.07, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 3}}, {ttekan + 0.35:.3f});')
        for sel, rise, op in spj:
            js.append(f'tl.fromTo("{sel}", {{y: 0, opacity: 0}}, {{y: -{rise:.0f}, opacity: {op:.2f}, duration: {dur:.3f}, ease: "none"}}, 0);')

    hl = headline_html(sid, icon, lines, dur)
    if lines:
        js.append(headline_js(sid, dur))
    js.append(f'tl.fromTo("#{sid}-flash", {{opacity: 0.55}}, {{opacity: 0, duration: 0.22, ease: "power2.out"}}, 0);')

    body = "".join(parts)
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #000; }}
    #{sid}-shk {{ position: absolute; inset: 0; }}
    #{sid}-flash {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 45%, #fff 0%, {theme_glow} 45%, transparent 80%); opacity: 0; pointer-events: none; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div id="{sid}-shk">{body}</div>
    {hl}
    <div id="{sid}-flash"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + j for j in js)}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def words_time(words, text, after):
    for w in words:
        if w["start"] >= after - 0.05 and w["text"] == text:
            return w["start"]
    raise KeyError(text)


def captions_file(groups, dur):
    items, js = [], []
    for gi, g in enumerate(groups):
        start = max(0.05, g[0]["start"] - 0.06)
        nxt = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else dur
        end = min(nxt, g[-1]["end"] + 0.35)
        spans = " ".join(f'<span id="cap-{w["id"]}" class="cw">{w["text"].upper()}</span>' for w in g)
        items.append(
            f'<div id="cap-g{gi}" class="cap clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="2">'
            f'<div id="cap-g{gi}i" class="cap-inner">{spans}</div></div>'
        )
        js.append(f'tl.fromTo("#cap-g{gi}i", {{opacity: 0, scale: 0.82}}, {{opacity: 1, scale: 1, duration: 0.1, ease: "power2.out"}}, {start:.3f});')
        for w in g:
            js.append(f'tl.fromTo("#cap-{w["id"]}", {{color: "#ffffff", scale: 1}}, {{color: "#ffd23f", scale: 1.06, duration: 0.06}}, {w["start"]:.3f});')
            js.append(f'tl.to("#cap-{w["id"]}", {{color: "#ffffff", scale: 1, duration: 0.08}}, {max(w["start"] + 0.07, min(max(w["end"], w["start"] + 0.12), end - 0.1)):.3f});')
        js.append(f'tl.to("#cap-g{gi}i", {{opacity: 0, duration: 0.08, ease: "power2.in"}}, {end - 0.08:.3f});')
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join("    " + i for i in items)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + j for j in js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""


SHARED_CSS = """
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #bgfill { position: absolute; inset: 0; background: #000; }
      .bgw { position: absolute; inset: 0; transform-origin: 50% 50%; }
      .bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
      .shade-top { position: absolute; left: 0; top: 0; width: 1080px; height: 560px; background: linear-gradient(#000d, #0000); }
      .shade-bot { position: absolute; left: 0; top: 960px; width: 1080px; height: 960px; background: linear-gradient(#0000, #000c 45%, #000f); }
      .goldbg { position: absolute; inset: 0; background: radial-gradient(ellipse 60% 30% at 50% 28%, #5a3e08 0%, #241803 45%, #000 80%); }
      .spark { position: absolute; border-radius: 50%; background: #ffcf5a; box-shadow: 0 0 10px 3px #ffb20088; }
      .flare { position: absolute; left: 240px; top: 450px; width: 600px; height: 600px; border-radius: 50%; background: radial-gradient(circle, #fff 0%, #ffd56acc 25%, #0000 70%); opacity: 0; }
      .prodw { position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; }
      .prod { height: 100%; width: auto;
        -webkit-mask-image: radial-gradient(ellipse 58% 56% at 50% 50%, #000 62%, #0000 100%);
                mask-image: radial-gradient(ellipse 58% 56% at 50% 50%, #000 62%, #0000 100%);
        filter: drop-shadow(0 0 40px #ffb20055); }
      .hl { position: absolute; left: 120px; width: 660px; bottom: 690px; text-align: center; }
      .hl-inner { display: inline-block; transform-origin: 50% 100%; }
      .hl-line { font-family: "Archivo Black", sans-serif; line-height: 1.1; color: #fff; text-transform: uppercase;
        transform: skewX(-7deg); white-space: nowrap;
        text-shadow: 0 5px 0 #000, 0 0 14px #000, 0 0 34px #000c; }
      .ico { width: 0.95em; height: 0.95em; vertical-align: -0.12em; margin-right: 0.18em; }
      .acc-r { color: #ff3b30; text-shadow: 0 5px 0 #000, 0 0 22px #ff1a0088, 0 0 34px #000c; }
      .acc-g { color: #ffc531; text-shadow: 0 5px 0 #000, 0 0 22px #ffb20088, 0 0 34px #000c; }
      .acc-gr { color: #39e27d; text-shadow: 0 5px 0 #000, 0 0 22px #19c75a88, 0 0 34px #000c; }
      .cap { position: absolute; left: 120px; width: 740px; top: 300px; text-align: center; overflow: visible; }
      .cap-inner { display: inline-block; max-width: 740px; transform-origin: 50% 50%; }
      .cw { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 62px; color: #fff; margin: 0 0.2em;
        text-shadow: 0 4px 0 #000, 0 0 12px #000, 0 0 26px #00c8ff66; }
      .chk { position: absolute; width: 130px; height: 130px; }
      .chk .ico { width: 130px; height: 130px; margin: 0; }
      .badge { position: absolute; left: 560px; top: 320px; width: 220px; height: 220px; border-radius: 50%;
        background: radial-gradient(circle, #fff27a 0%, #ffd000 60%, #ffb000 100%); box-shadow: 0 0 40px #ff9a0099; display: flex; align-items: center; justify-content: center; }
      .badge-t { font-family: "Archivo Black", sans-serif; color: #140600; text-align: center; font-size: 34px; line-height: 1; }
      .badge-t b { font-size: 64px; }
      .pline { position: absolute; left: 120px; width: 660px; text-align: center; font-family: "Archivo Black", sans-serif; font-size: 56px; color: #fff; -webkit-text-stroke: 3px #000; paint-order: stroke fill;
        text-shadow: 0 4px 0 #000, 0 0 18px #000; transform: skewX(-7deg); }
      .strike { color: #fff; position: relative; }
      .strike::after { content: ""; position: absolute; left: -4%; right: -4%; top: 52%; height: 7px; background: #ff3b30; transform: rotate(-8deg); }
      .pbig { position: absolute; left: 120px; width: 660px; text-align: center; font-family: "Archivo Black", sans-serif; font-size: 150px; line-height: 1; color: #ffc531; -webkit-text-stroke: 4px #000; paint-order: stroke fill;
        text-shadow: 0 7px 0 #000, 0 0 40px #ffb200aa; }
      .cta { position: absolute; left: 120px; width: 660px; text-align: center; }
      .cta-i { display: inline-flex; align-items: center; gap: 18px; padding: 22px 40px; border-radius: 70px; background: #ffd000; box-shadow: 0 0 40px #ffd00099, 0 6px 0 #000;
        font-family: "Archivo Black", sans-serif; font-size: 40px; color: #111; white-space: nowrap; }
      .basket { width: 62px; height: 62px; }
"""


def main():
    raw, words = load_words()
    vo_end = float(raw[-1]["end"])
    total = round(vo_end + TAIL, 2)
    starts = [0.0] + [round(float(raw[i]["start"]) - 0.12, 3) for i in SCENE_TOKEN[1:]]
    ends = starts[1:] + [total]

    COMP.mkdir(exist_ok=True)
    hosts = []
    for (sid, img, theme, icon, lines, extra), s, e in zip(SCENES, starts, ends):
        dur = round(e - s, 3)
        (COMP / f"{sid}.html").write_text(scene_file(sid, img, theme, icon, lines, extra, dur, s, words))
        hosts.append(
            f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
            f'data-start="{s:.3f}" data-duration="{dur:.3f}" data-track-index="1" data-track-kind="graphics" '
            f'data-width="{W}" data-height="{H}" style="z-index:2"></div>'
        )

    cap_stop = starts[11]  # no captions over the price card (scene 12 shows the same words)
    groups = group_words(words, cap_stop)
    (COMP / "captions.html").write_text(captions_file(groups, cap_stop))
    (V / "assets/captions-words.json").write_text(json.dumps(words, ensure_ascii=False, indent=1))

    # sound effects: (file, start, duration, volume, lane)
    sfx = [("glitch-1", 0.0, 1.0, 0.35, 4)]
    takes = ["whoosh", "whoosh-short", "glitch-2"]
    for k, s in enumerate(starts[1:], start=1):
        if k == 5:  # scene 6: riser into impact
            sfx.append(("riser", round(s - 3.472, 3), 3.75, 0.4, 5))
            sfx.append(("impact-bass-1", round(s - 0.012, 3), 2.0, 0.6, 4))
            continue
        f = takes[k % 3]
        sfx.append((f, round(s - 0.032, 3), 0.55 if f != "glitch-2" else 0.5, 0.4, 4))
    t_gear = words_time(words, "gearbox", after=starts[9])
    t_cvt = words_time(words, "CVT.", after=starts[9])
    t_69 = words_time(words, "RM69.", after=starts[11])
    t_ambil = words_time(words, "Ambil", after=starts[11])
    t_110 = words_time(words, "RM110.", after=starts[11])
    t_tekan = words_time(words, "Tekan", after=starts[11])
    for t in (starts[6] + 0.42, t_gear, t_cvt, t_69, t_ambil, t_tekan):
        sfx.append(("pop", round(t - 0.077, 3), 0.4, 0.45, 5))
    sfx.append(("impact-bass-1", round(t_110 - 0.012, 3), 2.0, 0.55, 4))
    sfx.sort(key=lambda x: x[1])
    audio = [
        f'<audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="0" data-duration="{vo_end + 0.07:.3f}" data-track-index="3" data-volume="1"></audio>'
    ]
    for i, (f, s, d, vol, lane) in enumerate(sfx):
        fade = ' data-fade-out="0.25"' if f in ("riser", "glitch-1", "impact-bass-1") else ""
        audio.append(
            f'<audio id="sfx{i}" class="clip" src="assets/audio/sfx/{f}.mp3" data-start="{max(0, s):.3f}" data-duration="{d}" '
            f'data-track-index="{lane}" data-volume="{vol}"{fade}></audio>'
        )

    index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{SHARED_CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
      <div id="bgfill"></div>
      {(chr(10) + "      ").join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{cap_stop:.3f}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:5"></div>
      {(chr(10) + "      ").join(audio)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (V / "index.html").write_text(index)
    print(f"total {total}s, scenes:", [f"{a:.2f}" for a in starts])
    print(f"{len(words)} caption words, {len(groups)} groups, {len(sfx)} sfx")


if __name__ == "__main__":
    main()
