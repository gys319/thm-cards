"""유튜브용 HTML을 JPEG로 변환 (기본 1920x1080 그래픽, --thumb 이면 1280x720 썸네일).
사용: python3 tools/render_169.py [--thumb] in1.html out1.jpg [in2.html out2.jpg ...]
처음 한 번: cd tools && npm i @fontsource/black-han-sans @fontsource/noto-sans-kr
HTML 최상위 div 크기를 뷰포트와 같게(1920x1080 또는 1280x720) 맞춘다.
렌더 후 넘침 검사: 화면 밖으로 나간 요소가 있으면 경고를 출력한다.
"""
import sys, pathlib, asyncio
from playwright.async_api import async_playwright
T = pathlib.Path(__file__).resolve().parent
fs = T / 'node_modules/@fontsource'
css = ''
for pkg, files in [('black-han-sans', ['index.css']), ('noto-sans-kr', ['400.css', '500.css', '700.css', '900.css'])]:
    for f in files:
        css += (fs / pkg / f).read_text().replace('url(./files/', f'url(file://{fs/pkg}/files/')
css += 'body{margin:0;word-break:keep-all}'

CHECK = """([W,H]) => {
  const bad = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0) continue;
    if (r.right > W + 1 || r.bottom > H + 1) bad.push(el.textContent.trim().slice(0, 30));
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible') bad.push('clip:' + el.textContent.trim().slice(0, 30));
  }
  return bad;
}"""

async def main(pairs, W, H):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        for src, out in pairs:
            html = pathlib.Path(src).read_text().replace('<head>', '<head><style>' + css + '</style>', 1)
            tmp = T / '_tmp169.html'; tmp.write_text(html)
            await pg.goto(f'file://{tmp}'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            bad = await pg.evaluate(CHECK, [W, H])
            if bad: print('넘침 경고', src, bad[:5])
            await pg.screenshot(path=out, type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': W, 'height': H})
        tmp.unlink(missing_ok=True)
        await b.close()

a = sys.argv[1:]
W, H = 1920, 1080
if a and a[0] == '--thumb':
    W, H = 1280, 720; a = a[1:]
asyncio.run(main([(a[i], a[i + 1]) for i in range(0, len(a), 2)], W, H))
