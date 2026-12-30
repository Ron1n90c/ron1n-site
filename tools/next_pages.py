# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""5.7: the new start page, Ronin Client, Your reports, About and the legal pages. Source: ronin-source/x/home_next (build.py), copied to tools/next/ by
python3 tools/next_pages.py PATH_TO_home_next. Here they get real addresses, the head for search engines and the language button."""
import os, re, sys, html, json, shutil
import next_look as NL
H = os.path.dirname(os.path.abspath(__file__)); PUB = os.path.join(H, '..', 'public'); N = H + '/next'
HEAD = {'index.html': ('Ronin - GSE SUITE · Free WoW GSE Macros', 'Free GSE macros for World of Warcraft: Tank, DPS and Heal for Retail (Midnight) and WoW: Forever. One key, every class, tested and explained.'),
 'client.html': ('Ronin Client · Help us build better macros', 'The free Ronin Client for Windows and Linux. You play, you close WoW, and your real fights show us what to repair.'),
 'reports.html': ('Your reports · Ronin', 'What happens with the reports and combat logs players send to Ronin.'),
 'about.html': ('About Ron1n · The creator of Ronin GSE Macros', 'Who makes Ronin, why it is free, and how AI helps to build it.'),
 'support.html': ('Support Ronin · Free WoW GSE Macros', 'Ronin is free and stays free. What your support does, and how to help without paying anything.'),
 'terms.html': ('Terms · Ronin', 'The terms of ron1n.cc, the Ronin add-on and the Ronin Client.'), 'privacy.html': ('Privacy · Ronin', 'What ron1n.cc keeps, and what it never keeps.'),
 'cookies.html': ('Cookies · Ronin', 'Which cookies ron1n.cc uses, and which it never uses.'), 'copyright.html': ('Copyright and license · Ronin', 'Copyright and license of Ronin - GSE SUITE: free to play, not free to copy, resell or publish under another name.')}
CSS = '''<style>.lgb{top:15px!important;right:clamp(16px,4vw,48px)!important;z-index:21!important}.lgb>button{border-radius:999px!important;border-color:rgba(240,187,92,.32)!important;background:rgba(8,12,26,.7)!important}body:has(.lgb) .top .rt{padding-right:92px}@media(max-width:1180px){.lgb{right:calc(clamp(16px,4vw,48px) + 56px)!important}body:has(.lgb) .top .rt{padding-right:0}body:has(.lgb) .top .rt .gold{margin-right:88px}}@media(max-width:520px){.top .rt .gold{display:none}}</style>'''
HEAL2 = re.compile(r'RoninHeal_\w+_AoE$')      # the same macro as Heal under its old name: not counted twice
def counts():
    """29 Dec 2026 (Ron1n: the numbers are always what we really have): macros of the add-on, for each class. Never by hand"""
    C = {}
    for g in json.load(open(H + '/macros.json', encoding='utf-8'))['groups']: C.setdefault(g['class'], set()).update(q['key'] for q in g['seqs'] if not HEAL2.match(q['key']))
    return {k: len(v) for k, v in C.items()}
def numbers(p, s):
    C = counts()
    if p == 'index.html':
        s, n = re.subn(r'(<b>([A-Z][A-Za-z ]+)</b><span>)\d+( macros</span>)', lambda m: m[1] + str(C[m[2]]) + m[3], s)
        if n != len(C): raise SystemExit('start page: %d class cards, the add-on has %d classes' % (n, len(C)))
    if p == 'support.html':
        th = json.load(open(H + '/thanks.json', encoding='utf-8')); nm = th['legend'] + th['champion']
        s = s.replace('@SEQ@', str(sum(C.values()))).replace('@THANKS@', ''.join('<li translate="no">%s</li>' % html.escape(x) for x in nm) or '<li>The first name could be yours</li>')
    return s
def page(p):
    t, d = HEAD[p]; u = 'https://ron1n.cc/' + ('' if p == 'index.html' else p); s = numbers(p, open(f'{N}/{p}', encoding='utf-8').read()); e = html.escape
    s = re.sub(r'<title>.*?</title>', '', s, count=1, flags=re.S); s = re.sub(r'<meta name="(?:description|robots|theme-color)"[^>]*>|<link rel="(?:icon|canonical)"[^>]*>', '', s)
    s = re.sub(r'<html[^>]*>', lambda m: '<html lang="en"' + (' class="js"' if 'class="js"' in m.group() else '') + '>', s, count=1)
    head = (f'<title>{e(t)}</title>\n<meta name="description" content="{e(d)}">\n<link rel="canonical" href="{u}"><meta name="robots" content="index,follow">\n<link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">'
            f'\n<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:type" content="website">\n<meta property="og:url" content="{u}"><meta property="og:site_name" content="Ronin - GSE SUITE"><meta property="og:image" content="https://ron1n.cc/assets/og.png">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://ron1n.cc/assets/og.png"><meta name="theme-color" content="#05070f"><meta name="author" content="Ron1n90c (Ron1n)"><meta name="copyright" content="(c) 2026 Ron1n90c (Ron1n). All rights reserved." data-p="RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A">')
    s = s.replace('</head>', head + CSS.replace('</style>', NL.MU_CSS + '</style>') + '</head>', 1)
    s = s.replace('assets/Poppins', '/assets/fonts/Poppins').replace('//assets', '/assets')
    s = re.sub(r'((?:src|href|poster)=")assets/', r'\1/assets/', s); s = re.sub(r"(['\"`(])assets/", r'\1/assets/', s)
    s = re.sub(r'/assets/([a-z-]+)-s\.webp', r'/assets/scenes/\1-s.webp', s)
    s = re.sub(r'href="(?:index\.html)?(#[\w-]+)"', lambda m: 'href="' + (m.group(1) if p == 'index.html' or 'index.html' not in m.group() else '/' + m.group(1)) + '"', s); s = s.replace('href="index.html"', 'href="/"')
    s = re.sub(r'href="([a-z-]+\.html)', r'href="/\1', s); s = s.replace('https://ron1n.cc/class/', '/class/'); s = re.sub(r'href="https://ron1n\.cc/([a-z-]*\.?[a-z]*)', r'href="/\1', s)
    s = s.replace(f'<link rel="canonical" href="/{"" if p == "index.html" else p}"', f'<link rel="canonical" href="{u}"')
    s = s.replace('<div class="rt">', '<div class="rt">' + NL.MU, 1).replace('</body>', '<script src="/assets/music.js?v=2" defer></script></body>', 1)      # music: one button and one script for every page (next_look.py)
    s = s.replace('>What we fixed</a>', '>What we fixed</a><a href="/review.html">Reviews</a>', 1)
    return s
def all_pages(): return {p: page(p) for p in HEAD}
if __name__ == '__main__':
    S = sys.argv[1]; os.makedirs(N, exist_ok=True)
    for p in HEAD: shutil.copy(f'{S}/{p}', N)
    for f in sorted(os.listdir(S + '/assets')):
        if f.startswith(('client-', 'ronin-client')): shutil.copy(f'{S}/assets/{f}', PUB + '/assets/')
    print(len(HEAD), 'pages copied')
