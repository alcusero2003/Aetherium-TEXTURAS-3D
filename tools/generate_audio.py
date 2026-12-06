#!/usr/bin/env python3
"""Generate original procedural OGG cues; requires Python 3 and ffmpeg/libvorbis."""
import math, random, struct, subprocess, sys, wave
from pathlib import Path
R=44100
rng=random.Random(7341)
def noise(n,a): return [rng.gauss(0,a) for _ in range(n)]
def tone(f,d,a):
 n=int(R*d); p=0.; out=[]
 for i in range(n):
  t=i/R; p+=2*math.pi*f*(1+.012*math.sin(2*math.pi*5.1*t))/R
  out.append(a*math.sin(p))
 return out
def add(dst,src,start):
 k=int(start*R)
 for i,v in enumerate(src):
  if k+i>=len(dst): break
  dst[k+i]+=v
def fade(src,attack=.03,release=.2):
 n=len(src); d=n/R
 return [v*min(1,(i/R)/attack)*min(1,max(0,(d-i/R)/release)) for i,v in enumerate(src)]
def filtered(d,a,w):
 raw=noise(int(R*d),a); ring=[0.]*w; total=0.; out=[]
 for i,v in enumerate(raw):
  j=i%w; total+=v-ring[j]; ring[j]=v; out.append(total/w)
 return out
def export(name,src,dst):
 peak=max(.001,max(abs(v) for v in src)); pcm=bytearray()
 for v in src: pcm.extend(struct.pack('<h',int(max(-1,min(1,math.tanh(v/(peak*1.7))*.78))*32767)))
 dst.mkdir(parents=True,exist_ok=True); wavp=dst/(name+'.wav'); oggp=dst/(name+'.ogg')
 with wave.open(str(wavp),'wb') as w:
  w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(pcm)
 subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(wavp),'-c:a','libvorbis','-q:a','4','-ar',str(R),'-ac','1',str(oggp)],check=True)
 wavp.unlink(); print('Generated',oggp)
def generate(dst):
 b=[0.]*int(R*1.65); air=filtered(1.65,.08,90)
 add(b,[v*math.sin(math.pi*min(1,i/(R*.2)))*min(1,max(0,(len(b)-i)/(R*.45))) for i,v in enumerate(air)],0)
 for f,a in [(310,.055),(465,.025),(620,.012)]: add(b,fade(tone(f,1.35,a),.18,.5),.12)
 export('jade_whisperfox_breath',b,dst)
 b=[0.]*int(R*.82)
 for st,d,f in [(.04,.23,720),(.39,.25,860)]:
  n=int(R*d); h=noise(n,.13); x=tone(f,d,.055); y=tone(f*1.7,d,.018)
  add(b,[h[i]*math.exp(-i/R*11)+x[i]*math.exp(-i/R*8)+y[i]*math.exp(-i/R*9) for i in range(n)],st)
 export('jade_whisperfox_sniff',b,dst)
 b=[0.]*int(R*2)
 for st,d,f0,f1,a in [(.18,.48,610,930,.22),(.86,.62,780,520,.18)]:
  n=int(R*d); p=0.; s=[]
  for i in range(n):
   t=i/R; p+=2*math.pi*(f0+(f1-f0)*t/d)/R; e=math.sin(math.pi*min(1,t/d))**1.3
   s.append((a*math.sin(p)+.055*math.sin(p*2.03)+rng.gauss(0,.035))*e)
  add(b,s,st)
 export('jade_whisperfox_call',b,dst)
 b=[0.]*int(R*.92)
 for st,d,a in [(.02,.22,.12),(.24,.19,.10),(.48,.18,.11)]: add(b,[v*math.exp(-i/R*8) for i,v in enumerate(filtered(d,a,16))],st)
 for st,f,a in [(.13,1100,.08),(.39,1480,.07),(.63,1760,.05)]: add(b,[v*math.exp(-i/R*35) for i,v in enumerate(tone(f,.055,a))],st)
 export('jade_whisperfox_forage',b,dst)
 b=[0.]*int(R*1.08)
 for st,d,f0,f1,a in [(.06,.27,180,260,.34),(.46,.34,220,390,.25)]:
  n=int(R*d); p=0.; s=[]
  for i in range(n):
   t=i/R; p+=2*math.pi*(f0+(f1-f0)*t/d)/R
   s.append((math.sin(p)+.35*math.sin(p*2.4)+rng.gauss(0,.22))*math.exp(-t*7)*a)
  add(b,s,st)
 export('jade_whisperfox_alert',b,dst)

 b=[0.]*int(R*2.35); n=int(R*1.95); phase=0.; howl=[]
 for i in range(n):
  t=i/R; progress=t/1.95
  fundamental=112+185*math.sin(math.pi*progress)+18*math.sin(2*math.pi*2.7*t)
  phase+=2*math.pi*fundamental/R
  envelope=math.sin(math.pi*min(1,progress))**0.72
  grain=rng.gauss(0,.035)
  howl.append(.34*envelope*(math.sin(phase)+.42*math.sin(phase*2.01)+.16*math.sin(phase*3.02)+grain))
 add(b,howl,.12)
 air=filtered(1.9,.035,120)
 add(b,[v*math.sin(math.pi*min(1,i/(R*.22)))*min(1,max(0,(len(b)-i)/(R*.38))) for i,v in enumerate(air)],.12)
 export('umbrafang_howl',b,dst)
if __name__=='__main__':
 generate(Path(sys.argv[1]) if len(sys.argv)>1 else Path('client/build/generated/audio-resources/assets/aetherium_texturas_3d/sounds'))
