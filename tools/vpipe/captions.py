"""Word timings -> ASS. Main line: 3-4 word karaoke chunks. Optional second line: translated subtitle sentences."""
import re


def _t(s):
    s = max(s, 0)
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def split_sentences(text, dur):
    parts = [p for p in re.split(r"(?<=[.!?…])\s+", text.strip()) if p]
    tot = sum(len(p) for p in parts) or 1
    t, out = 0.0, []
    for p in parts:
        d = dur * len(p) / tot
        out.append((p, t, t + d))
        t += d
    return out


def _bgr(h):
    h = h.lstrip("#")
    return f"{h[4:6]}{h[2:4]}{h[0:2]}".upper()


def build_ass(words, accent="#D1495B", size=(1920, 1080), sub_text=None, dur=None, ink="#1B2A41", halo="#FBF4E4", sub_color="#5C6B80"):
    """No background box: dark ink text with a thin cream halo (BorderStyle 1) so it reads on the cream scenes."""
    W, H = size
    V = H > W
    r, g, b = (int(accent.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    main_fs, sub_fs = (68, 36) if V else (60, 38)
    mv_main, mv_sub, mlr = (500, 250, 70) if V else (170, 52, 140)
    if not sub_text:
        mv_main = 420 if V else 70
    bx = _bgr(halo); fg = _bgr(ink)
    hdr = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
           "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
           f"Style: Default,DejaVu Sans,{main_fs},&H00{fg},&H00{fg},&H00{bx},&H00{bx},-1,0,0,0,100,100,0,0,1,5,1,2,{mlr},{mlr},{mv_main},1\n"
           f"Style: Sub,DejaVu Sans,{sub_fs},&H00{_bgr(sub_color)},&H00{_bgr(sub_color)},&H00{bx},&H00{bx},-1,0,0,0,100,100,0,0,1,4,0,2,{mlr},{mlr},{mv_sub},1\n\n"
           "[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    ev, i = [], 0
    starts = [w[1] for w in words]
    while i < len(words):
        chunk = words[i:i + (3 if V else 4)]
        for k, (w, _, _) in enumerate(chunk):
            if w.rstrip().endswith((".", "?", "!")) and k < len(chunk) - 1:
                chunk = chunk[:k + 1]
                break
        i += len(chunk)
        nxt = starts[i] if i < len(words) else 1e9
        for j, (w, s, e) in enumerate(chunk):
            end = chunk[j + 1][1] if j + 1 < len(chunk) else min(e + 0.15, nxt)
            txt = " ".join((f"{{\\c&H{b:02X}{g:02X}{r:02X}&}}{x}{{\\c&H{fg}&}}" if n == j else x) for n, (x, _, _) in enumerate(chunk))
            ev.append(f"Dialogue: 0,{_t(s)},{_t(end)},Default,,0,0,0,,{txt}")
    if sub_text:
        for p, s, e in split_sentences(sub_text, dur or words[-1][2]):
            ev.append(f"Dialogue: 0,{_t(s)},{_t(e)},Sub,,0,0,0,,{p}")
    return hdr + "\n".join(ev) + "\n"
