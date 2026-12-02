#!/usr/bin/env python3
"""Read givemotion audio analysis and align explainer camera moves to detected beats."""
from __future__ import annotations
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
html=ROOT/"explainer.html"
analysis=ROOT/"assets/music-analysis.txt"
meta_path=ROOT/"assets/music-meta.json"
meta=json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
raw=analysis.read_text(encoding="utf-8",errors="replace") if analysis.exists() else ""
def number(pattern,default):
    m=re.search(pattern,raw,re.I|re.M)
    return float(m.group(1)) if m else float(default)
bpm=number(r"(?:tempo|bpm)\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)",meta.get("bpm",120))
bpm=max(50,min(200,bpm))
first_beat=re.search(r"first beat at\s+(-?[0-9]+(?:\.[0-9]+)?)s",raw,re.I)
explicit_beat_offset=re.search(r"^beat offset\s*[:=]\s*(-?[0-9]+(?:\.[0-9]+)?)",raw,re.I|re.M)
beat_offset=float(first_beat.group(1)) if first_beat else (float(explicit_beat_offset.group(1)) if explicit_beat_offset else float(meta.get("beat_offset",0)))
first_downbeat=re.search(r"downbeats:\s*(-?[0-9]+(?:\.[0-9]+)?)",raw,re.I)
explicit_bar_offset=re.search(r"^bar offset\s*[:=]\s*(-?[0-9]+(?:\.[0-9]+)?)",raw,re.I|re.M)
bar_offset=float(first_downbeat.group(1)) if first_downbeat else (float(explicit_bar_offset.group(1)) if explicit_bar_offset else float(meta.get("bar_offset",0)))
# Target arrival moments in seconds. Convert each to the nearest detected beat.
targets=[2.5,8.0,14.0,20.0]
beat_indices=[max(0,round((t-beat_offset)*bpm/60)) for t in targets]
source=html.read_text(encoding="utf-8")
source=re.sub(r'data-bpm="[^"]+"',f'data-bpm="{bpm:.3f}"',source,count=1)
source=re.sub(r'data-beat-offset="[^"]+"',f'data-beat-offset="{beat_offset:.4f}"',source,count=1)
source=re.sub(r'data-bar-offset="[^"]+"',f'data-bar-offset="{bar_offset:.4f}"',source,count=1)
for key,value in zip(("step1","step2","step3","recap"),beat_indices):
    source=re.sub(rf'data-{key}-beat="[^"]+"',f'data-{key}-beat="{value}"',source,count=1)
html.write_text(source,encoding="utf-8")
meta.update({"analyzed_bpm":bpm,"beat_offset":beat_offset,"bar_offset":bar_offset,"arrival_beats":dict(zip(("step1","step2","step3","recap"),beat_indices))})
meta_path.write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"Audio sync: {bpm:.2f} BPM; arrival beats={beat_indices}; beat offset={beat_offset:.3f}s")
