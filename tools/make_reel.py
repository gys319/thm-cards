"""카드 JPEG들로 인스타 릴스(1080x1920 MP4)를 만든다.
사용: python3 tools/make_reel.py [--bgm bright|upbeat|calm] "<위 문구>" out.mp4 card1.jpg card2.jpg ...
- --bgm: assets/bgm/의 직접 만든 BGM(저작권 문제 없음). 마감 7일 이내 upbeat, 세금·주의사항 calm, 그 외 bright. 생략하면 무음
- 위 문구: 화면 위쪽에 고정되는 한 줄 훅(검색 키워드 포함, 18자 안팎)
- 장당 4.5초, 0.5초 크로스페이드, 무음 오디오 트랙 포함
"""
import sys, pathlib, asyncio, subprocess, base64
from playwright.async_api import async_playwright
T=pathlib.Path(__file__).resolve().parent
fs=T/'node_modules/@fontsource'
css=''
for pkg,files in [('black-han-sans',['index.css']),('noto-sans-kr',['500.css','700.css'])]:
    for f in files:
        css+=(fs/pkg/f).read_text().replace('url(./files/',f'url(file://{fs/pkg}/files/')
args=sys.argv[1:]; bgm=None
if args[0]=='--bgm': bgm=T.parent/'assets/bgm'/f'{args[1]}.m4a'; args=args[2:]
hook,out,cards=args[0],args[1],args[2:]
def page(img):
    b64=base64.b64encode(pathlib.Path(img).read_bytes()).decode()
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{css}
body{{margin:0;word-break:keep-all}}</style></head><body>
<div style="width:1080px;height:1920px;background:#111827;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;font-family:'Noto Sans KR',sans-serif">
<div style="font-family:'Black Han Sans',sans-serif;font-size:76px;line-height:1.15;color:#FFD23F;text-align:center;padding:0 60px">{hook}</div>
<img src="data:image/jpeg;base64,{b64}" style="width:1000px;height:1250px;border-radius:28px;display:block">
<div style="font-size:36px;font-weight:700;color:#E5E7EB">@take_hidden_money · 저장해두세요</div>
</div></body></html>'''
async def frames():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        outs=[]
        for i,c in enumerate(cards):
            h=T/'_reel.html'; h.write_text(page(c))
            await pg.goto(f'file://{h}'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            f=T/f'_frame{i}.png'; await pg.screenshot(path=str(f)); outs.append(str(f))
        await b.close(); return outs
fr=asyncio.run(frames())
D,X=4.5,0.5
cmd=['ffmpeg','-y']
for f in fr: cmd+=['-loop','1','-t',str(D),'-i',f]
L=D*len(fr)-X*(len(fr)-1)
if bgm: cmd+=['-stream_loop','-1','-i',str(bgm)]
else: cmd+=['-f','lavfi','-t',str(L),'-i','anullsrc=r=44100:cl=stereo']
flt=''; last='[0:v]'
for i in range(1,len(fr)):
    off=D*i-X*i
    flt+=f'{last}[{i}:v]xfade=transition=fade:duration={X}:offset={off}[v{i}];'; last=f'[v{i}]'
flt+=f'{last}format=yuv420p,fps=30[vout];[{len(fr)}:a]atrim=0:{L},asetpts=N/SR/TB,volume=0.8,afade=t=out:st={L-1.2}:d=1.2[aout]'
cmd+=['-filter_complex',flt,'-map','[vout]','-map','[aout]','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out]
subprocess.run(cmd,check=True,capture_output=True)
for f in fr: pathlib.Path(f).unlink()
print(out)
