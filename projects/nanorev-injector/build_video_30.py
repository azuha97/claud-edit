#!/usr/bin/env python3
"""30-second cut of the NanoRev ad, built from the same voice-over.

Keeps four stretches of the full VO (hook + symptoms, product + proof,
repeat order + promo, bundle + CTA), joins them at pauses, speeds the
result up 8 % (pitch kept), and writes a separate HyperFrames project in
video30/. Word timings come from the full transcript, mapped onto the cut.

Run after build_video.py's inputs are in place:  python3 build_video_30.py
"""
import json
import os
import shutil
import subprocess

import build_video as bv

SRC = bv.HERE / "video"
DST = bv.HERE / "video30"
TEMPO = 1.08
# (start, end) in the full VO, cut inside detected pauses; token ranges they hold
SEGMENTS = [(0.0, 11.10, range(0, 25)), (24.25, 34.95, range(56, 81)),
            (47.05, 50.60, range(113, 122)), (52.65, 57.155, range(128, 138))]


def make_project():
    if not DST.exists():
        shutil.copytree(SRC, DST, copy_function=os.link,
                        ignore=shutil.ignore_patterns(".hyperframes", "compositions", "index.html"))
    (DST / "compositions").mkdir(exist_ok=True)
    (DST / "assets/captions-words.json").unlink(missing_ok=True)  # hard link: rewritten below, never through the link
    # audio: trim, short fades at the joins, concat, speed up
    vo = bv.HERE / "assets/vo/vo.mp3"
    parts, labels = [], []
    for k, (a, b, _) in enumerate(SEGMENTS):
        parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[s{k}]")
        labels.append(f"[s{k}]")
    graph = ";".join(parts) + f";{''.join(labels)}concat=n={len(SEGMENTS)}:v=0:a=1,atempo={TEMPO}[out]"
    out = DST / "assets/audio/vo.mp3"
    out.unlink(missing_ok=True)  # hard link to the full VO: never write through it
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vo), "-filter_complex", graph, "-map", "[out]",
                    "-c:a", "libmp3lame", "-q:a", "2", str(out)], check=True)
    # transcript: keep the tokens of each segment, move them onto the cut timeline
    full = json.loads((SRC / "assets/audio/transcript.json").read_text())
    cut, offset, display = [], 0.0, []
    for a, b, toks in SEGMENTS:
        for i in toks:
            w = dict(full[i])
            w["start"] = round((offset + w["start"] - a) / TEMPO, 3)
            w["end"] = round((offset + min(w["end"], b) - a) / TEMPO, 3)
            cut.append(w)
            display.append(FULL_DISPLAY[i])
        offset += b - a
    tr = DST / "assets/audio/transcript.json"
    tr.unlink(missing_ok=True)
    tr.write_text(json.dumps(cut, ensure_ascii=False, indent=1))
    return display


FULL_DISPLAY = list(bv.DISPLAY)
KEEP = ("s01", "s02", "s03", "s07", "s08", "s12", "s13")

if __name__ == "__main__":
    bv.DISPLAY = make_project()
    bv.V, bv.COMP = DST, DST / "compositions"
    bv.SCENES = [sc for sc in bv.SCENES if sc[0] in KEEP]
    # scene-start tokens in the cut: s01 0, s02 7, s03 16, s07 25, s08 36, s12 50, s13 59
    bv.SCENE_TOKEN = [0, 7, 16, 25, 36, 50, 59]
    bv.main()
