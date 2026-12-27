# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""The client page and the files of the client belong together (27 Dec 2026: the page showed old checksums).
usage: client_page.py CLIENT_REPO   writes version, checksums and sizes into tools/next/client.html. --check only looks."""
import sys, re, json, hashlib, os
H = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1] + '/download/'; Q = H + '/next/client.html'; h = o = open(Q, encoding='utf-8').read(); v = json.load(open(H + '/../public/client.json', encoding='utf-8'))
for f in ('Ronin_Client_Setup.exe', 'Ronin_Client-x86_64.AppImage', 'ronin-client_amd64.deb'):
    s = hashlib.sha256(open(D + f, 'rb').read()).hexdigest(); h, n = re.subn(r'(' + re.escape(f) + r'</dt><dd>)[0-9a-f]{64}', lambda m: m[1] + s, h); assert n == 1, f
h = re.sub(r'Version \d+\.\d+\.\d+', 'Version ' + v['version'], h); mb = lambda f: os.path.getsize(D + f) / 1048576
h = re.sub(r'(<dt>)[\d.]+ MB(</dt><dd>to download)', lambda m: m[1] + '%.0f MB' % mb('Ronin_Client-x86_64.AppImage') + m[2], h); h = re.sub(r'\d\.\d MB(\. The program is new)', lambda m: '%.1f MB' % mb('Ronin_Client_Setup.exe') + m[1], h)
assert v['windows']['sha256'] in h and v['linux']['sha256'] in h, 'client.json and the page do not agree'
if '--check' in sys.argv: sys.exit('the client page is old: run tools/client_page.py' if h != o else print('client page = files: OK'))
open(Q, 'w', encoding='utf-8').write(h); print('client page:', v['version'])
