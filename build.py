# 공통 템플릿(_template.html)으로 아이별 페이지를 만든다:  python3 build.py
import json, pathlib
here = pathlib.Path(__file__).parent
tpl = (here / '_template.html').read_text(encoding='utf-8')

ACORN = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="18.5" y="2" width="3" height="7" rx="1.5" fill="#5a3517"/>'
         '<ellipse cx="20" cy="25" rx="11" ry="12.5" fill="#c07a34"/><ellipse cx="16" cy="24" rx="3" ry="6" fill="#dd9a55"/>'
         '<path d="M6 17 Q20 3 34 17 Q34 21 20 21 Q6 21 6 17Z" fill="#6e4320"/>'
         '<path d="M10 15 L30 15 M9 18 L31 18" stroke="#58331a" stroke-width="1"/></svg>')

BALL = ('<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18" fill="#fff" stroke="#222" stroke-width="1.6"/>'
        '<polygon points="20,13 26.7,17.8 24.1,25.7 15.9,25.7 13.3,17.8" fill="#222"/>'
        '<path d="M20 13V3.5M26.7 17.8L35.5 14.5M24.1 25.7L29.5 33.5M15.9 25.7L10.5 33.5M13.3 17.8L4.5 14.5" stroke="#222" stroke-width="1.5"/>'
        '<path d="M15 3.2 20 6.5 25 3.2Z M34.5 10 35 17 38 19Z M2 19 5 17 5.5 10Z M8 31 12.5 35.5 13 33Z M27 33 27.5 35.5 32 31Z" fill="#222"/></svg>')

SQUIRREL = '''<svg viewBox="0 0 220 210" role="img" aria-label="피그미다람쥐 캐릭터">
<path d="M128 178C198 176 208 98 178 62C158 38 122 44 128 76C133 100 166 96 160 72" fill="none" stroke="#b5622a" stroke-width="38" stroke-linecap="round"/>
<path d="M128 178C198 176 208 98 178 62C158 38 122 44 128 76" fill="none" stroke="#e29a57" stroke-width="14" stroke-linecap="round" opacity=".7"/>
<ellipse cx="100" cy="150" rx="44" ry="46" fill="#cf7d3a"/>
<ellipse cx="97" cy="158" rx="27" ry="33" fill="#f8dfb8"/>
<ellipse cx="70" cy="194" rx="16" ry="8" fill="#b5622a"/><ellipse cx="124" cy="194" rx="16" ry="8" fill="#b5622a"/>
<ellipse cx="62" cy="46" rx="12" ry="18" fill="#cf7d3a" transform="rotate(-18 62 46)"/><ellipse cx="62" cy="48" rx="6" ry="10" fill="#f3b2a2" transform="rotate(-18 62 48)"/>
<ellipse cx="122" cy="46" rx="12" ry="18" fill="#cf7d3a" transform="rotate(18 122 46)"/><ellipse cx="122" cy="48" rx="6" ry="10" fill="#f3b2a2" transform="rotate(18 122 48)"/>
<circle cx="92" cy="88" r="44" fill="#cf7d3a"/>
<path d="M92 46 L86 30 L96 44" fill="#cf7d3a"/>
<ellipse cx="92" cy="104" rx="27" ry="20" fill="#f8dfb8"/>
<path d="M58 78 Q66 72 74 78 M110 78 Q118 72 126 78" stroke="#8a4a1e" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="74" cy="88" r="9" fill="#2b1a0e"/><circle cx="110" cy="88" r="9" fill="#2b1a0e"/>
<circle cx="77" cy="84" r="3.4" fill="#fff"/><circle cx="113" cy="84" r="3.4" fill="#fff"/>
<ellipse cx="92" cy="99" rx="5" ry="3.6" fill="#5a2e14"/>
<path d="M85 106 Q92 112 99 106" stroke="#5a2e14" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<circle cx="64" cy="102" r="7" fill="#f2949a" opacity=".55"/><circle cx="120" cy="102" r="7" fill="#f2949a" opacity=".55"/>
<g transform="translate(76 118) scale(.85)">''' + ACORN[ACORN.index('>')+1:-6] + '''</g>
<ellipse cx="80" cy="138" rx="10" ry="8" fill="#cf7d3a"/><ellipse cx="110" cy="138" rx="10" ry="8" fill="#cf7d3a"/>
</svg>'''

KICKER = '''<svg viewBox="0 0 220 210" role="img" aria-label="축구를 좋아하는 아이 캐릭터">
<path d="M84 150 L78 190" stroke="#f3c39b" stroke-width="15" stroke-linecap="round"/>
<path d="M114 150 L140 176" stroke="#f3c39b" stroke-width="15" stroke-linecap="round"/>
<path d="M80 172 L77 186" stroke="#fff" stroke-width="16" stroke-linecap="round"/>
<path d="M132 168 L141 177" stroke="#fff" stroke-width="16" stroke-linecap="round"/>
<ellipse cx="72" cy="196" rx="16" ry="8" fill="#1d1d1d"/>
<ellipse cx="150" cy="182" rx="15" ry="8" fill="#1d1d1d" transform="rotate(40 150 182)"/>
<rect x="70" y="128" width="58" height="30" rx="8" fill="#fff" stroke="#d9d9d9"/>
<path d="M66 82 L134 82 L138 134 L62 134Z" fill="#1f5fd6"/>
<path d="M66 82 L42 112 L54 122 L72 102Z M134 82 L158 106 L148 118 L128 102Z" fill="#1f5fd6"/>
<path d="M88 82 Q100 94 112 82" fill="none" stroke="#fff" stroke-width="5"/>
<text x="100" y="124" text-anchor="middle" font-family="Jua,sans-serif" font-size="28" fill="#fff">10</text>
<circle cx="46" cy="124" r="9" fill="#f3c39b"/><circle cx="156" cy="120" r="9" fill="#f3c39b"/>
<circle cx="70" cy="52" r="7" fill="#f3c39b"/><circle cx="130" cy="52" r="7" fill="#f3c39b"/>
<circle cx="100" cy="50" r="32" fill="#f6cba6"/>
<path d="M68 48 Q66 14 100 16 Q134 14 132 48 Q126 30 118 34 L114 22 L106 32 L98 20 L92 32 L84 24 L80 36 Q72 32 68 48Z" fill="#2a1d14"/>
<circle cx="88" cy="52" r="5" fill="#2a1d14"/><circle cx="112" cy="52" r="5" fill="#2a1d14"/>
<circle cx="90" cy="50" r="1.8" fill="#fff"/><circle cx="114" cy="50" r="1.8" fill="#fff"/>
<path d="M88 64 Q100 76 112 64 Z" fill="#c2413a"/>
<circle cx="78" cy="62" r="6" fill="#f2949a" opacity=".5"/><circle cx="122" cy="62" r="6" fill="#f2949a" opacity=".5"/>
<g transform="translate(160 160) scale(1.25)">''' + BALL[BALL.index('>')+1:-6] + '''</g>
</svg>'''

CLUE = ('<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M26 26 L36 36" stroke="#6b4423" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="17" cy="17" r="12" fill="#dff1f7" stroke="#c8902e" stroke-width="4"/>'
        '<path d="M11 13 Q14 9 19 10" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
        '<text x="17" y="22.5" text-anchor="middle" font-family="Jua,sans-serif" font-size="13" fill="#8c2f39">?</text></svg>')

DETECTIVE = '''<svg viewBox="0 0 220 210" role="img" aria-label="꼬마 탐정 캐릭터">
<rect x="78" y="168" width="16" height="26" rx="6" fill="#4a3a2e"/><rect x="104" y="168" width="16" height="26" rx="6" fill="#4a3a2e"/>
<ellipse cx="84" cy="197" rx="15" ry="7" fill="#2b1d14"/><ellipse cx="116" cy="197" rx="15" ry="7" fill="#2b1d14"/>
<path d="M70 96 L130 96 L142 176 L58 176Z" fill="#d4ad72"/>
<path d="M100 98 L100 176" stroke="#b48a50" stroke-width="2"/>
<rect x="62" y="140" width="76" height="9" fill="#8a6234"/><rect x="94" y="139" width="12" height="11" rx="2" fill="#e7c36a"/>
<circle cx="92" cy="118" r="3" fill="#8a6234"/><circle cx="92" cy="160" r="3" fill="#8a6234"/><circle cx="108" cy="118" r="3" fill="#8a6234"/><circle cx="108" cy="160" r="3" fill="#8a6234"/>
<path d="M70 96 L100 118 L130 96 L122 92 L100 106 L78 92Z" fill="#b48a50"/>
<path d="M82 92 Q100 102 118 92 L116 100 Q100 108 84 100Z" fill="#3f8f6a"/>
<path d="M70 100 L50 140 L60 146 L78 118Z" fill="#d4ad72"/><circle cx="54" cy="146" r="9" fill="#f6cba6"/>
<path d="M130 100 L150 84 L158 92 L136 116Z" fill="#d4ad72"/>
<circle cx="100" cy="62" r="32" fill="#f6cba6"/>
<circle cx="68" cy="64" r="7" fill="#f6cba6"/>
<path d="M70 58 Q72 70 76 76 L72 52Z M130 58 Q128 70 124 76 L128 52Z" fill="#5a3a22"/>
<path d="M66 50 Q66 18 100 16 Q134 18 134 50Z" fill="#9a6a3e"/>
<path d="M76 24 L76 50 M88 18 L88 50 M100 16 L100 50 M112 18 L112 50 M124 24 L124 50 M68 30 L132 30 M66 41 L134 41" stroke="#7a4f2a" stroke-width="2.2"/>
<path d="M60 50 Q100 60 140 50 Q150 50 156 46 Q140 60 100 62 Q60 60 52 50Z" fill="#7a4f2a"/>
<circle cx="100" cy="15" r="5" fill="#7a4f2a"/>
<circle cx="88" cy="64" r="5" fill="#2a1d14"/><circle cx="89.8" cy="62" r="1.8" fill="#fff"/>
<path d="M90 80 Q100 88 110 80" stroke="#7a3a2a" stroke-width="3" fill="none" stroke-linecap="round"/>
<circle cx="80" cy="74" r="6" fill="#f2949a" opacity=".5"/>
<path d="M140 92 L160 116" stroke="#6b4423" stroke-width="10" stroke-linecap="round"/>
<circle cx="158" cy="120" r="9" fill="#f6cba6"/>
<circle cx="118" cy="66" r="22" fill="#dff1f7" fill-opacity=".55" stroke="#c8902e" stroke-width="6"/>
<path d="M136 80 L148 96" stroke="#c8902e" stroke-width="7" stroke-linecap="round"/>
<circle cx="115" cy="66" r="9" fill="#2a1d14"/><circle cx="118.5" cy="62" r="3.4" fill="#fff"/>
<path d="M104 54 Q110 50 118 52" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>
</svg>'''

DATA_REPO = 'YunkooKim/kids-study-data'  # 기록(JSON)을 저장할 공개 저장소

TBALL = ('<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="17" fill="#d4e83f" stroke="#a9ba22" stroke-width="1.5"/>'
         '<path d="M7 9 Q17 20 7 31 M33 9 Q23 20 33 31" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>')

TENNIS = '''<svg viewBox="0 0 220 210" role="img" aria-label="테니스 라켓을 든 민준이 캐릭터">
<ellipse cx="110" cy="199" rx="46" ry="5.5" fill="#000" opacity=".18"/>
<path d="M98 146 L97 186 M122 146 L123 186" stroke="#f1c6a2" stroke-width="11" stroke-linecap="round"/>
<path d="M97 178 L97 186 M123 178 L123 186" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<path d="M84 186 h20 a5 5 0 0 1 0 10 h-20 a5 5 0 0 1 0-10Z M116 186 h20 a5 5 0 0 1 0 10 h-20 a5 5 0 0 1 0-10Z" fill="#fff" stroke="#8d97a5" stroke-width="2"/>
<path d="M89 116 L131 116 L135 148 L113 148 L110 134 L107 148 L85 148Z" fill="#c4c0b6"/>
<path d="M88 66 Q110 61 132 66 L144 76 L150 88 L138 94 L132 86 L131 120 L89 120 L88 86 L82 94 L70 88 L76 76Z" fill="#2196e0"/>
<path d="M102 64 Q110 71 118 64" stroke="#1878bb" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M76 92 L71 110 L70 122" stroke="#f1c6a2" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M144 92 L152 106 L135 116" stroke="#f1c6a2" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M70 132 L67 94" stroke="#1d1d1d" stroke-width="5.5" stroke-linecap="round"/>
<path d="M67 96 L61 88 M67 96 L72 88" stroke="#14294d" stroke-width="3" stroke-linecap="round"/>
<clipPath id="tnclip"><ellipse cx="66" cy="66" rx="14" ry="21"/></clipPath>
<path clip-path="url(#tnclip)" d="M50 52H82M50 58H82M50 64H82M50 70H82M50 76H82M50 82H82M57 44V88M62 44V88M67 44V88M72 44V88M77 44V88" stroke="#e9edf2" stroke-width="1.1"/>
<ellipse cx="66" cy="66" rx="14" ry="21" fill="none" stroke="#14294d" stroke-width="4.5"/>
<circle cx="70" cy="124" r="5.5" fill="#f1c6a2"/>
<path d="M106 56 L106 66 L114 66 L114 56Z" fill="#f1c6a2"/>
<path d="M93 30 Q89 43 95 50 L97 35Z M127 30 Q131 43 125 50 L123 35Z" fill="#17110d"/>
<circle cx="93.6" cy="43" r="3.8" fill="#f1c6a2"/><circle cx="126.4" cy="43" r="3.8" fill="#f1c6a2"/>
<path d="M94 38 Q94 22 110 22 Q126 22 126 38 Q126 52 116.5 58.5 Q110 62 103.5 58.5 Q94 52 94 38Z" fill="#f1c6a2"/>
<path d="M94.5 31 L125.5 31 L125.8 37 L122.6 34.6 L120.6 39.4 L117.4 34.8 L114.2 39.4 L110.6 35 L107.4 39.4 L104.2 34.8 L100.8 39 L98 35 L94.4 37.4Z" fill="#17110d"/>
<path d="M93 31 Q93 14 110 14 Q127 14 127 31 Q110 27 93 31Z" fill="#fff" stroke="#d6dbe2" stroke-width="1.2"/>
<path d="M93.5 31 Q110 25.5 126.5 31 Q119 35.6 110 35 Q101 35.6 93.5 31Z" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.2"/>
<circle cx="110" cy="14.6" r="1.6" fill="#d6dbe2"/>
<path d="M99.6 41.2 Q103.4 39.6 107 40.8 M113 40.8 Q116.6 39.6 120.4 41.2" stroke="#17110d" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<ellipse cx="103.4" cy="45.4" rx="3.7" ry="3.7" fill="#fff"/><circle cx="103.7" cy="45.9" r="2.8" fill="#5a3420"/><circle cx="103.7" cy="46.1" r="1.4" fill="#120a06"/><circle cx="102.6" cy="44.7" r="0.95" fill="#fff"/>
<ellipse cx="116.6" cy="45.4" rx="3.7" ry="3.7" fill="#fff"/><circle cx="116.3" cy="45.9" r="2.8" fill="#5a3420"/><circle cx="116.3" cy="46.1" r="1.4" fill="#120a06"/><circle cx="115.2" cy="44.7" r="0.95" fill="#fff"/>
<path d="M99.4 43.8 Q103.4 40.6 107.4 43.6 M112.6 43.6 Q116.6 40.6 120.6 43.8" stroke="#17110d" stroke-width="1.9" fill="none" stroke-linecap="round"/>
<path d="M110.6 49 Q112 50.6 109.8 51.2" stroke="#c98d68" stroke-width="1.3" fill="none" stroke-linecap="round"/>
<path d="M105.4 53.4 Q110 57.6 114.6 53.4 Q110 55 105.4 53.4Z" fill="#fff" stroke="#7a2e22" stroke-width="1.4" stroke-linejoin="round"/>
<circle cx="100" cy="50.4" r="2.4" fill="#f2949a" opacity=".35"/><circle cx="120" cy="50.4" r="2.4" fill="#f2949a" opacity=".35"/>
<g transform="translate(150 150) scale(.42)"><circle cx="20" cy="20" r="17" fill="#d4e83f" stroke="#a9ba22" stroke-width="2"/><path d="M7 9 Q17 20 7 31 M33 9 Q23 20 33 31" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>
</svg>'''

COURT_ART = '''<svg class="heroart" viewBox="0 0 1200 420" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">
<defs>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="#05080d" stop-opacity=".55"/><stop offset=".62" stop-color="#05080d" stop-opacity=".18"/><stop offset="1" stop-color="#05080d" stop-opacity="0"/></linearGradient>
<g id="srv" fill="#0b0f16" stroke="#0b0f16" stroke-linecap="round" stroke-linejoin="round">
<path d="M-12 0 L-5 -58 M5 -58 L14 0" stroke-width="10" fill="none"/>
<rect x="-13" y="-112" width="26" height="58" rx="9" stroke="none"/>
<circle cx="1" cy="-124" r="10.5" stroke="none"/>
<path d="M8 -106 L16 -148 L19 -176" stroke-width="6.5" fill="none"/>
<path d="M-8 -106 L-27 -122 L-33 -146" stroke-width="6.5" fill="none"/>
<path d="M-33 -146 L-37 -164" stroke-width="4"/>
<ellipse cx="-39" cy="-182" rx="9" ry="13" fill="none" stroke-width="3"/>
</g>
</defs>
<rect width="1200" height="420" fill="#2f5c3c"/>
<g transform="rotate(-22 860 210)">
<rect x="600" y="-160" width="820" height="620" fill="#3d4f8f"/>
<path d="M640 -160 V460 M720 -160 V460 M600 150 H1420 M720 150 H1420" stroke="#f4f6fa" stroke-width="6" fill="none"/>
</g>
<g transform="rotate(34 600 210)" fill="#03060b" opacity=".5" filter="url(#soft)">
<rect x="-260" y="-400" width="300" height="1300"/><rect x="160" y="-400" width="150" height="1300"/>
<rect x="430" y="-400" width="230" height="1300"/><rect x="800" y="-400" width="120" height="1300"/><rect x="1040" y="-400" width="260" height="1300"/>
</g>
<use href="#srv" transform="matrix(.95 0 1.05 -.42 952 336)" opacity=".55"/>
<use href="#srv" transform="translate(952 336) scale(.95)"/>
<circle cx="972" cy="116" r="5" fill="#d4e83f"/>
<rect width="1200" height="420" fill="url(#fadeL)"/>
</svg>'''

KIDS = [
  dict(file='minjun.html', id='minjun', name='김민준', title='민준이 학습 체크리스트', h1='민준이의 테니스 공부',
       intro='할 일을 하나 할 때마다 테니스공 하나! 다 모으면 게임 셋, ‘참 잘했어요’ 도장을 받아요.',
       calnote='테니스공이 있는 날은 할 일을 다 한 날이에요.', hubColor='#2b3f73', art=COURT_ART, app='민준 공부', kind='icons', unit='테니스공', doneCap='게임 셋!', icon=TBALL, char=TENNIS,
       say=['서브 준비! 오늘도 시작!', '{n}포인트 땄다! {left}포인트만 더!', '게임 셋! 오늘 숙제 끝!'],
       vars='--bg:light-dark(#eef1f8,#11161f);--hero:#2b3f73;--heroInk:#ffffff;--heroDeco:linear-gradient(#fff 0 4px,#2f5c3c 4px);--acc:#3d4f8f;--part:light-dark(#dfe4f3,#232b40);--full:light-dark(#b3bfe4,#3a4a7c);',
       search='초등학생 한 아이의 매일 학습 체크리스트. 테니스 라켓을 든 캐릭터가 함께하며 할 일을 하나 할 때마다 테니스공이 하나씩 채워지고, 모두 마치면 게임 셋과 함께 ‘참 잘했어요’ 도장이 찍힌다. 할 일은 자유롭게 추가·수정하고, 오늘의 공부 달성률·달력·JSON 백업을 제공한다. 숙제 체크표, 스티커판, 습관 트래커와 비슷하다.'),
  dict(file='junhyung.html', id='junhyung', name='김준형', title='준형이 학습 체크리스트', h1='준형이의 골인 공부',
       intro='할 일 하나마다 공이 골대로 한 칸! 골인하면 ‘참 잘했어요’ 도장을 받아요.',
       calnote='축구공이 있는 날은 할 일을 다 한 날이에요.', hubColor='#2f9a50', app='준형 공부', kind='ball', icon=BALL, char=KICKER,
       say=['킥오프! 오늘도 출발!', '드리블 {n}번 성공! {left}칸만 더!', '골~인! 오늘 할 일 끝!'],
       vars='--bg:light-dark(#eef7ee,#141c16);--hero:#2f9a50;--heroInk:#ffffff;--heroDeco:repeating-linear-gradient(90deg,#27884a 0 40px,#2f9a50 40px 80px);--acc:#1f5fd6;--part:light-dark(#d4edd9,#22402b);--full:light-dark(#8fd3a2,#2f6844);',
       search='초등학생 한 아이의 매일 학습 체크리스트. 축구 캐릭터가 함께하며 할 일을 하나 할 때마다 축구공이 골대로 한 칸씩 움직이고, 모두 마치면 ‘참 잘했어요’ 도장이 찍힌다. 할 일은 자유롭게 추가·수정하고, 오늘의 공부 달성률·달력·JSON 백업을 제공한다. 숙제 체크표, 스티커판, 습관 트래커와 비슷하다.'),
]


import subprocess
(here / 'icons').mkdir(exist_ok=True)

def nest(svg, x, y, w, h):
    # 캐릭터 SVG를 아이콘 안에 배치
    return svg.replace('<svg viewBox="0 0 220 210"', f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 220 210"', 1)

def make_icon(name, body, bg, mbody):
    # body: 일반 아이콘(아이폰·안드로이드), mbody: 안드로이드 maskable(원·물방울 모양으로 잘려도 보이게 가운데 80% 안에)
    for suffix, b, sizes in (('', body, (180, 192, 512)), ('-maskable', mbody, (512,))):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" fill="{bg}"/>{b}</svg>'
        src = here / 'icons' / f'{name}{suffix}.svg'
        src.write_text(svg, encoding='utf-8')
        for size in sizes:
            subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), str(src), '-o', str(here / 'icons' / f'{name}{suffix}-{size}.png')], check=True)

def app_head(name, title, color, start):
    (here / f'{name}.webmanifest').write_text(json.dumps({
        'name': title, 'short_name': title, 'start_url': f'./{start}', 'scope': './', 'display': 'standalone',
        'background_color': color, 'theme_color': color,
        'icons': [{'src': f'icons/{name}-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
                  {'src': f'icons/{name}-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': f'icons/{name}-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, ensure_ascii=False, indent=1), encoding='utf-8')
    return (f'<link rel="apple-touch-icon" href="icons/{name}-180.png">\n<link rel="icon" type="image/png" href="icons/{name}-180.png">\n'
            f'<link rel="manifest" href="{name}.webmanifest">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
            f'<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="{title}">\n'
            f'<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<meta name="theme-color" content="{color}">')

for k in KIDS:
    cfg = dict(id=k['id'], name=k['name'], kind=k['kind'], unit=k.get('unit',''), doneCap=k.get('doneCap',''), icon=k['icon'], say=k['say'], repo=DATA_REPO)
    make_icon(k['id'], nest(k['char'], 36, 60, 440, 420), k['hubColor'], nest(k['char'], 106, 116, 300, 286))
    out = (tpl.replace('__APPHEAD__', app_head(k['id'], k['app'], k['hubColor'], k['file'])).replace('__TITLE__', k['title']).replace('__SEARCH__', k['search']).replace('__VARS__', k['vars'])
              .replace('__CHAR__', k['char']).replace('__H1__', k['h1']).replace('__INTRO__', k['intro'])
              .replace('__CALNOTE__', k['calnote']).replace('__HEROART__', k.get('art','')).replace('__REPO__', DATA_REPO)
              .replace('__CFG__', json.dumps(cfg, ensure_ascii=False).replace('<', '\\u003c')))
    assert '__' not in out.replace('__proto__', ''), k['file']
    (here / k['file']).write_text(out, encoding='utf-8')
    print('wrote', k['file'])

# 첫 화면: 아이 선택
make_icon('home', f'<rect x="256" width="256" height="512" fill="{KIDS[1]["hubColor"]}"/>' + nest(KIDS[0]['char'], -10, 140, 270, 258) + nest(KIDS[1]['char'], 250, 140, 270, 258), KIDS[0]['hubColor'],
          f'<rect x="256" width="256" height="512" fill="{KIDS[1]["hubColor"]}"/>' + nest(KIDS[0]['char'], 84, 180, 168, 160) + nest(KIDS[1]['char'], 260, 180, 168, 160))
hubhead = app_head('home', '아이들 공부', '#fff8e8', 'index.html')
cards = ''.join(f'<a class="kid" href="{k["file"]}" style="--c:{k["hubColor"]}"><div class="pic">{k["char"]}</div><b>{k["h1"]}</b><span>{k["name"]} 체크리스트 열기 →</span></a>' for k in KIDS)
hub = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>우리 아이 학습 체크리스트</title>
<meta name="description" content="민준이와 준형이의 매일 학습 체크리스트">
{hubhead}
<link href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff8e8,#1a1814);--ink:light-dark(#2b2410,#f3eedd)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Gowun Dodum",sans-serif;min-height:100vh;display:grid;place-items:center;padding:24px 16px}}
h1{{font-family:Jua,sans-serif;font-weight:400;font-size:clamp(30px,6vw,46px);line-height:1.1;margin:0 0 6px;text-align:center}}
p{{text-align:center;margin:0 0 24px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:16px;max-width:760px;width:100%}}
.kid{{display:grid;justify-items:center;gap:6px;padding:20px;border-radius:24px;background:var(--c);color:#fff;text-decoration:none;transition:transform .2s}}
.kid:hover,.kid:focus-visible{{transform:translateY(-4px)}}.kid:focus-visible{{outline:4px solid var(--ink);outline-offset:3px}}
.pic{{width:min(220px,70%)}}.pic svg{{width:100%;height:auto;display:block}}
.kid b{{font-family:Jua,sans-serif;font-weight:400;font-size:26px}}.kid span{{opacity:.9}}
@media(prefers-reduced-motion:reduce){{.kid{{transition:none}}}}
</style></head><body><main>
<h1>우리 아이 학습 체크리스트</h1><p>이름을 눌러 오늘의 공부를 체크해요.</p>
<div class="grid">{cards}</div></main></body></html>
"""
(here / 'index.html').write_text(hub, encoding='utf-8')
print('wrote index.html')
