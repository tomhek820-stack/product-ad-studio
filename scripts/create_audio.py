#!/usr/bin/env python3
"""Create a 20-second original, low-key ambient bed using only Python's standard library."""
import math, random, struct, wave
from pathlib import Path
RATE=44100
DURATION=22
OUT=Path("assets/coffee-ambience.wav")
OUT.parent.mkdir(parents=True,exist_ok=True)
random.seed(17)
# Warm suspended chord: D minor add9 / F / A, with a soft plucked motif.
notes=[(73.42,0.030),(110.00,0.025),(146.83,0.018),(174.61,0.014),(220.00,0.010),(293.66,0.006)]
plucks=[(2.2,440.00),(5.6,349.23),(8.9,392.00),(12.4,293.66),(15.7,349.23),(18.6,440.00)]
with wave.open(str(OUT),"wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE)
    block=[]
    for n in range(RATE*DURATION):
        t=n/RATE
        fade=min(1.0,t/1.8,max(0.0,(DURATION-t)/2.0))
        pulse=0.88+0.12*math.sin(2*math.pi*0.09*t)
        v=0.0
        for i,(f,a) in enumerate(notes):
            v += a*math.sin(2*math.pi*f*t + i*.17)
            v += a*.22*math.sin(2*math.pi*(f*2.003)*t + i*.31)
        for start,f in plucks:
            dt=t-start
            if 0 <= dt < 1.3:
                v += .055*math.sin(2*math.pi*f*dt)*math.exp(-3.4*dt)
        # Gentle filtered-noise texture, deliberately very quiet.
        noise=(random.random()*2-1)*.0018
        v=(v*pulse+noise)*fade*.72
        sample=max(-1,min(1,v))
        s=int(sample*32767)
        block.append(struct.pack("<hh",s,int(s*.985)))
        if len(block)>=4096:
            w.writeframes(b"".join(block)); block.clear()
    if block: w.writeframes(b"".join(block))
print(f"Created {OUT} ({DURATION}s)")
