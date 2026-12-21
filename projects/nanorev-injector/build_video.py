#!/usr/bin/env python3
"""Generate the HyperFrames composition for the NanoRev Nano Fuel Injector ad.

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
# Display text for each Whisper token, by position (138 tokens).
# "a|b" splits one token into two words; "+" merges the token into the previous word.
DISPLAY = [
    "STOP!", "Minyak", "subsidi", "pun", "tak", "cukup", "sebulan?",
    "Bukan", "harga", "minyak", "masalahnya...", "injector", "korang", "yang", "dah", "tersumbat!",
    "Pick|up", "berat,", "enjin", "bergegar", "masa", "idle,", "minyak", "cepat", "kering!",
    "Dah", "servis,", "dah", "tukar", "plug,", "tapi", "tetap", "sama?",
    "Puncanya,", "kerak", "karbon", "yang", "melekat", "dalam", "injector", "dan", "kebuk", "pembakaran.",
    "Kalau", "dibiar,", "+", "enjin", "makin", "lemah,", "sampai", "kena", "top", "overhaul.", "Ribu-ribu", "ringgit", "melayang!",
    "Sebab", "tu,", "korang", "kena", "cuba", "NanoRev", "+", "Nano", "Fuel", "Injector", "Treatment!",
    "Formulasi", "Jerman,", "tiga", "kali", "kuasa", "pembersih", "dan", "terbukti", "bersihkan", "lebih", "90%", "karbon,", "berdasarkan", "ujian!",
    "Selamat", "untuk", "enjin", "turbo", "dan", "GDI.",
    "Semburan", "injector", "kembali", "halus,", "pembakaran", "padu,", "pick|up", "ringan", "semula!",
    "Cara", "guna", "senang", "je!", "Tuang", "satu", "botol", "terus", "dalam", "tangki", "minyak!", "Tak", "perlu", "buka", "satu", "skru", "pun!",
    "Dah", "lebih", "seribu", "repeat", "order!", "Harga", "promo", "pun", "gila-gila!", "Jauh", "lebih", "murah", "dari", "top", "overhaul!",
    "Beli", "tiga,", "percuma", "satu!", "Tekan", "beg|kuning", "sekarang", "sebelum", "promo", "habis!",
]
# Whisper token index where each scene's sentence starts (scene 1..13).
SCENE_TOKEN = [0, 7, 16, 25, 33, 43, 56, 67, 81, 87, 96, 113, 128]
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

XMARK = '<svg class="ico" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#ff3b30" stroke="#000" stroke-width="3"/><path d="M21 21l22 22M43 21 21 43" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'
SHARE = '<svg class="basket" viewBox="0 0 64 64"><path d="M36 10l20 18-20 18V35C22 35 14 40 8 52c2-16 10-28 28-29Z" fill="#111"/></svg>'
PLUS = '<svg class="basket" viewBox="0 0 64 64"><circle cx="32" cy="32" r="27" fill="#111"/><path d="M32 18v28M18 32h28" stroke="#ffd000" stroke-width="7" stroke-linecap="round"/></svg>'

SHIELD = '<svg viewBox="0 0 100 120" style="width:100%;height:100%"><path d="M50 4 94 20v34c0 30-19 52-44 62C25 106 6 84 6 54V20Z" fill="#0b3a24" stroke="#39e27d" stroke-width="5"/><path d="M30 60l14 14 28-30" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'

SCENES = [
    # id, image, theme, icon, headline lines, extra kind
    ("s01", "s01.png", "neon", "", ["SUBSIDI", "[r]TAK CUKUP?![/r]"], ""),
    ("s02", "s02.png", "neon", WARN, ["INJECTOR", "[r]TERSUMBAT![/r]"], "hlfx"),
    ("s03", "s03.png", "neon", WARN, ["[r]TANDA-TANDA![/r]"], "symptoms"),
    ("s04", "s04.png", "neon", "", ["DAH SERVIS,", "[r]TETAP SAMA?[/r]"], ""),
    ("s05", "s05.png", "neon", "", ["KERAK", "[r]KARBON![/r]"], "hlfx"),
    ("s06", "s06.png", "neon", "", ["TOP OVERHAUL =", "[r]RIBU-RIBU[/r]", "[r]RINGGIT![/r]"], "hlfx"),
    ("s07", "s07.png", "green", "", ["[gr]NANOREV[/gr]", "FUEL INJECTOR"], "reveal"),
    ("s08", "s07.png", "green", "", [], "proofs"),
    ("s09", "s07.png", "green", "", ["SELAMAT UNTUK", "[gr]TURBO & GDI[/gr]"], "shield"),
    ("s10", "s10.png", "green", "", ["PICK UP", "[gr]RINGAN SEMULA![/gr]"], ""),
    ("s11", "s11.png", "green", DROP, ["TUANG [gr]1 BOTOL[/gr]", "KE TANGKI"], ""),
    ("s12", "s07.png", "green", "", [], "price"),
    ("s13", "s07.png", "green", "", [], "bundle"),
]
BG_DIM = {"s08", "s09", "s12", "s13"}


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



# ---------------------------------------------------------------- Google Flow (Veo) clips
# per-scene MP4s cut from the Flow downloads (1080x1920, 30fps, no audio); length in seconds
import subprocess
# Google Flow clips replace the still of a scene as soon as video/assets/clips/<sid>.mp4 exists.
CLIPS = {
    p.stem: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
    for p in sorted((V / "assets/clips").glob("s*.mp4"))
}
CLIP_STYLE = {}
SHAKE_ON = {"s01": ["STOP!"], "s02": ["tersumbat!"], "s03": ["bergegar"], "s06": ["melayang!"]}


def clip_block(sid, slot):
    d = min(slot, CLIPS[sid] - 0.02)
    return (
        f'<div id="{sid}-bgw" class="bgw"><video id="{sid}-vid" class="clip bg" src="assets/clips/{sid}.mp4" '
        f'data-start="0" data-duration="{d:.3f}" muted playsinline{CLIP_STYLE.get(sid, "")}></video></div>'
        f'<div class="shade-top"></div><div class="shade-bot"></div>'
    )


# ---------------------------------------------------------------- FX scenes (layered 2.5D)
FX_SCENES = {"fx4", "fx5"}
DISSOLVE_IN = set()  # scenes that dissolve in over the previous one
DISSOLVE = 0.4


def chars_markup(line):
    """Wrap every visible character in <span class="ch">, keeping accent spans."""
    out, i = [], 0
    while i < len(line):
        if line[i] == "[":
            j = line.index("]", i)
            tag = line[i + 1:j]
            if tag.startswith("/"):
                out.append("</span>")
            else:
                out.append(f'<span class="{ {"r": "acc-r", "g": "acc-g", "gr": "acc-gr"}[tag] }">')
            i = j + 1
            continue
        c = line[i]
        out.append(" " if c == " " else f'<span class="ch">{c}</span>')
        i += 1
    return "".join(out)


def headline_fx_html(sid, icon, lines, dur):
    longest = max(plain_len(l) + (2 if (icon and i == 0) else 0) for i, l in enumerate(lines))
    size = min(84, int(650 / (longest * 0.76)))
    main = "".join(f'<div class="hl-line">{icon if (icon and i == 0) else ""}{chars_markup(l)}</div>' for i, l in enumerate(lines))
    echo = "".join(f'<div class="hl-line">{markup(l)}</div>' for l in lines)
    return (
        f'<div id="{sid}-hl" class="hl clip" data-start="0.2" data-duration="{dur - 0.2:.3f}" data-track-index="1">'
        f'<div class="hl-stack" data-layout-allow-overflow data-layout-allow-overlap style="font-size:{size}px">'
        f'<div id="{sid}-hler" class="hl-echo echo-r" data-layout-ignore>{echo}</div>'
        f'<div id="{sid}-hlec" class="hl-echo echo-c" data-layout-ignore>{echo}</div>'
        f'<div id="{sid}-hli" class="hl-inner" data-layout-allow-overflow>{main}</div></div></div>'
    )


def headline_fx_js(sid, lines, dur):
    n = sum(plain_len(l) for l in lines)
    st = 0.022
    t_echo = 0.2 + n * st * 0.6
    mid = round(dur * 0.58, 3)
    js = [
        f'tl.fromTo("#{sid}-hli .ch", {{opacity: 0, y: 16, filter: "blur(9px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.16, stagger: {st}, ease: "power2.out"}}, 0.2);',
    ]
    for eid, sgn in (("hler", -1), ("hlec", 1)):
        js.append(f'tl.set("#{sid}-{eid}", {{opacity: 0, x: 0}}, 0);')
        for t0 in (t_echo, mid):
            js.append(
                f'tl.to("#{sid}-{eid}", {{keyframes: [{{opacity: 0.85, x: {9 * sgn}, duration: 0.05}}, {{opacity: 0.35, x: {-5 * sgn}, duration: 0.05}}, {{opacity: 0.7, x: {6 * sgn}, duration: 0.05}}, {{opacity: 0, x: 0, duration: 0.1}}]}}, {t0:.3f});'
            )
    js.append(f'tl.fromTo("#{sid}-hli", {{x: 0}}, {{keyframes: [{{x: -8, duration: 0.03}}, {{x: 7, duration: 0.03}}, {{x: 0, duration: 0.03}}]}}, {mid:.3f});')
    js.append(f'tl.to("#{sid}-hli", {{opacity: 0, x: 14, filter: "blur(6px)", duration: 0.15, ease: "power2.in"}}, {dur - 0.18:.3f});')
    return js


def layer_block(sid, img):
    cut = img.replace(".png", "-cut.png")
    plate = img.replace(".png", "-plate.jpg")
    m = f"-webkit-mask-image:url(assets/img/{cut});mask-image:url(assets/img/{cut});"
    return (
        f'<div id="{sid}-plw" class="bgw"><img id="{sid}-plate" class="bg" src="assets/img/{plate}" alt="" /></div>'
        f'<div id="{sid}-fgw" class="bgw">'
        f'<img id="{sid}-fg" class="bg" src="assets/img/{cut}" alt="" />'
        f'<div id="{sid}-glow" class="fx-mask fx-glow" style="{m}"></div>'
        f'<div id="{sid}-sweep" class="fx-mask fx-sweep" style="{m}"></div>'
        f'</div>'
        f'<div class="shade-top"></div><div class="shade-bot"></div>'
    )


def shake_js(sid, t, amp=16):
    return (f'tl.to("#{sid}-shk", {{keyframes: [{{x: {-amp}, y: 6, duration: 0.04}}, {{x: {amp - 2}, y: -8, duration: 0.04}}, '
            f'{{x: -10, y: 4, duration: 0.04}}, {{x: 6, y: -2, duration: 0.04}}, {{x: 0, y: 0, duration: 0.05}}]}}, {t:.3f});')


def fx_scene(sid, img, extra, dur, abs_start, words):
    parts, js = [layer_block(sid, img)], []
    rnd = random.Random(sid)
    T = lambda txt: words_time(words, txt, after=abs_start) - abs_start
    # depth: blurred plate drifts one way, sharp subject the other
    js.append(f'tl.fromTo("#{sid}-plw", {{scale: 1.34, x: 0, y: -90}}, {{scale: 1.42, x: 30, y: -100, duration: {dur:.3f}, ease: "none"}}, 0);')
    x0 = -34 if extra == "fx5" else 0
    js.append(f'tl.fromTo("#{sid}-fgw", {{scale: 1.28, x: {x0}, y: -90, rotation: 0}}, {{scale: 1.16, duration: 0.45, ease: "power3.out"}}, 0);')
    if extra == "fx4":
        js.append(f'tl.to("#{sid}-fgw", {{scale: 1.30, x: -22, y: -115, rotation: 2.4, duration: {dur - 0.45:.3f}, ease: "none"}}, 0.45);')
    else:
        js.append(f'tl.to("#{sid}-fgw", {{x: 34, duration: {dur:.3f}, ease: "none"}}, 0);')
        js.append(f'tl.to("#{sid}-fgw", {{scale: 1.24, y: -110, duration: {dur - 0.45:.3f}, ease: "none"}}, 0.45);')
    # heat glow pulsing on the subject only (masked by the cut-out)
    js.append(f'tl.fromTo("#{sid}-glow", {{opacity: 0.1}}, {{opacity: 0.6, duration: 0.42, ease: "sine.inOut", yoyo: true, repeat: {int(dur / 0.42) - 1}}}, 0);')
    # light sweep across the subject, twice
    js.append(f'tl.set("#{sid}-sweep", {{backgroundPosition: "130% 0"}}, 0);')
    for t0 in (0.35, dur * 0.55):
        js.append(f'tl.set("#{sid}-sweep", {{backgroundPosition: "130% 0"}}, {t0:.3f});')
        js.append(f'tl.to("#{sid}-sweep", {{backgroundPosition: "-30% 0", duration: 0.9, ease: "power2.inOut"}}, {t0:.3f});')

    if extra == "fx4":  # embers rising from the cracks
        for k in range(34):
            x, y = rnd.uniform(70, 620), rnd.uniform(560, 1320)
            t0 = rnd.uniform(0, dur - 1.0)
            life = rnd.uniform(1.0, 2.0)
            dx, dy = rnd.uniform(-90, 90), -rnd.uniform(180, 480)
            sz, op = rnd.uniform(4, 10), rnd.uniform(0.6, 1)
            parts.append(f'<div id="{sid}-em{k}" class="ember" style="left:{x:.0f}px;top:{y:.0f}px;width:{sz:.1f}px;height:{sz:.1f}px"></div>')
            js.append(f'tl.fromTo("#{sid}-em{k}", {{x: 0, y: 0, scale: 1}}, {{x: {dx:.0f}, y: {dy:.0f}, scale: 0.35, duration: {life:.2f}, ease: "power1.out"}}, {t0:.2f});')
            js.append(f'tl.fromTo("#{sid}-em{k}", {{opacity: 0}}, {{keyframes: [{{opacity: {op:.2f}, duration: {life * .2:.2f}}}, {{opacity: {op * .8:.2f}, duration: {life * .5:.2f}}}, {{opacity: 0, duration: {life * .3:.2f}}}]}}, {t0:.2f});')
        for t in (T("keras"), T("mengecut.")):
            js.append(shake_js(sid, t))

    if extra == "fx5":  # sparks from the clutch, oil leaking and splashing
        tb, tm = T("bocor,"), T("mencengkam")
        ex, ey = 340, 900     # spark emitter (scene px)
        lx, ly = 300, 1110    # leak point (scene px)
        k = 0
        for tb0 in (0.25, tb, tb + 0.5, tm, tm + 0.6):
            for _ in range(16):
                ang = rnd.uniform(-175, 15)
                import math
                dist = rnd.uniform(140, 420)
                dx, dy = math.cos(math.radians(ang)) * dist, math.sin(math.radians(ang)) * dist
                life = rnd.uniform(0.35, 0.7)
                t0 = tb0 + rnd.uniform(0, 0.12)
                parts.append(f'<div class="skw" style="left:{ex}px;top:{ey}px;transform:rotate({ang:.0f}deg)"><div id="{sid}-sk{k}" class="sparkline"></div></div>')
                js.append(f'tl.fromTo("#{sid}-sk{k}", {{x: 0, opacity: 1}}, {{x: {dist:.0f}, opacity: 0, duration: {life:.2f}, ease: "power2.out"}}, {t0:.2f});')
                k += 1
        # slow drips
        for d in range(7):
            t0 = 0.3 + d * (dur - 1.2) / 7 + rnd.uniform(0, 0.2)
            sz = rnd.uniform(12, 20)
            fall = rnd.uniform(260, 420)
            parts.append(f'<div id="{sid}-dr{d}" class="oil" style="left:{lx + rnd.uniform(-30, 30):.0f}px;top:{ly}px;width:{sz:.0f}px;height:{sz * 1.25:.0f}px"></div>')
            js.append(f'tl.fromTo("#{sid}-dr{d}", {{y: 0, scaleY: 0.6, opacity: 0}}, {{y: {fall:.0f}, scaleY: 1.4, opacity: 1, duration: 0.8, ease: "power2.in"}}, {t0:.2f});')
            js.append(f'tl.to("#{sid}-dr{d}", {{opacity: 0, duration: 0.12}}, {t0 + 0.8:.2f});')
        # splash on "bocor"
        for q in range(22):
            ang = rnd.uniform(-160, -20)
            import math
            sp = rnd.uniform(120, 360)
            dx = math.cos(math.radians(ang)) * sp
            up = abs(math.sin(math.radians(ang))) * rnd.uniform(80, 220)
            fall = rnd.uniform(220, 520)
            d1, d2 = round(rnd.uniform(0.18, 0.3), 2), round(rnd.uniform(0.45, 0.7), 2)
            sz = rnd.uniform(9, 22)
            t0 = round(tb + rnd.uniform(0, 0.08), 2)
            parts.append(f'<div id="{sid}-os{q}" class="oil" style="left:{lx}px;top:{ly - 20}px;width:{sz:.0f}px;height:{sz:.0f}px;opacity:0"></div>')
            js.append(f'tl.fromTo("#{sid}-os{q}", {{x: 0}}, {{x: {dx:.0f}, duration: {d1 + d2:.2f}, ease: "none"}}, {t0:.2f});')
            js.append(f'tl.fromTo("#{sid}-os{q}", {{y: 0, opacity: 1}}, {{y: {-up:.0f}, opacity: 1, duration: {d1:.2f}, ease: "power1.out"}}, {t0:.2f});')
            js.append(f'tl.to("#{sid}-os{q}", {{y: {fall:.0f}, duration: {d2:.2f}, ease: "power2.in"}}, {t0 + d1:.2f});')
            js.append(f'tl.to("#{sid}-os{q}", {{opacity: 0, duration: 0.15}}, {t0 + d1 + d2 - 0.15:.2f});')
        for t in (tb, tm):
            js.append(shake_js(sid, t, 18))
    return parts, js


def scene_file(sid, img, theme, icon, lines, extra, dur, abs_start, words, slot=None):
    parts, js = [], []
    push = extra == "push"
    if sid in CLIPS:
        parts.append(clip_block(sid, slot or dur))
        js.append(f'tl.fromTo("#{sid}-bgw", {{scale: 1.12}}, {{scale: 1.02, duration: 0.45, ease: "power3.out"}}, 0);')
        js.append(f'tl.to("#{sid}-bgw", {{scale: 1.08, duration: {dur - 0.45:.3f}, ease: "none"}}, 0.45);')
    elif extra in FX_SCENES:
        p2, j2 = fx_scene(sid, img, extra, dur, abs_start, words)
        parts += p2
        js += j2
    elif img:
        h, (s0, s1) = bg_block(sid, img, push)
        if sid in BG_DIM:
            h = h.replace('<img ', '<img style="filter: brightness(0.35) saturate(1.2)" ')
        parts.append(h)
        js.append(f'tl.fromTo("#{sid}-bgw", {{scale: {s0 + 0.12}, y: -90}}, {{scale: {s0}, y: -90, duration: 0.45, ease: "power3.out"}}, 0);')
        js.append(f'tl.to("#{sid}-bgw", {{scale: {s1}, y: -110, duration: {dur - 0.45:.3f}, ease: "none"}}, 0.45);')
    for w in SHAKE_ON.get(sid, []):
        js.append(shake_js(sid, max(0.05, words_time(words, w, after=abs_start - 0.3) - abs_start), 18))
    if extra.startswith("shake:"):
        for t in extra.split(":")[1].split(","):
            js.append(
                f'tl.to("#{sid}-shk", {{keyframes: [{{x: -16, y: 6, duration: 0.04}}, {{x: 14, y: -8, duration: 0.04}}, {{x: -10, y: 4, duration: 0.04}}, {{x: 6, y: -2, duration: 0.04}}, {{x: 0, y: 0, duration: 0.05}}]}}, {float(t):.2f});'
            )
    theme_glow = {"neon": "rgba(160,60,255,.55)", "blue": "rgba(40,140,255,.45)", "gold": "rgba(255,190,40,.55)", "green": "rgba(40,230,130,.55)"}[theme]

    T = lambda txt: words_time(words, txt, after=abs_start) - abs_start

    def T2(txt, alt):
        try:
            return T(txt)
        except KeyError:
            return alt

    def pop_in(el, t, d=0.28, ease="back.out(2)", frm="opacity: 0, y: 30, scale: 0.8", to="opacity: 1, y: 0, scale: 1"):
        js.append(f'tl.fromTo("#{el}", {{{frm}}}, {{{to}, duration: {d}, ease: "{ease}"}}, {max(0.05, t):.3f});')

    def bottle(el, top, height, left=120, width=660):
        parts.append(f'<div class="prodw" style="top:{top}px;height:{height}px;left:{left}px;width:{width}px"><img id="{el}" class="prod" src="assets/img/produk-botol.png" alt="" /></div>')

    if extra == "symptoms":
        for k, (txt, w) in enumerate((("PICK UP BERAT", "Pick"), ("ENJIN BERGEGAR", "bergegar"), ("MINYAK CEPAT KERING", "masa"))):
            parts.append(f'<div id="{sid}-li{k}" class="li" style="top:{600 + k * 104}px">{XMARK}<span>{txt}</span></div>')
            pop_in(f"{sid}-li{k}", T(w) - 0.05, 0.25, "power3.out", "opacity: 0, x: -80", "opacity: 1, x: 0")

    if extra in ("reveal", "proofs", "shield", "price", "bundle"):
        sp, spj = sparks_html(sid, 26, int(sid[1:]))
        parts.append(sp)
        for sel, rise, op in spj:
            js.append(f'tl.fromTo("{sel}", {{y: 0, opacity: 0}}, {{y: -{rise:.0f}, opacity: {op:.2f}, duration: {dur:.3f}, ease: "none"}}, 0);')

    if extra == "reveal":
        bottle(f"{sid}-prod", 490, 560)
        parts.append(f'<div id="{sid}-flare" class="flare"></div>')
        js.append(f'tl.fromTo("#{sid}-prod", {{scale: 0.5, opacity: 0, filter: "brightness(2.4)"}}, {{scale: 1, opacity: 1, filter: "brightness(1)", duration: 0.5, ease: "back.out(1.6)"}}, {T("NanoRev") - 0.15:.3f});')
        js.append(f'tl.to("#{sid}-prod", {{scale: 1.06, duration: {dur - T("NanoRev") - 0.4:.3f}, ease: "none"}}, {T("NanoRev") + 0.35:.3f});')
        js.append(f'tl.fromTo("#{sid}-flare", {{opacity: 0.95, scale: 0.4}}, {{opacity: 0, scale: 2.4, duration: 0.6, ease: "power2.out"}}, {T("NanoRev") - 0.15:.3f});')

    if extra == "proofs":
        bottle(f"{sid}-prod", 430, 480)
        pop_in(f"{sid}-prod", 0.02, 0.4, "back.out(1.6)", "opacity: 0, scale: 0.7", "opacity: 1, scale: 1")
        items = (("FORMULASI JERMAN", "Jerman,"), ("3X KUASA PEMBERSIH", "kali"), ("BERSIH &gt;90% KARBON*", "90%"))
        for k, (txt, w) in enumerate(items):
            parts.append(f'<div id="{sid}-li{k}" class="li li-g" style="top:{930 + k * 96}px">{CHECK}<span>{txt}</span></div>')
            pop_in(f"{sid}-li{k}", T(w) - 0.1, 0.25, "power3.out", "opacity: 0, x: -80", "opacity: 1, x: 0")
        parts.append(f'<div id="{sid}-fn" class="fnote" style="top:1212px">*BERDASARKAN UJIAN</div>')
        pop_in(f"{sid}-fn", T("ujian!") - 0.3, 0.3, "power1.out", "opacity: 0", "opacity: 1")

    if extra == "shield":
        parts.append(f'<div id="{sid}-sh" class="shield" style="left:330px;top:470px;width:420px;height:504px">{SHIELD}</div>')
        pop_in(f"{sid}-sh", 0.05, 0.35, "back.out(2)", "opacity: 0, scale: 0.4", "opacity: 1, scale: 1")

    if extra == "price":
        bottle(f"{sid}-prod", 330, 420)
        pop_in(f"{sid}-prod", 0.02, 0.45, "back.out(1.6)", "opacity: 0, scale: 0.6", "opacity: 1, scale: 1")
        parts.append(f'<div id="{sid}-badge" class="badge"><div class="badge-t">DISKAUN<br/><b>-69%</b></div></div>')
        parts.append(f'<div class="pillw" style="top:780px"><div id="{sid}-rep" class="pill">🔥 1K+ REPEAT ORDER</div></div>'.replace("🔥 ", ""))
        parts.append(f'<div id="{sid}-p2" class="pline" style="top:870px">HARGA ASAL <span class="strike">RM40</span></div>')
        parts.append(f'<div id="{sid}-p3" class="pbig" style="top:945px;font-size:116px">RM12.26</div>')
        parts.append(f'<div class="pillw" style="top:1110px"><div id="{sid}-fs" class="pill pill-g">FREE SHIPPING</div></div>')
        pop_in(f"{sid}-rep", T("seribu") - 0.1)
        pop_in(f"{sid}-p2", T("Harga") - 0.05, 0.25, "power3.out", "opacity: 0, x: -60", "opacity: 1, x: 0")
        pop_in(f"{sid}-badge", T("promo") - 0.05, 0.35, "back.out(2.2)", "scale: 0, rotation: -40, opacity: 0", "scale: 1, rotation: -12, opacity: 1")
        pop_in(f"{sid}-p3", T("gila-gila!") - 0.1, 0.3, "power4.out", "opacity: 0, scale: 2.2", "opacity: 1, scale: 1")
        js.append(shake_js(sid, T("gila-gila!") + 0.18, 12))
        pop_in(f"{sid}-fs", T2("murah", T("promo") + 0.35) - 0.1)

    if extra == "bundle":
        for k, (left, top, h) in enumerate(((150, 380, 440), (290, 360, 460), (430, 380, 440))):
            parts.append(f'<div class="prodw" style="top:{top}px;height:{h}px;left:{left}px;width:220px"><img id="{sid}-b{k}" class="prod" src="assets/img/produk-botol.png" alt="" /></div>')
            pop_in(f"{sid}-b{k}", 0.05 + k * 0.1, 0.35, "back.out(1.8)", "opacity: 0, y: 80", "opacity: 1, y: 0")
        parts.append(f'<div id="{sid}-fw" class="freew" style="left:600px;top:520px;width:150px;height:300px"><img class="prod" src="assets/img/produk-botol.png" alt="" /><div class="free-tag">FREE</div></div>')
        pop_in(f"{sid}-fw", T("percuma") - 0.1, 0.35, "back.out(2.5)", "opacity: 0, scale: 0, rotation: 20", "opacity: 1, scale: 1, rotation: 0")
        parts.append(f'<div id="{sid}-l1" class="pline" style="top:860px;font-size:58px;white-space:nowrap">BELI 3 <span class="acc-gr">PERCUMA 1</span></div>')
        parts.append(f'<div id="{sid}-l2" class="pline" style="top:950px;font-size:42px;white-space:nowrap">BELI 6 <span class="acc-gr">PERCUMA 2</span></div>')
        parts.append(f'<div class="cta" style="top:1080px"><div id="{sid}-ctai" class="cta-i">{BASKET}<span>TEKAN BEG KUNING</span></div></div>')
        pop_in(f"{sid}-l1", T("Beli") - 0.05, 0.3, "power4.out", "opacity: 0, scale: 1.8", "opacity: 1, scale: 1")
        pop_in(f"{sid}-l2", T("satu!") - 0.05, 0.25, "power3.out", "opacity: 0, x: 60", "opacity: 1, x: 0")
        pop_in(f"{sid}-ctai", T("Tekan") - 0.05, 0.3, "back.out(2)", "opacity: 0, y: 40, scale: 0.8", "opacity: 1, y: 0, scale: 1")
        js.append(f'tl.to("#{sid}-ctai", {{scale: 1.07, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 5}}, {T("Tekan") + 0.35:.3f});')

    if (extra in FX_SCENES or extra == "hlfx") and lines:
        hl = headline_fx_html(sid, icon, lines, dur)
        js += headline_fx_js(sid, lines, dur)
    else:
        hl = headline_html(sid, icon, lines, dur)
        if lines:
            js.append(headline_js(sid, dur))
    if sid in DISSOLVE_IN:
        js.append(f'tl.fromTo("#{sid}-shk", {{opacity: 0, scale: 1.06, filter: "blur(8px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: {DISSOLVE}, ease: "power1.out"}}, 0);')
    else:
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
            f'<div id="cap-g{gi}e" class="cap-ghost" data-layout-ignore>{" ".join(w["text"].upper() for w in g)}</div>'
            f'<div id="cap-g{gi}i" class="cap-inner">{spans}</div></div>'
        )
        js.append(f'tl.fromTo("#cap-g{gi}e", {{opacity: 0.6, y: 0, filter: "blur(0px)"}}, {{opacity: 0, y: 36, filter: "blur(7px)", duration: {min(0.42, end - start - 0.03):.3f}, ease: "power2.out"}}, {start:.3f});')
        js.append(f'tl.fromTo("#cap-g{gi}i", {{opacity: 0, scale: 0.82}}, {{opacity: 1, scale: 1, duration: 0.1, ease: "power2.out"}}, {start:.3f});')
        for w in g:
            js.append(f'tl.fromTo("#cap-{w["id"]}", {{color: "#ffffff", scale: 1}}, {{color: "#ffd23f", scale: 1.06, duration: 0.06}}, {w["start"]:.3f});')
            r = min(end - 0.09, max(w["start"] + 0.07, min(max(w["end"], w["start"] + 0.12), end - 0.1)))
            if r >= w["start"] + 0.07:  # too short to reset: the group fades out with the word lit
                js.append(f'tl.to("#cap-{w["id"]}", {{color: "#ffffff", scale: 1, duration: 0.08}}, {r:.3f});')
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
      .spark { position: absolute; border-radius: 50%; background: #9dffc8; box-shadow: 0 0 10px 3px #20e07a88; }
      .flare { position: absolute; left: 240px; top: 450px; width: 600px; height: 600px; border-radius: 50%; background: radial-gradient(circle, #fff 0%, #ffd56acc 25%, #0000 70%); opacity: 0; }
      .prodw { position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; }
      .prod { height: 100%; width: auto; filter: drop-shadow(0 0 40px #20e07a66) drop-shadow(0 20px 30px #000c); }
      .hl { position: absolute; left: 120px; width: 660px; bottom: 690px; text-align: center; }
      .hl-inner { display: inline-block; transform-origin: 50% 100%; }
      .hl-line { font-family: "Archivo Black", sans-serif; line-height: 1.1; color: #fff; text-transform: uppercase;
        transform: skewX(-7deg); white-space: nowrap;
        text-shadow: 0 5px 0 #000, 0 0 14px #000, 0 0 34px #000c; }
      .ico { width: 0.95em; height: 0.95em; vertical-align: -0.12em; margin-right: 0.18em; }
      .acc-r { color: #ff5a4f; text-shadow: 0 5px 0 #000, 0 0 22px #ff1a0088, 0 0 34px #000c; }
      .acc-g { color: #ffc531; text-shadow: 0 5px 0 #000, 0 0 22px #ffb20088, 0 0 34px #000c; }
      .acc-gr { color: #39e27d; text-shadow: 0 5px 0 #000, 0 0 22px #19c75a88, 0 0 34px #000c; }
      .cap { position: absolute; left: 120px; width: 740px; top: 300px; text-align: center; overflow: visible; }
      .cap-inner { display: inline-block; max-width: 740px; transform-origin: 50% 50%; }
      .cw { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 62px; color: #fff; margin: 0 0.2em;
        text-shadow: 0 4px 0 #000, 0 0 12px #000, 0 0 26px #00c8ff66; }
      .cap-ghost { position: absolute; left: 0; right: 0; top: 0; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 62px; color: #8fe3ff; word-spacing: 0.25em; }
      .hl-stack { position: relative; display: inline-block; }
      .hl-echo { position: absolute; inset: 0; opacity: 0; mix-blend-mode: screen; }
      .hl-echo .hl-line, .hl-echo span { text-shadow: none; }
      .echo-r .hl-line, .echo-r span { color: #ff2a3a; }
      .echo-c .hl-line, .echo-c span { color: #20e8ff; }
      .ch { display: inline-block; }
      .fx-mask { position: absolute; inset: 0; -webkit-mask-size: cover; mask-size: cover; -webkit-mask-position: center; mask-position: center; pointer-events: none; }
      .fx-glow { background: radial-gradient(ellipse 45% 35% at 32% 47%, #ff6a00ee 0%, #ff3c0088 40%, #0000 75%); mix-blend-mode: screen; opacity: 0; }
      .fx-sweep { background: linear-gradient(100deg, #0000 42%, #ffffffaa 50%, #0000 58%); background-size: 300% 100%; background-position: 130% 0; mix-blend-mode: screen; }
      .ember { position: absolute; border-radius: 50%; background: radial-gradient(circle, #fff6c4 0%, #ffb02e 45%, #ff5a00 100%); box-shadow: 0 0 12px 4px #ff6a0099; opacity: 0; }
      .skw { position: absolute; width: 0; height: 0; transform-origin: 0 0; }
      .sparkline { position: absolute; left: 0; top: -2px; width: 26px; height: 3px; border-radius: 2px; background: linear-gradient(90deg, #fff, #ffd060 40%, #ff6a0000); box-shadow: 0 0 8px #ffb000; opacity: 0; }
      .oil { position: absolute; border-radius: 50% 50% 50% 50% / 60% 60% 42% 42%; background: radial-gradient(circle at 35% 30%, #fff4c0 0%, #ffb21a 22%, #c96a00 65%, #5a2a00 100%); box-shadow: 0 0 10px #ff9a0066; opacity: 0; }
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
      .tag { position: absolute; padding: 12px 22px; border-radius: 12px; font-family: "Archivo Black", sans-serif; font-size: 34px; color: #000; white-space: nowrap; box-shadow: 0 5px 0 #000; }
      .tag-b { background: #3fc8ff; box-shadow: 0 5px 0 #000, 0 0 26px #3fc8ff99; }
      .tag-g { background: #ffc531; box-shadow: 0 5px 0 #000, 0 0 26px #ffb20099; }
      .li { position: absolute; left: 120px; width: 660px; display: flex; align-items: center; gap: 18px; padding: 14px 22px; border-radius: 18px;
        background: #000b; border: 3px solid #ffffff33; font-family: "Archivo Black", sans-serif; font-size: 38px; color: #fff; white-space: nowrap; }
      .li .ico { width: 54px; height: 54px; margin: 0; flex: none; }
      .half { position: absolute; left: 0; width: 1080px; height: 960px; overflow: hidden; }
      .halfv { position: absolute; left: 0; top: 0; width: 1080px; height: 960px; object-fit: cover; }
      .divider { position: absolute; left: 0; top: 954px; width: 1080px; height: 12px; background: #ffd000; box-shadow: 0 0 30px #ffd000; }
      .slbl { position: absolute; left: 120px; width: 660px; text-align: center; font-family: "Archivo Black", sans-serif; color: #fff; text-shadow: 0 5px 0 #000, 0 0 18px #000, 0 0 30px #000; }
      .slbl-1 { font-size: 44px; transform: skewX(-7deg); }
      .slbl-2 { font-size: 92px; line-height: 1.05; transform: skewX(-7deg); }
      .slbl .ico { width: 0.8em; height: 0.8em; }
      .tipline { position: absolute; left: 120px; width: 660px; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 40px; color: #ffd000; text-shadow: 0 4px 0 #000, 0 0 16px #000; }
      .li-g { border-color: #39e27d66; }
      .fnote { position: absolute; left: 120px; width: 660px; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 28px; color: #cfe; text-shadow: 0 2px 6px #000; }
      .shield { position: absolute; filter: drop-shadow(0 0 40px #39e27d99); }
      .pillw { position: absolute; left: 120px; width: 660px; text-align: center; }
      .pill { display: inline-block; padding: 12px 30px; border-radius: 50px; background: #ff3b30; color: #fff; font-family: "Archivo Black", sans-serif; font-size: 36px; white-space: nowrap; box-shadow: 0 5px 0 #000, 0 0 24px #ff3b3088; }
      .pill-g { background: #39e27d; color: #04140a; box-shadow: 0 5px 0 #000, 0 0 24px #39e27d88; }
      .freew { position: absolute; display: flex; justify-content: center; }
      .free-tag { position: absolute; right: -20px; top: -10px; padding: 6px 14px; background: #ff3b30; color: #fff; font-family: "Archivo Black", sans-serif; font-size: 30px; transform: rotate(12deg); box-shadow: 0 4px 0 #000; }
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
    for n, ((sid, img, theme, icon, lines, extra), s, e) in enumerate(zip(SCENES, starts, ends)):
        dur = round(e - s, 3)
        nxt_sid = SCENES[n + 1][0] if n + 1 < len(SCENES) else None
        host_dur = dur + (DISSOLVE if nxt_sid in DISSOLVE_IN else 0)
        (COMP / f"{sid}.html").write_text(scene_file(sid, img, theme, icon, lines, extra, dur, s, words, host_dur))
        hosts.append(
            f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
            f'data-start="{s:.3f}" data-duration="{host_dur:.3f}" data-track-index="{1 + n % 2 if nxt_sid in DISSOLVE_IN or sid in DISSOLVE_IN else 1}" data-track-kind="graphics" '
            f'data-width="{W}" data-height="{H}" style="z-index:{2 + n}"></div>'
        )

    cap_stop = starts[[sc[0] for sc in SCENES].index("s12")]  # price and bundle cards carry their own text
    groups = group_words(words, cap_stop)
    (COMP / "captions.html").write_text(captions_file(groups, cap_stop))
    (V / "assets/captions-words.json").write_text(json.dumps(words, ensure_ascii=False, indent=1))

    # sound effects: (file, start, duration, volume, lane)
    sfx = [("glitch-1", 0.0, 1.0, 0.35, 4)]
    takes = ["whoosh", "whoosh-short", "glitch-2"]
    for k, s in enumerate(starts[1:], start=1):
        f = takes[k % 3]
        sfx.append((f, round(s - 0.032, 3), 0.55 if f != "glitch-2" else 0.5, 0.4, 4))
    SC = {sc[0]: st for sc, st in zip(SCENES, starts)}

    def W_(txt, sid, off=0.0):
        try:
            return words_time(words, txt, after=SC[sid]) + off
        except KeyError:
            return None

    sfx.append(("riser", round(SC["s07"] + 0.5 - 3.472, 3), 3.75, 0.4, 5))
    pops = [W_("Pick", "s03"), W_("bergegar", "s03"), W_("masa", "s03"),
            W_("Jerman,", "s08", -0.1), W_("kali", "s08", -0.1), W_("90%", "s08", -0.1), SC.get("s09", -1) + 0.05 if "s09" in SC else None,
            W_("seribu", "s12", -0.1), W_("promo", "s12"), W_("murah", "s12", -0.1),
            W_("percuma", "s13", -0.1), W_("Tekan", "s13")]
    for t in pops:
        if t is not None:
            sfx.append(("pop", round(t - 0.077, 3), 0.4, 0.45, 6))
    for k, t in enumerate((W_("STOP!", "s01", -0.1), W_("NanoRev", "s07", -0.15), W_("gila-gila!", "s12", 0.1), W_("Beli", "s13"))):
        if t is not None:
            sfx.append(("impact-bass-1", round(max(0, t - 0.012), 3), 2.0, 0.5, 7 + k % 2))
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
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{cap_stop:.3f}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:50"></div>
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
