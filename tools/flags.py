# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""The round flags of the language menu, own drawings with the gold ring of the Ronin logo (27 Dec 2026) -> public/assets/flags/<code>.svg"""
import math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'assets', 'flags')
R = lambda x, y, w, h, c: f'<path fill="{c}" d="M{x} {y}h{w}v{h}h-{w}z"/>'
V = lambda *c: ''.join(R(4 + i * 40 / 3, 4, 13.4, 40, k) for i, k in enumerate(c)); H = lambda *c: ''.join(R(4, 4 + i * 40 / 3, 40, 13.4, k) for i, k in enumerate(c))
def star(x, y, r, a=0, c='#ffde00'):
    p = [(x + (r if i % 2 == 0 else r * .382) * math.sin(math.radians(a + i * 36)), y - (r if i % 2 == 0 else r * .382) * math.cos(math.radians(a + i * 36))) for i in range(10)]
    return f'<path fill="{c}" d="M' + 'L'.join('%.2f %.2f' % q for q in p) + 'z"/>'
def bars(x, y, a, k):   # three bars of the Korean flag, k = which ones are broken
    s = ''
    for i, b in enumerate(k):
        yy = -2.6 + i * 2.6; s += f'<path d="M-4 {yy:.1f}h' + ('3.5m1 0h3.5' if b else '8') + '"/>'
    return f'<g transform="translate({x} {y}) rotate({a})" stroke="#111" stroke-width="1.6">{s}</g>'
F = {
 'en': R(4, 4, 40, 40, '#012169') + '<path d="M4 4l40 40M44 4L4 44" stroke="#fff" stroke-width="8"/><path d="M4 4l40 40M44 4L4 44" stroke="#c8102e" stroke-width="3"/><path d="M24 4v40M4 24h40" stroke="#fff" stroke-width="12"/><path d="M24 4v40M4 24h40" stroke="#c8102e" stroke-width="7"/>',
 'de': H('#111', '#d00', '#ffce00'), 'fr': V('#0a2a8c', '#fff', '#e1000f'), 'es': R(4, 4, 40, 40, '#c60b1e') + R(4, 14, 40, 20, '#ffc400'), 'it': V('#009246', '#fff', '#ce2b37'),
 'pt': R(4, 4, 40, 40, '#009b3a') + '<path fill="#fedf00" d="M24 8.500L41.500 24 24 39.500 6.500 24z"/><circle cx="24" cy="24" r="7.600" fill="#002776"/><path d="M16.900 22.300c5-.9 10.300.7 14 4.600" fill="none" stroke="#fff" stroke-width="1.700"/>',
 'ro': V('#002b7f', '#fcd116', '#ce1126'), 'ru': H('#fff', '#0039a6', '#d52b1e'),
 'zh': R(4, 4, 40, 40, '#de2910') + star(18, 21, 7.5) + star(29, 12.5, 2.6, 23) + star(33, 17.5, 2.6, 46) + star(33, 24, 2.6, 0) + star(29, 29.5, 2.6, 20),
 'ko': R(4, 4, 40, 40, '#fff') + '<g transform="rotate(33 24 24)"><path fill="#cd2e3a" d="M15 24a9 9 0 0 1 18 0z"/><path fill="#0047a0" d="M15 24a9 9 0 0 0 18 0z"/><circle cx="19.500" cy="24" r="4.500" fill="#cd2e3a"/><circle cx="28.500" cy="24" r="4.500" fill="#0047a0"/></g>' + bars(11.6, 14.6, -56, (0, 0, 0)) + bars(36.4, 14.6, 56, (1, 0, 1)) + bars(11.6, 33.4, 56, (0, 1, 0)) + bars(36.4, 33.4, -56, (1, 1, 1))}
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k, s in F.items():
        open(f'{OUT}/{k}.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><defs><clipPath id="c"><circle cx="24" cy="24" r="20"/></clipPath><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe3a0"/><stop offset="1" stop-color="#c98a2b"/></linearGradient></defs><g clip-path="url(#c)">' + s + '</g><circle cx="24" cy="24" r="21" fill="none" stroke="url(#g)" stroke-width="2.600"/></svg>')
    print(len(F), 'flags')
