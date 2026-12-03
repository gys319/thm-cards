"""카드 HTML(1080x1350)을 JPEG로 변환.
사용: python3 tools/render.py in1.html out1.jpg [in2.html out2.jpg ...]
처음 한 번: cd tools && npm i @fontsource/black-han-sans @fontsource/noto-sans-kr
"""
import sys, pathlib, asyncio
from playwright.async_api import async_playwright
T=pathlib.Path(__file__).resolve().parent
fs=T/'node_modules/@fontsource'
css=''
for pkg,files in [('black-han-sans',['index.css']),('noto-sans-kr',['400.css','500.css','700.css','900.css'])]:
    for f in files:
        css+=(fs/pkg/f).read_text().replace('url(./files/',f'url(file://{fs/pkg}/files/')
css+='body{margin:0;word-break:keep-all}'
async def main(pairs):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for src,out in pairs:
            html=pathlib.Path(src).read_text().replace('<head>','<head><style>'+css+'</style>',1)
            tmp=T/'_tmp.html'; tmp.write_text(html)
            await pg.goto(f'file://{tmp}'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=out,type='jpeg',quality=92,clip={'x':0,'y':0,'width':1080,'height':1350})
        await b.close()
a=sys.argv[1:]; asyncio.run(main([(a[i],a[i+1]) for i in range(0,len(a),2)]))
