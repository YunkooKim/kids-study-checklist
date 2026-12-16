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

TENNIS = '''<svg viewBox="0 0 220 210" role="img" aria-label="원핸드 백핸드를 치는 민준이 테니스 캐릭터">
<g transform="translate(-6 16)">
<ellipse cx="104" cy="182" rx="56" ry="6" fill="#000" opacity=".18"/>
<path d="M188 24 L222 24 M192 32 L226 32 M190 40 L218 40" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>
<circle cx="182" cy="32" r="7" fill="#d4e83f"/><path d="M177 27 Q183 32 177 37" stroke="#fff" stroke-width="1.6" fill="none"/>
<path d="M98 104 L84 142 L68 170" stroke="#e2b08c" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M108 104 L130 136 L144 168" stroke="#f1c6a2" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M68 166 L70 172 M144 164 L145 170" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<path d="M56 176 Q62 168 76 172 L74 180 Q62 182 56 176Z" fill="#fff" stroke="#8d97a5" stroke-width="2"/>
<path d="M138 172 Q150 166 162 176 Q150 182 138 180Z" fill="#fff" stroke="#8d97a5" stroke-width="2"/>
<path d="M92 98 L116 96 L130 132 L114 136 L104 116 L96 138 L78 132Z" fill="#c4c0b6"/>
<path d="M92 56 L120 58 L116 100 L92 102Z" fill="#2196e0"/>
<path d="M100 57 Q106 62 112 58" stroke="#1878bb" stroke-width="2.5" fill="none"/>
<path d="M96 60 L72 68 L46 70" stroke="#e2b08c" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M96 59 L84 64" stroke="#2196e0" stroke-width="13" stroke-linecap="round"/>
<path d="M116 60 L140 46 L158 30" stroke="#f1c6a2" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M116 60 L128 53" stroke="#2196e0" stroke-width="13" stroke-linecap="round"/>
<path d="M158 30 L166 18" stroke="#1d1d1d" stroke-width="5.5" stroke-linecap="round"/>
<g transform="rotate(38 174 2)"><clipPath id="tnclip"><ellipse cx="174" cy="2" rx="10" ry="15"/></clipPath>
<path clip-path="url(#tnclip)" d="M162 -6H186M162 0H186M162 6H186M162 12H186M168 -14V18M174 -14V18M180 -14V18" stroke="#e9edf2" stroke-width="1.1"/>
<ellipse cx="174" cy="2" rx="10" ry="15" fill="none" stroke="#14294d" stroke-width="4"/></g>
<path d="M102 46 L104 58" stroke="#f1c6a2" stroke-width="9" stroke-linecap="round"/>
<path d="M92 25 Q87 37 93 46 Q96 39 97 31Z" fill="#17110d"/>
<circle cx="93.6" cy="38" r="3.8" fill="#f1c6a2"/><path d="M93 36 Q91.4 38 93 40" stroke="#d39b78" stroke-width="1.2" fill="none"/>
<path d="M92 30 Q92 18 106 18 Q121 18 121.5 31 Q121.5 44 112 50.5 Q107 53 102 49.5 Q92.5 43 92 30Z" fill="#f1c6a2"/>
<path d="M93 25 L121 24 L121.6 30 L118.5 28 L117 32.5 L114 28 L111.5 32 L108.6 27.8 L105.4 31.6 L102.6 27.8 L99.4 31 L97.6 27.6 L94.8 30.6Z" fill="#17110d"/>
<path d="M91 27 Q91 13 106 13 Q120 13 121 26 Q106 23 91 27Z" fill="#fff" stroke="#d6dbe2" stroke-width="1.2"/>
<path d="M116 24 Q130 22 136 27 Q127 30 117 28Z" fill="#f6f7f9" stroke="#cfd5dd" stroke-width="1.2"/>
<circle cx="106" cy="13.6" r="1.6" fill="#d6dbe2"/>
<path d="M98.6 33.4 Q102 32 105.4 33 M110.4 33 Q114.6 31.6 118.6 33.4" stroke="#17110d" stroke-width="1.7" fill="none" stroke-linecap="round"/>
<ellipse cx="102" cy="38.2" rx="3.6" ry="3.5" fill="#fff"/>
<circle cx="102.7" cy="38.6" r="2.6" fill="#5a3420"/><circle cx="102.7" cy="38.8" r="1.3" fill="#120a06"/><circle cx="101.8" cy="37.5" r="0.9" fill="#fff"/>
<path d="M98 36.4 Q102 33.6 106 36.2" stroke="#17110d" stroke-width="1.9" fill="none" stroke-linecap="round"/>
<ellipse cx="114.2" cy="38.2" rx="4" ry="3.9" fill="#fff"/>
<circle cx="115" cy="38.6" r="2.9" fill="#5a3420"/><circle cx="115" cy="38.8" r="1.45" fill="#120a06"/><circle cx="113.9" cy="37.4" r="1" fill="#fff"/>
<path d="M109.8 36.2 Q114.2 33.2 118.8 36.4" stroke="#17110d" stroke-width="1.9" fill="none" stroke-linecap="round"/>
<path d="M116 41.6 Q117.6 43.2 115.4 43.8" stroke="#c98d68" stroke-width="1.3" fill="none" stroke-linecap="round"/>
<path d="M106.4 46.2 Q111 49.8 115.6 46 Q111 47.4 106.4 46.2Z" fill="#fff" stroke="#7a2e22" stroke-width="1.4" stroke-linejoin="round"/>
<circle cx="100.6" cy="42.6" r="2.4" fill="#f2949a" opacity=".35"/><circle cx="119" cy="42.2" r="2.1" fill="#f2949a" opacity=".35"/>
</g>
</svg>'''

KIDS = [
  dict(file='minjun.html', id='minjun', name='김민준', title='민준이 학습 체크리스트', h1='민준이의 테니스 공부',
       intro='할 일을 하나 할 때마다 테니스공 하나! 다 모으면 게임 셋, ‘참 잘했어요’ 도장을 받아요.',
       calnote='테니스공이 있는 날은 할 일을 다 한 날이에요.', hubColor='#c4572f', app='민준 공부', kind='icons', unit='테니스공', doneCap='게임 셋!', icon=TBALL, char=TENNIS,
       say=['서브 준비! 오늘도 시작!', '{n}포인트 땄다! {left}포인트만 더!', '게임 셋! 오늘 숙제 끝!'],
       vars='--bg:light-dark(#fbf1ec,#1f1612);--hero:#c4572f;--heroInk:#ffffff;--heroDeco:linear-gradient(#fff 0 4px,#a94824 4px);--acc:#b24e2a;--part:light-dark(#f6dccf,#3e2a22);--full:light-dark(#ecb59a,#6e3f2a);',
       search='초등학생 한 아이의 매일 학습 체크리스트. 원핸드 백핸드를 치는 테니스 선수 캐릭터가 함께하며 할 일을 하나 할 때마다 테니스공이 하나씩 채워지고, 모두 마치면 게임 셋과 함께 ‘참 잘했어요’ 도장이 찍힌다. 할 일은 자유롭게 추가·수정하고, 오늘의 공부 달성률·달력·JSON 백업을 제공한다. 숙제 체크표, 스티커판, 습관 트래커와 비슷하다.'),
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
              .replace('__CALNOTE__', k['calnote']).replace('__REPO__', DATA_REPO)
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
