#!/usr/bin/env python3
import argparse, math, os, shutil, subprocess, tempfile, wave, struct
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H,FPS,SECONDS=1080,1920,30,20
TOP=(31,18,13); BOTTOM=(91,48,27); CREAM=(255,239,210); GOLD=(224,163,91)
def font(n,b=False):
 p='/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf'
 return ImageFont.truetype(p,n) if os.path.exists(p) else ImageFont.load_default()
SM=font(34); MED=font(48,True); TITLE=font(96,True); HERO=font(112,True); TINY=font(26)
def ease(x):
 x=max(0,min(1,x)); return x*x*(3-2*x)
def background():
 im=Image.new('RGB',(W,H)); pix=im.load()
 for y in range(H):
  p=y/(H-1); c=tuple(int(TOP[i]*(1-p)+BOTTOM[i]*p) for i in range(3))
  for x in range(W): pix[x,y]=c
 return im.convert('RGBA')
BASE=background()
def glow(im,x,y,rgb=(205,125,65),rad=650):
 l=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(l)
 d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=(*rgb,115))
 im.alpha_composite(l.filter(ImageFilter.GaussianBlur(rad*.6)))
def text(d,s,y,f,fill=CREAM,spacing=2):
 widths=[d.textlength(c,font=f) for c in s]; x=(W-sum(widths)-spacing*(len(s)-1))/2
 for c,w in zip(s,widths): d.text((int(x),y),c,font=f,fill=fill); x+=w+spacing
def beans(im,t,n=14):
 d=ImageDraw.Draw(im)
 for i in range(n):
  x=(i*191+int(32*math.sin(t+i)))%W; y=(i*281+int(t*32*(i%3+1)))%H
  d.ellipse((x-30,y-18,x+30,y+18),fill=(83,43,25,115))
  d.arc((x-12,y-17,x+13,y+17),70,290,fill=(218,165,112,180),width=3)
def cup(im,t,center=(540,1160),s=1):
 x,y=center; d=ImageDraw.Draw(im)
 d.ellipse((x-220*s,y+185*s,x+220*s,y+250*s),fill=(12,7,5,100))
 d.ellipse((x+135*s,y-40*s,x+290*s,y+145*s),outline=(237,211,178),width=int(34*s))
 d.rounded_rectangle((x-205*s,y-115*s,x+205*s,y+210*s),radius=int(48*s),fill=(244,226,199),outline=(255,246,225),width=7)
 d.ellipse((x-205*s,y-145*s,x+205*s,y-65*s),fill=(255,241,216))
 d.ellipse((x-175*s,y-133*s,x+175*s,y-78*s),fill=(75,38,22))
 for j in range(3):
  sx=x+(j-1)*75+math.sin(t*2+j)*12; sy=y-210-((t*75+j*45)%105)
  d.arc((sx-28,sy-80,sx+28,sy+15),190,350,fill=(255,235,210,160),width=6)
def bag(im,t,center=(540,1000),s=1):
 x,y=center; d=ImageDraw.Draw(im)
 d.ellipse((x-275*s,y+385*s,x+275*s,y+475*s),fill=(10,5,3,120))
 d.polygon([(x-220*s,y-355*s),(x+220*s,y-355*s),(x+200*s,y+380*s),(x-200*s,y+380*s)],fill=(45,25,18))
 d.polygon([(x-220*s,y-355*s),(x+220*s,y-355*s),(x+185*s,y-270*s),(x-185*s,y-270*s)],fill=(78,43,28))
 d.line((x-215*s,y-265*s,x+215*s,y-265*s),fill=(190,133,82),width=5)
 d.rounded_rectangle((x-172*s,y-145*s,x+172*s,y+230*s),radius=18,fill=(238,216,180),outline=(210,169,119),width=4)
 d.ellipse((x-34*s,y-105*s,x+34*s,y-37*s),outline=(107,61,38),width=5)
 f=font(int(44*s),True); label='MIZAJ'; b=d.textbbox((0,0),label,font=f)
 d.text((x-(b[2]-b[0])/2,y-5*s),label,font=f,fill=(65,37,24))
 f2=font(max(13,int(18*s)),True); sub='COFFEE  •  ARABICA'; b=d.textbbox((0,0),sub,font=f2)
 d.text((x-(b[2]-b[0])/2,y+62*s),sub,font=f2,fill=(112,73,47))
 d.line((x-105*s,y+115*s,x+105*s,y+115*s),fill=(178,126,78),width=3)
def s1(t):
 im=BASE.copy(); glow(im,540,700); beans(im,t); cup(im,t)
 d=ImageDraw.Draw(im); text(d,'MAKE ROOM',250,TITLE,CREAM,5); text(d,'FOR A WARMER MOMENT',385,SM,GOLD,3)
 return im
def s2(t):
 im=BASE.copy(); glow(im,540,850,(204,121,63),620); beans(im,t+2,10)
 layer=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(layer); pts=[]
 for i in range(90):
  x=100+i*10; y=int(850+160*math.sin(i/12+t*2)+35*math.sin(i/5-t)); pts.append((x,y))
 d.line(pts,fill=(224,163,91,180),width=32); im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(18)))
 cup(im,t+1,(540,1180),1.05); d=ImageDraw.Draw(im)
 text(d,'RICH.',380,TITLE); text(d,'SMOOTH.',500,TITLE,GOLD); text(d,'A LITTLE MOMENT, MADE BETTER.',650,TINY)
 return im
def s3(t):
 im=BASE.copy(); glow(im,540,850,(220,139,76),700); beans(im,t+5,12); bag(im,t,(540,1000),.95)
 d=ImageDraw.Draw(im); text(d,'MEET YOUR NEW',245,MED); text(d,'DAILY RITUAL',325,TITLE,GOLD,3)
 return im
def s4(t):
 im=BASE.copy(); glow(im,540,850,(206,125,65),740); bag(im,t,(540,880),.78)
 d=ImageDraw.Draw(im); text(d,'MIZAJ COFFEE',1370,HERO,CREAM,2); text(d,'SLOW ROAST. DEEP COMFORT.',1520,SM,GOLD)
 d.rounded_rectangle((250,1640,830,1740),radius=50,outline=(232,188,132,230),width=3)
 text(d,'FIND YOUR MOMENT',1665,MED); text(d,'A WARMER WAY TO WAKE UP',1810,TINY)
 return im
SCENES=[s1,s2,s3,s4]
def frame(t):
 i=min(3,int(t//5)); local=t-i*5; a=SCENES[i](local)
 if i<3 and local>4.45:
  b=SCENES[i+1](local-4.45); a=Image.blend(a.convert('RGB'),b.convert('RGB'),ease((local-4.45)/.55))
 return a.convert('RGB')
def soundtrack(path):
 rate=48000
 with wave.open(str(path),'wb') as w:
  w.setnchannels(2); w.setsampwidth(2); w.setframerate(rate); buf=bytearray()
  for n in range(rate*SECONDS):
   t=n/rate; env=min(1,t/1.5,(SECONDS-t)/1.8); pulse=.72+.28*math.sin(2*math.pi*.11*t)
   v=(.105*math.sin(2*math.pi*110*t)+.055*math.sin(2*math.pi*164.81*t)+.035*math.sin(2*math.pi*220*t)+.018*math.sin(2*math.pi*329.63*t))*max(0,env)*pulse
   b=struct.pack('<h',int(max(-1,min(1,v))*32767)); buf.extend(b+b)
   if len(buf)>65536: w.writeframesraw(buf); buf.clear()
  if buf: w.writeframesraw(buf)
def main():
 p=argparse.ArgumentParser(); p.add_argument('--output',default='output/mizaj-coffee-ad.mp4'); out=Path(p.parse_args().output); out.parent.mkdir(parents=True,exist_ok=True)
 ff=shutil.which('ffmpeg')
 if not ff: raise SystemExit('FFmpeg is required.')
 with tempfile.TemporaryDirectory() as td:
  silent=Path(td)/'silent.mp4'; audio=Path(td)/'music.wav'
  cmd=[ff,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(silent)]
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for n in range(FPS*SECONDS): proc.stdin.write(frame(n/FPS).tobytes())
  proc.stdin.close()
  if proc.wait()!=0: raise RuntimeError('Video encoding failed.')
  soundtrack(audio)
  subprocess.run([ff,'-y','-i',str(silent),'-i',str(audio),'-c:v','copy','-c:a','aac','-b:a','160k','-t',str(SECONDS),'-shortest','-movflags','+faststart',str(out)],check=True)
 print(f'Rendered {out}: {W}x{H}, {FPS}fps, {SECONDS}s')
if __name__=='__main__': main()
