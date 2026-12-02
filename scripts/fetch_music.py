#!/usr/bin/env python3
"""Fetch a licensed background track when a direct free-library URL is supplied.
If no verifiable download is configured, synthesize a soft 120 BPM tone with FFmpeg.
"""
from __future__ import annotations
import json, os, subprocess, sys
from pathlib import Path
import requests

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets/music.mp3"
OUT.parent.mkdir(parents=True,exist_ok=True)
TIMEOUT=(15,60)
HEADERS={"User-Agent":"product-ad-studio/1.0 (background music fetcher)"}

def download(url:str, source:str)->bool:
    try:
        response=requests.get(url,headers=HEADERS,timeout=TIMEOUT,stream=True,allow_redirects=True)
        response.raise_for_status()
        ctype=response.headers.get("content-type","").lower()
        if "text/html" in ctype or "application/json" in ctype:
            raise ValueError(f"URL returned {ctype}, not an audio file")
        tmp=OUT.with_suffix(".download")
        total=0
        with tmp.open("wb") as f:
            for chunk in response.iter_content(128*1024):
                if chunk:
                    total+=len(chunk)
                    if total>35*1024*1024:
                        raise ValueError("Audio file exceeds 35 MB safety limit")
                    f.write(chunk)
        if total<50_000:
            raise ValueError("Downloaded file is too small to be a music track")
        with tmp.open("rb") as f:
            signature=f.read(4)
        if not (signature.startswith(b"ID3") or signature[:2] in (b"\xff\xfb",b"\xff\xf3",b"\xff\xf2") or signature==b"RIFF" or signature==b"OggS" or signature==b"fLaC"):
            raise ValueError("Downloaded data does not look like a supported audio file")
        tmp.replace(OUT)
        meta={"source":source,"url":url,"bpm":float(os.getenv("MUSIC_BPM") or "120"),"license_note":os.getenv("MUSIC_LICENSE_NOTE") or ("CC0 1.0 Universal — public domain dedication; no attribution required." if "CC0" in source else "Verify the source license and attribution requirements before public distribution.")}
        (ROOT/"assets/music-meta.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
        print(f"Downloaded background music from {source} ({total} bytes)")
        return True
    except Exception as exc:
        print(f"Music download unavailable ({source}): {exc}",file=sys.stderr)
        return False

# A public direct-download URL from a free library can be provided without an API key.
direct=os.getenv("MUSIC_URL","").strip()
if direct and download(direct,os.getenv("MUSIC_SOURCE","configured free music library")):
    raise SystemExit(0)

# Default to an independently released CC0 track suited to technical explainers.
# The source repository documents CC0 1.0 for every track; givemotion analyzes its actual BPM below.
cc0_url="https://raw.githubusercontent.com/uncle-sheepsky/duru-ai-cc0-bgm/main/mp3/duru-ai-ep2-music.mp3"
if download(cc0_url,"DURU-AI CC0 BGM library"):
    meta=json.loads((ROOT/"assets/music-meta.json").read_text(encoding="utf-8"))
    meta.update({"license":"CC0 1.0 Universal","license_url":"https://github.com/uncle-sheepsky/duru-ai-cc0-bgm/blob/main/LICENSE","artist":"DURU-AI","title":"DURU-AI EP2 Music"})
    (ROOT/"assets/music-meta.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding="utf-8")
    raise SystemExit(0)

# Free Music Archive's API requires a user API key; this branch is optional.
fma_key=os.getenv("FMA_API_KEY","").strip()
track_id=os.getenv("FMA_TRACK_ID","").strip()
if fma_key and track_id:
    try:
        api=requests.get("https://freemusicarchive.org/api/get/tracks.json",
            params={"api_key":fma_key,"track_id":track_id},headers=HEADERS,timeout=TIMEOUT)
        api.raise_for_status()
        payload=api.json()
        tracks=payload.get("dataset",[])
        if tracks:
            track=tracks[0]
            url=track.get("track_file") or track.get("track_file_url")
            if url and download(url,"Free Music Archive"):
                meta=json.loads((ROOT/"assets/music-meta.json").read_text(encoding="utf-8"))
                meta.update({"title":track.get("track_title"),"artist":track.get("artist_name"),"license":track.get("license_title"),"license_url":track.get("license_url")})
                (ROOT/"assets/music-meta.json").write_text(json.dumps(meta,indent=2),encoding="utf-8")
                raise SystemExit(0)
    except Exception as exc:
        print(f"Free Music Archive API unavailable: {exc}",file=sys.stderr)

# Pixabay Music direct download links can be supplied as MUSIC_URL. The public API
# does not expose a reliable unauthenticated music-file endpoint for this workflow.
print("No verifiable free-library audio URL configured; generating a temporary FFmpeg bed.")
cmd=[
 "ffmpeg","-y","-f","lavfi","-i",
 "sine=frequency=110:sample_rate=44100:duration=25",
 "-af","tremolo=f=2:d=0.55,volume=0.22,afade=t=in:st=0:d=0.8,afade=t=out:st=23.5:d=1.5",
 "-codec:a","libmp3lame","-b:a","128k",str(OUT)
]
result=subprocess.run(cmd,check=False,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
if result.returncode:
    raise RuntimeError(f"FFmpeg fallback failed: {result.stderr[-1800:]}")
(ROOT/"assets/music-meta.json").write_text(json.dumps({
 "source":"FFmpeg temporary synthesized tone (not a downloaded music track)",
 "bpm":120,"beat_offset":0,"bar_offset":0,
 "note":"Replace with a properly licensed music file and set MUSIC_URL/MUSIC_BPM before publishing."
},indent=2),encoding="utf-8")
print(f"Created fallback soundtrack: {OUT}")
