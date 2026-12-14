"""Word timings -> ASS karaoke-ish captions (3-5 words per chunk, active chunk highlighted by chunking)."""

def _t(s):
    h, m = int(s // 3600), int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"


def build_ass(words, offset=0.0, accent="#ffb703"):
    r, g, b = (int(accent.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
           "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n"
           "Style: Default,DejaVu Sans,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,2,120,120,70,1\n\n"
           "[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n")
    ev, i = [], 0
    starts = [w[1] for w in words]
    while i < len(words):
        chunk = words[i:i + 4]
        # break early at sentence end
        for k, (w, _, _) in enumerate(chunk):
            if w.rstrip().endswith((".", "?", "!")) and k < len(chunk) - 1:
                chunk = chunk[:k + 1]
                break
        i += len(chunk)
        nxt = starts[i] if i < len(words) else 1e9
        for j, (w, s, e) in enumerate(chunk):
            # show whole chunk from its word's start until next word's start; highlight current word
            end = chunk[j + 1][1] if j + 1 < len(chunk) else min(e + 0.15, nxt)
            txt = " ".join((f"{{\\c&H{b:02X}{g:02X}{r:02X}&}}{x}{{\\c&HFFFFFF&}}" if n == j else x) for n, (x, _, _) in enumerate(chunk))
            ev.append(f"Dialogue: 0,{_t(s + offset)},{_t(end + offset)},Default,,0,0,0,,{txt}")
    return hdr + "\n".join(ev) + "\n"
