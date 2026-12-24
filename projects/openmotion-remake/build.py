#!/usr/bin/env python3
"""Bina audio, masa perkataan dan frame klip untuk remake NanoRev.
Guna: python3 build.py && node render.cjs && python3 build.py mux"""
import json, subprocess, sys, shutil
from pathlib import Path
H = Path(__file__).parent; N = H.parent/'nanorev-injector'; W = H/'.work'; W.mkdir(exist_ok=True)
sys.path.insert(0, str(N)); import build_video as bv
T = 1.10; FPS = 30
# (mula, tamat) dalam VO penuh, dipotong pada senyap; julat token
SEG = [(3.02,7.02,range(7,16)),(7.12,11.18,range(16,25)),(14.42,18.84,range(33,43)),(24.28,28.06,range(56,67)),
       (28.18,34.80,range(67,81)),(37.28,41.62,range(87,96)),(43.06,47.03,range(100,113)),(47.05,50.60,range(113,122)),(52.66,57.05,range(128,138))]
def run(*a): subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
tr = json.loads((N/'video/assets/audio/transcript.json').read_text())
words, off, pos = [], 0, {}
for a,b,r in SEG:
    for i in r:
        s=(off+max(tr[i]['start'],a)-a)/T; pos[i]=round(s,3); words.append([round(s,3),bv.DISPLAY[i],i])
    off += b-a
for w in words:
    if w[2]==8: w[0]=.32  # Whisper terlalu awal untuk 'harga'
DUR = round(off/T+.25,2)
# klip: nama, mula dalam sumber, token mula, token/saat tamat, laju
CLIPS = {'injektor':('s02',.2,1),'kereta':('s03',.8,1),'tangki':('s01',0,1),'karbon':('s05',.6,1.3),'letup':('s07',.0,1.3),
         'semburan':('s10',.0,1),'tuang':('s11',.6,1.2),'plug':('s04',.8,1)}
SFX = [('impact-bass-1',7,-9),('whoosh-short',9,-12),('glitch-1',11,-14),('impact-bass-2',15,-10),('whoosh',16,-12),('whoosh',18,-12),('whoosh',22,-12),
       ('glitch-2',33,-14),('whoosh-short',37,-12),('riser',53,-20),('impact-bass-1',61,-7),('whoosh',63,-12),('pop',67,-9),('whoosh-short',69,-12),('impact-bass-2',77,-10),
       ('whoosh',87,-12),('whoosh-short',93,-12),('whoosh',100,-12),('glitch-1',107,-15),('pop',115,-8),('whoosh',118,-12),('impact-bass-2',121,-9),
       ('whoosh',128,-12),('pop',130,-8),('impact-bass-1',132,-9),('pop',133,-8)]
if __name__=='__main__' and sys.argv[1:]!=['mux']:
    g=[f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-.03:.3f}:d=0.03[s{k}]" for k,(a,b,_) in enumerate(SEG)]
    run('-i',N/'assets/vo/vo.mp3','-filter_complex',';'.join(g)+';'+''.join(f'[s{k}]' for k in range(len(SEG)))+f'concat=n={len(SEG)}:v=0:a=1,atempo={T}[o]','-map','[o]',W/'vo.wav')
    ins,fl=['-i',W/'vo.wav'],['[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=0.3[v]']
    for k,(n,t,db) in enumerate(SFX,1):
        at=max(0,pos[t]-.04) if t in pos else pos[61]-1.2
        ins+=['-i',N/f'video/assets/audio/sfx/{n}.mp3']; fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:1.6,afade=t=out:st=1.2:d=0.4,volume={db}dB,adelay={int(at*1000)}:all=1[x{k}]")
    fl.append('[v]'+''.join(f'[x{k}]' for k in range(1,len(SFX)+1))+f'amix=inputs={len(SFX)+1}:normalize=0:duration=longest,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[o]')
    run(*ins,'-filter_complex',';'.join(fl),'-map','[o]',W/'audio.wav')
    shutil.rmtree(W/'clips',ignore_errors=True)
    for n,(f,ss,sp) in CLIPS.items():
        d=W/'clips'/n; d.mkdir(parents=True)
        rev=',reverse' if n=='tangki' else ''
        run('-i',N/f'assets/flow/{f}.mp4','-vf',f'trim=start={ss},setpts=(PTS-STARTPTS)/{sp}{rev},fps={FPS},scale=1080:1920:flags=lanczos','-q:v',3,d/'%03d.jpg')
    n={k.name:len(list(k.iterdir())) for k in (W/'clips').iterdir()}
    (W/'data.js').write_text('window.D='+json.dumps(dict(words=words,pos=pos,dur=DUR,fps=FPS,clips=n),ensure_ascii=False))
    print(DUR,n); print(' '.join(f'{i}:{w}@{t}' for t,w,i in words))
elif __name__=='__main__':
    run('-framerate',FPS,'-i',W/'f/%05d.jpg','-i',W/'audio.wav','-c:v','libx264','-crf',18,'-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',H/'output/nanorev-remake-v1.mp4')
