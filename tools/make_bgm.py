"""릴스용 BGM을 직접 합성한다(저작권 문제 없음). 결과: assets/bgm/<이름>.m4a
사용: python3 tools/make_bgm.py   (세 곡을 모두 다시 만든다)
- bright : 밝은 정보 전달용 (C장조, 104bpm)  → 새 제도·일반 지원금
- upbeat : 경쾌·긴박 (F장조, 122bpm)        → 마감 임박(7일 이내)
- calm   : 차분 (A단조 느낌, 88bpm)          → 세금·연말정산·주의사항
"""
import numpy as np, subprocess, pathlib
from scipy.io import wavfile
SR=44100
R=pathlib.Path(__file__).resolve().parent.parent/'assets/bgm'
def note(m): return 440*2**((m-69)/12)
def env(n,a=0.01,r=0.3):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def tone(f,dur,kind='sine',a=0.01,r=0.4,amp=1.0):
    n=int(dur*SR); t=np.arange(n)/SR
    if kind=='sine': w=np.sin(2*np.pi*f*t)
    elif kind=='tri': w=2*np.abs(2*((f*t)%1)-1)-1
    elif kind=='epiano': w=np.sin(2*np.pi*f*t+0.8*np.exp(-t*3)*np.sin(2*np.pi*f*2*t))
    return w*env(n,a,r)*amp
def kick(dur):
    n=int(dur*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat(dur,seed):
    n=int(dur*SR); rng=np.random.default_rng(seed); w=rng.standard_normal(n)
    w=np.diff(w,prepend=0)  # high-pass-ish
    return w*np.exp(-np.arange(n)/SR*60)*0.15
def song(name,root,bpm,prog,minor=False,bars=8):
    beat=60/bpm; total=int(bars*4*beat*SR)+SR; out=np.zeros(total)
    def add(sig,start,gain):
        s=int(start*SR); e=min(total,s+len(sig)); out[s:e]+=sig[:e-s]*gain
    scale=[0,3,5,7,10] if minor else [0,2,4,7,9]
    for b in range(bars):
        deg=prog[b%len(prog)]; t0=b*4*beat
        chord=[root+deg+x for x in ([0,3,7] if (minor and deg in (0,5)) or (not minor and deg in (9,)) else [0,4,7])]
        for m in chord: add(tone(note(m-12),4*beat,'sine',0.3,2.5),t0,0.10)   # pad
        add(tone(note(root+deg-24),4*beat,'tri',0.02,1.2),t0,0.18)            # bass
        for i in range(8):                                                      # arpeggio
            m=chord[i%3]+(12 if i%4==3 else 0)
            add(tone(note(m),beat*0.9,'epiano',0.005,0.35),t0+i*beat/2,0.10)
        for i in range(4):
            add(kick(beat),t0+i*beat,0.35 if i%2==0 else 0.22)
            add(hat(beat/2,b*8+i),t0+i*beat+beat/2,1.0)
        if b%2==1:                                                              # small melody
            for i,k in enumerate([0,2,4,2]):
                m=root+12+scale[(k+b)%5]
                add(tone(note(m),beat*0.8,'sine',0.01,0.5),t0+i*beat,0.07)
    out=out[:int(bars*4*beat*SR)]
    out/=np.max(np.abs(out))*1.15
    fade=int(SR*1.0); out[-fade:]*=np.linspace(1,0,fade); out[:int(SR*0.3)]*=np.linspace(0,1,int(SR*0.3))
    st=np.stack([out,np.roll(out,int(SR*0.012))],1)
    wav=R/f'{name}.wav'; wavfile.write(wav,SR,(st*32767).astype(np.int16))
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(wav),'-c:a','aac','-b:a','160k',str(R/f'{name}.m4a')],check=True); wav.unlink()
R.mkdir(parents=True,exist_ok=True)
song('bright',60,104,[0,7,9,5])
song('upbeat',65,122,[0,5,7,0,9,5,7,7])
song('calm',57,88,[0,8,3,10],minor=True)
print('ok')
