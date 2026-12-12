"""EP02 그래픽·썸네일 HTML 생성 후 tools/render_169.py로 렌더.
사용: python3 youtube/EP02_2027-household-changes/build.py (저장소 루트에서)
"""
import pathlib, subprocess
D = pathlib.Path(__file__).resolve().parent
ROOT = D.parents[1]
DATE = '2026.12.12 기준'
NAVY, YEL, RED = '#111827', '#FFD23F', '#DC2626'
BH = "font-family:'Black Han Sans',sans-serif"


def page(body, src, theme='dark', badge=''):
    bg, fg, sub = {'dark': (NAVY, '#FFFFFF', '#CBD5E1'), 'light': ('#FFFFFF', NAVY, '#6B7280'), 'yellow': (YEL, NAVY, '#374151')}[theme]
    logo = YEL if theme == 'dark' else NAVY
    b = f'<div style="background:{RED};color:#fff;font-size:34px;font-weight:900;border-radius:12px;padding:10px 24px">{badge}</div>' if badge else ''
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"></head><body>
<div style="width:1920px;height:1080px;box-sizing:border-box;padding:64px 96px;background:{bg};color:{fg};font-family:'Noto Sans KR',sans-serif;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="{BH};font-size:40px;color:{logo}">받을건받자</div>{b}</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:28px">{body}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:24px;color:{sub}">출처: {src}</div><div style="font-size:24px;color:{sub}">{DATE}</div></div>
</div></body></html>'''


def h(t, size=88, color=''):
    return f'<div style="{BH};font-size:{size}px;line-height:1.15;{"color:"+color if color else ""}">{t}</div>'


def p(t, size=46, color=''):
    return f'<div style="font-size:{size}px;line-height:1.4;{"color:"+color if color else ""}">{t}</div>'


def rows(items, line='#E5E7EB', size=46):
    return '<div style="display:flex;flex-direction:column;gap:14px">' + ''.join(
        f'<div style="display:flex;justify-content:space-between;gap:40px;font-size:{size}px;border-bottom:2px solid {line};padding-bottom:12px"><span>{a}</span><b>{b}</b></div>' for a, b in items) + '</div>'


def box(inner, bg=YEL, fg=NAVY):
    return f'<div style="background:{bg};color:{fg};border-radius:28px;padding:36px 44px;display:flex;flex-direction:column;gap:12px">{inner}</div>'


MW = '고용노동부 보도자료(2026.8.5) · 2027년 적용 최저임금 고시'
YC = '국토교통부 발표, 대한민국 정책브리핑(2026.11.25)'
SC = '한국장학재단 국가장학금 Ⅰ유형 안내 · 교육부(정책브리핑 2026.11.24)'
MI = '보건복지부 제80차 중앙생활보장위원회 의결, 대한민국 정책브리핑(2026.7.28)'
BA = '행정안전부 발표, 대한민국 정책브리핑(2026.11.30)'

G = {
'01-03_hook': page(
    p('이번 달부터 내년 초까지', 52, '#E5E7EB') + h('우리 집 지갑,<br>이렇게 달라져요', 140, YEL) + p('월급 · 교통비 · 장학금 · 복지 기준', 52), MW + ' 외', 'dark'),
'04-08_conclusion': page(
    h('결론부터', 88) + rows([('① 최저임금', '시급 10,700원'), ('② 청소년 모두의카드', '12월부터 교통비 환급'), ('③ 국가장학금 1차 신청', '1월 7일(목) 18시 마감'), ('④ 인스타에 안 올린 숫자', '뒤에서 공개')], size=52),
    '고용노동부 · 국토교통부 · 한국장학재단', 'light'),
'09-12_minimum-wage': page(
    p('2027년 최저임금 (시급)', 52, '#374151') + h('10,700원', 260) + p('올해 10,320원 → <b>+380원 (3.7%)</b>', 52) +
    box(p('한 달로 치면', 40) + h('월 2,236,300원', 96), NAVY, YEL), MW, 'yellow'),
'13-15_minimum-wage-check': page(
    h('이것만 확인', 88) + rows([('계산 기준', '주 40시간 · 월 209시간'), ('적용 대상', '업종 구분 없이 모든 사업장'), ('적용 시기', '2027년 1월 1일부터')], size=50) +
    box(h('1월 급여명세서에서<br>시급 10,700원 이상인지 보기', 72)) + p('내 경우가 해당되는지는 고용노동부 1350에서 확인', 36, RED), MW, 'light'),
'16-19_youth-card': page(
    p('12월 1일부터 만 13~18세도', 52, '#E5E7EB') + h('청소년 모두의카드', 110, YEL) +
    '<div style="display:flex;gap:36px">' +
    box(p('정률형', 44) + h('쓴 교통비의 20%', 80) + p('환급', 40)) +
    box(p('정액형 (수도권·일반형)', 44) + h('월 6.2만원 초과분', 80) + p('전액 환급', 40)) + '</div>' +
    p('기준금액 지역별 상이', 38, '#CBD5E1'), YC, 'dark'),
'20-22_youth-card-how': page(
    h('환급 받는 3단계', 88) + rows([('1. 청소년용 선불·체크카드 발급', '12개 카드사'), ('2. 모두의카드 앱·누리집 회원가입', ''), ('3. 카드 등록', '여기까지 해야 환급 시작')], size=50) +
    box(h('두 방식 중 환급액 큰 쪽이 자동 적용', 64)) + p('발급 카드사·지역별 기준금액은 모두의카드 앱·누리집에서 확인', 36, RED), YC, 'light'),
'23-26_scholarship': page(
    h('국가장학금 10구간 → 5구간', 88) + p('2027년 1학기부터 · Ⅰ유형 연간 최대 지원금액', 40, '#374151') +
    rows([('가 구간 (기존 1~3구간)', '600만원'), ('나 구간 (기존 4~6구간)', '440만원'), ('다 구간 (기존 7~8구간)', '360만원'), ('라 구간 (기존 9구간)', '100만원'), ('마 구간 (기존 10구간)', '지원 없음')], size=48) +
    p('※ 장학재단 안내: 2027년도 정부예산(안) 기준으로 변경될 수 있음 · 기초·차상위는 등록금 범위 내 전액', 32, RED), SC, 'light'),
'27-29_scholarship-deadline': page(
    p('2027년 1학기 국가장학금 1차', 52, '#E5E7EB') +
    '<div style="display:flex;gap:36px">' +
    box(p('학생 신청', 44) + h('1월 7일(목)<br>18시', 104)) +
    box(p('서류 제출 · 가구원 동의', 44) + h('1월 14일(목)<br>18시', 104), '#FFFFFF') + '</div>' +
    p('재학생은 원칙적으로 1차에만 신청 가능 · 문의 한국장학재단 1599-2000', 40), SC, 'dark'),
'30-32_trend': page(
    h('요즘 흐름: 정부가 대신 신청', 88) + p('12월 1일부터 정부24 <b>혜택알리미</b> 자동 신청 시범', 50) +
    box(p('미리 동의하면', 44) + h('지방정부 혜택 19개 자동 신청', 84) + p('임신 · 출산·육아 · 다자녀 · 전입 · 입영 (금액 지역별 상이)', 40)) +
    p('별도 앱 없음 · 같은 이름의 앱이나 문자 링크는 누르지 마세요', 38, RED), BA, 'light'),
'33-38_exclusive-median-income': page(
    h('인스타에는 안 올린 숫자', 88) + p('지원금 대상을 가르는 기준, <b style="color:#fff">기준 중위소득</b>', 48, '#E5E7EB') +
    box(p('2027년 4인 가구 기준 중위소득 (월)', 40) + h('6,929,885원', 150) + p('올해 6,494,738원보다 <b>+6.7%, 역대 최대 인상</b>', 40)) +
    p('15개 부처 · 80개 복지사업의 선정 기준 → 올해 아깝게 떨어진 집도 내년엔 대상이 될 수 있어요', 40, '#E5E7EB'),
    MI, 'dark', '▶ 유튜브 단독'),
'39-42_our-home': page(
    h('그래서 우리 집은?', 88) + p('2027년 급여별 선정 기준 (기준 중위소득 대비)', 40, '#374151') +
    rows([('생계급여', '32% 이하'), ('의료급여', '40% 이하'), ('주거급여', '48% 이하'), ('교육급여', '50% 이하')], size=46) +
    f'<div style="display:flex;justify-content:space-between;align-items:center;background:{NAVY};color:#fff;border-radius:24px;padding:24px 40px"><span style="font-size:42px;font-weight:900">4인 가구 생계급여 기준선 (월)</span><span style="{BH};font-size:88px;color:{YEL}">2,217,563원</span></div>' +
    p('복지로 모의계산으로 먼저 보고, 정확한 대상 여부는 주민센터·129에서 확인', 34, RED), MI, 'light'),
'43-46_checklist': page(
    h('체크리스트', 96, YEL) + rows([('☐ 1월 급여명세서', '시급 10,700원 이상?'), ('☐ 중고등학생 자녀', '모두의카드 발급 + 앱 등록'), ('☐ 대학생 자녀', '국가장학금 1월 7일 18시 전 신청')], '#374151', 52),
    '고용노동부 · 국토교통부 · 한국장학재단', 'dark'),
'47-49_cta': page(
    h('놓치면 0원, 챙기면 내 돈', 110) + p('매일 지원금 카드뉴스는 인스타그램', 50) + h('@take_hidden_money', 120) + p('저장 · 공유 · 구독', 56),
    '받을건받자', 'yellow'),
}


def thumb(top, big, bottom, theme='dark', badge=''):
    bg, fg = (NAVY, '#FFFFFF') if theme == 'dark' else (YEL, NAVY)
    b = f'<div style="background:{RED};color:#fff;font-size:36px;font-weight:900;border-radius:12px;padding:8px 22px">{badge}</div>' if badge else ''
    logo = YEL if theme == 'dark' else NAVY
    bb, bf = (YEL, NAVY) if theme == 'dark' else (NAVY, YEL)
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"></head><body><div style="width:1280px;height:720px;box-sizing:border-box;padding:56px 64px;background:{bg};color:{fg};font-family:'Noto Sans KR',sans-serif;display:flex;flex-direction:column;justify-content:space-between"><div style="display:flex;justify-content:space-between;align-items:center"><div style="{BH};font-size:40px;color:{logo}">받을건받자</div>{b}</div>
<div><div style="{BH};font-size:76px;line-height:1.1">{top}</div><div style="{BH};font-size:180px;line-height:1.05;color:{RED if theme=='yellow' else YEL}">{big}</div></div>
<div style="align-self:flex-start;background:{bb};color:{bf};{BH};font-size:60px;border-radius:16px;padding:10px 28px">{bottom}</div></div></body></html>'''


T = {
'A_2027-changes': thumb('12월부터 내년까지', '4가지 바뀐다', '우리 집 지갑은?'),
'B_wage-10700': thumb('최저임금 시급', '10,700원', '월 2,236,300원', 'yellow'),
'C_exclusive-median': thumb('복지 기준 역대 최대 인상', '+6.7%', '우리 집도 대상일까?', 'dark', '▶ 유튜브 단독'),
}

args, targs = [], []
for folder, data, lst in [('graphics', G, args), ('thumbnail', T, targs)]:
    (D / folder / 'src').mkdir(parents=True, exist_ok=True)
    for k, v in data.items():
        f = D / folder / 'src' / f'{k}.html'
        f.write_text(v)
        lst += [str(f), str(D / folder / f'{k}.jpg')]
r169 = ROOT / 'tools/render_169.py'
subprocess.run(['python3', str(r169)] + args, check=True)
subprocess.run(['python3', str(r169), '--thumb'] + targs, check=True)
