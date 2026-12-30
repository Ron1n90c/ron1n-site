# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""5.5 (23 Dec 2026): one page per class: painted scene, your keys, what the macro plays, the talents with their tree, tips.
Used by gen_classes.py (G = its globals)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
TAL = json.load(open(os.path.join(HERE, 'talents.json'))) if os.path.exists(os.path.join(HERE, 'talents.json')) else {}
GUIDE = json.load(open(os.path.join(HERE, 'class_guide.json')))   # how it plays: the same words as the Class Guide in /ronin (knowledge/class_guide.py, brought here by site_sync)
ORDER = {'Tank': 0, 'DPS': 1, 'Heal': 2, 'PvP': 3}
CSS = '''<style>
@font-face{font-family:Marcellus;src:url(/assets/fonts/Marcellus.woff2) format("woff2");font-display:swap}
.big1,.sec h2,.sec h3{font-family:Poppins,system-ui,sans-serif;font-weight:400;letter-spacing:0}
.scene{position:relative;overflow:hidden;isolation:isolate;min-height:620px;display:flex;align-items:flex-end}
.scene .pic{position:absolute;inset:0 0 0 auto;width:min(1050px,74vw);z-index:-2;-webkit-mask:linear-gradient(90deg,transparent,#000 46%);mask:linear-gradient(90deg,transparent,#000 46%)}
.scene .pic img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;display:block;transform:scale(1.06) translate(var(--px,0),var(--py,0));transition:transform .5s cubic-bezier(.2,.7,.3,1);animation:sc 1.2s ease-out backwards}
@keyframes sc{from{opacity:0}}
.scene::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,var(--bg),transparent 34%),linear-gradient(180deg,rgba(7,11,24,.55),transparent 22%)}
.scene canvas{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.scene .in{padding:120px 0 54px;max-width:560px}
.kick{color:var(--c);font-weight:600;font-size:1.08rem;margin:0}.big1{font-size:clamp(3.2rem,8vw,5.6rem);line-height:1.02;margin:.02em 0 .18em;color:#fff;text-shadow:0 2px 30px rgba(7,11,24,.7)}
.scene .lede{color:#dbe4f7;margin:0 0 26px;text-shadow:0 1px 12px #070b18}
.seg{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.seg button{min-height:46px;padding:0 18px;border-radius:12px;border:1px solid color-mix(in srgb,var(--c) 42%,#33406a);background:rgba(9,14,32,.82);color:#fff;font:600 .96rem Poppins,sans-serif;cursor:pointer;transition:transform .18s,box-shadow .25s,background .25s,color .25s}
.seg button:hover{transform:translateY(-2px);box-shadow:0 8px 28px -8px var(--c),inset 0 0 0 1px var(--c)}
.seg button[aria-pressed=true]{background:var(--c);color:#080c18;border-color:transparent;box-shadow:0 0 30px -4px var(--c)}
.seg button small{font-weight:500;opacity:.8;margin-left:6px}
:is(.seg button,.cc,.nd,.cpy,.kcap,.flt button):focus-visible{outline:2px solid #fff;outline-offset:3px}
.sec{padding:26px 0 10px}.sec>.top{display:flex;flex-wrap:wrap;gap:4px 18px;align-items:baseline;margin-bottom:20px}.sec h2{font-size:clamp(2rem,4.6vw,2.9rem);margin:0;color:#fff}.sec .chk{color:var(--mute)}
.sec h3{font-size:1.55rem;margin:0 0 14px;color:#fff}
.two{display:grid;grid-template-columns:1.05fr 1fr;gap:44px;align-items:start;margin-bottom:46px}@media (max-width:860px){.two{grid-template-columns:1fr;gap:34px}}
.kr{display:flex;align-items:center;gap:16px;padding:11px 0}.kcap{flex:0 0 auto;min-width:76px;text-align:center;font-weight:700;color:#fff;padding:12px 14px 14px;border-radius:12px;background:linear-gradient(180deg,#26335e,#121a37);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -4px 0 rgba(0,0,0,.35),0 5px 0 #0a1024,0 10px 24px rgba(0,0,0,.4);transition:transform .12s,box-shadow .12s,background .2s}
.kr:hover .kcap{transform:translateY(4px);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),0 1px 0 #0a1024,0 0 28px -2px var(--c);background:linear-gradient(180deg,color-mix(in srgb,var(--c) 55%,#26335e),#121a37)}
.kr b{display:block;color:#fff}.kr span{color:var(--mute)}
.mac{padding:14px 0;border-top:1px solid var(--line)}.mac:first-of-type{border-top:0;padding-top:0}.mac b{color:#fff;font-size:1.05rem}.mac code{display:block;margin:2px 0;overflow-wrap:anywhere}.mac small{color:var(--mute)}
.plays{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 44px;padding:0;list-style:none}.plays li{padding:8px 14px;border-radius:999px;background:color-mix(in srgb,var(--c) 13%,#0f1730);color:#eaf0fb;transition:background .2s,transform .2s}.plays li:hover{background:color-mix(in srgb,var(--c) 38%,#0f1730);transform:translateY(-2px)}
.tal{margin:0 0 46px}.tal .bar2{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin:18px 0 8px}
.cpy{min-height:54px;padding:0 28px;border-radius:14px;border:0;background:linear-gradient(135deg,#ffd27e,#f0bb5c 55%,#e0a23c);color:#14100a;font:700 1.05rem Poppins,sans-serif;cursor:pointer;box-shadow:0 0 28px rgba(240,187,92,.35);transition:transform .15s,box-shadow .25s}.cpy:hover{transform:translateY(-2px);box-shadow:0 0 48px rgba(240,187,92,.6)}
.tsay{position:sticky;top:12px;z-index:5;margin:14px 0 26px;padding:12px 18px;border-radius:12px;background:rgba(15,23,48,.94);display:flex;flex-wrap:wrap;gap:2px 18px;justify-content:space-between}.tsay b{color:#fff}.tsay span{color:var(--mute)}
.trees{display:grid;gap:40px 28px;align-items:start;padding:0 12px;overflow-x:clip}.trees h4{font:400 1.5rem Poppins,system-ui,sans-serif;text-align:center;margin:0 0 16px;color:#fff}
@media (min-width:700px){.trees{grid-template-columns:1fr 1fr}.th{grid-column:1/-1;order:-1}}@media (min-width:1300px){.trees{grid-template-columns:7fr 3.2fr 7fr;gap:40px 18px}.th{grid-column:auto;order:0}}
.tv{position:relative;margin:0 auto;max-width:100%}.tv svg{position:absolute;inset:0;width:100%;height:100%}
.nd{position:absolute;transform:translate(-50%,-50%);aspect-ratio:1;padding:0;border:0;border-radius:28%;cursor:pointer;background:#0c1226 center/118%;color:#6b7aa6;font:700 .68rem Poppins,sans-serif;box-shadow:0 0 0 2px #2b3658;transition:transform .16s,box-shadow .16s,filter .2s}
.nd.ch{clip-path:none;border-radius:50%}.nd.o{color:#0b1020;background-color:var(--c);background-image:linear-gradient(145deg,rgba(255,255,255,.38),transparent 55%,rgba(0,0,0,.28));background-size:cover;box-shadow:0 0 0 2px #f0bb5c,0 0 14px 1px rgba(240,187,92,.45)}
.nd.ic{color:transparent}.nd.ic:not(.o){filter:grayscale(1) brightness(.55)}
.nd:hover,.nd:focus-visible,.nd.cur{transform:translate(-50%,-50%) scale(1.28);z-index:4;filter:none!important;box-shadow:0 0 0 2px #fff,0 0 12px 3px var(--c),0 0 34px 10px color-mix(in srgb,var(--c) 60%,transparent)}
.nd em{position:absolute;right:-9px;bottom:-7px;font-style:normal;font-size:.72rem;line-height:1.3;color:#ffd98a;background:#070b18;border-radius:6px;padding:0 4px}
.nd i{position:absolute;left:50%;bottom:calc(100% + 9px);transform:translateX(-50%) scale(.8);white-space:nowrap;background:#0f1730;border:1px solid var(--c);border-radius:8px;padding:5px 11px;font-style:normal;font-size:.9rem;font-weight:600;color:#fff;visibility:hidden;pointer-events:none}@media (hover:hover){.nd:hover i{visibility:visible}}
.how{max-width:760px;margin:0 0 26px;color:#dbe4f7}.tips{display:grid;gap:18px;max-width:760px;margin:0 0 44px}.tips p{margin:0;padding-left:22px;position:relative;color:#dbe4f7}.tips p::before{content:"";position:absolute;left:0;top:.62em;width:9px;height:9px;rotate:45deg;background:var(--c);box-shadow:0 0 12px var(--c)}
.goes{position:relative;border-radius:22px;padding:34px;background:linear-gradient(120deg,color-mix(in srgb,var(--c) 26%,#0f1730),#0f1730 62%);display:flex;flex-wrap:wrap;gap:18px 34px;align-items:center;justify-content:space-between}.goes h3{margin:0 0 4px}.goes p{margin:0;color:#dbe4f7}
@media (max-width:800px){.scene{min-height:0}.scene .pic{position:absolute;inset:0 0 auto;width:100%;height:430px;-webkit-mask:linear-gradient(#000 52%,transparent);mask:linear-gradient(#000 52%,transparent)}.scene::after{background:linear-gradient(180deg,rgba(7,11,24,.5),transparent 90px)}.scene .in{padding:318px 0 18px}.tsay{top:146px}}
.lay{display:grid;grid-template-columns:232px minmax(0,1fr);gap:54px;align-items:start;max-width:1200px}.stabs{position:sticky;top:26px;display:grid;gap:8px;padding:30px 0}
.stabs button{position:relative;display:flex;align-items:center;min-height:68px;padding:10px 18px 10px 22px;border:0;border-radius:16px;background:none;color:#aebbd8;text-align:left;font:400 1.35rem/1.15 Poppins,system-ui,sans-serif;cursor:pointer;transition:color .25s,padding .35s cubic-bezier(.2,.8,.2,1);overflow:hidden;isolation:isolate}.stabs small{display:block;font:500 .84rem Poppins,sans-serif;margin-top:3px;opacity:.85}
.stabs button::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 42%,transparent),color-mix(in srgb,var(--c) 6%,transparent));transform:translateX(-101%);transition:transform .45s cubic-bezier(.2,.8,.2,1)}.stabs i{position:absolute;left:0;top:14px;bottom:14px;width:4px;border-radius:4px;background:#2b3658;transition:background .3s,box-shadow .3s,top .3s,bottom .3s}
.stabs button:hover{color:#fff;padding-left:28px}.stabs button:hover i{background:var(--c)}.stabs button[aria-pressed=true]{color:#fff;padding-left:28px}.stabs button[aria-pressed=true]::before{transform:none}.stabs button[aria-pressed=true] i{top:6px;bottom:6px;background:var(--c);box-shadow:0 0 18px var(--c)}
.stabs button:focus-visible{outline:2px solid #fff;outline-offset:2px}.stabs button[hidden]{display:none}.sec:not([hidden]){animation:secin .5s cubic-bezier(.2,.8,.2,1)}@keyframes secin{from{opacity:0;transform:translateX(34px)}}
@media (max-width:1000px){.lay{grid-template-columns:minmax(0,1fr);gap:0}.stabs{top:62px;z-index:8;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:10px 16px;background:rgba(7,11,24,.92);backdrop-filter:blur(12px)}.stabs button{flex:0 0 auto;min-height:54px;font-size:1.12rem;padding:8px 16px 8px 18px}.stabs button:hover,.stabs button[aria-pressed=true]{padding-left:20px}.stabs small{font-size:.76rem}}
@media (prefers-reduced-motion:reduce){.stabs button,.stabs button::before,.sec{transition:none;animation:none!important}}
/* the class cards */
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.cc{position:relative;display:block;aspect-ratio:4/5;border-radius:20px;overflow:hidden;color:#fff;isolation:isolate;transform-style:preserve-3d;transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .25s ease-out,box-shadow .3s}
.cc:hover{text-decoration:none;box-shadow:0 22px 60px -18px var(--c),0 0 0 2px var(--c);z-index:2}
.cc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .9s cubic-bezier(.2,.7,.2,1),filter .4s;z-index:-2;filter:saturate(.9) brightness(.86)}.cc:hover img{transform:scale(1.12);filter:none}
.cc::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(7,11,24,.94) 6%,rgba(7,11,24,.35) 38%,transparent 62%)}
.cc::after{content:"";position:absolute;inset:0;opacity:0;transition:opacity .3s;background:radial-gradient(300px circle at var(--mx,50%) var(--my,30%),rgba(255,255,255,.26),transparent 70%);mix-blend-mode:soft-light}.cc:hover::after{opacity:1}
.cc div{position:absolute;left:20px;right:20px;bottom:18px}.cc strong{display:block;font:400 1.9rem/1.1 Poppins,system-ui,sans-serif}.cc span{color:#c9d6f0;font-size:.95rem}.cc u{display:block;height:3px;width:34px;border-radius:3px;margin:0 0 10px;background:var(--c);transition:width .35s}.cc:hover u{width:100%}
.flt{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 22px}.flt button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--line2);background:#0f1730;color:#fff;font:600 .95rem Poppins,sans-serif;cursor:pointer;transition:background .2s,color .2s}.flt button:hover{border-color:var(--gold)}.flt button[aria-pressed=true]{background:var(--gold);color:#14100a;border-color:transparent}
.cc[hidden]{display:none}
.cc .pvb{position:absolute;top:12px;right:12px;display:flex;align-items:center;gap:6px;padding:5px 11px 5px 7px;border-radius:99px;font:600 .82rem Poppins,Arial,sans-serif;color:#ffe3a8;background:rgba(8,13,30,.78);border:1px solid rgba(240,187,92,.6);box-shadow:0 0 16px rgba(240,187,92,.32)}.cc .pvb img{position:static;width:22px;height:22px;inset:auto;transform:none!important;filter:none;z-index:auto}
@media (max-width:560px){.cards{grid-template-columns:1fr 1fr;gap:12px}.cc strong{font-size:1.35rem}.cc span{font-size:.82rem}.cc div{left:14px;right:12px;bottom:13px}}
@media (prefers-reduced-motion:reduce){.scene .pic img,.cc,.cc img,.nd,.seg button,.cpy,.kcap{animation:none;transition:none}.cc{transform:none}}
</style>
'''

def short(name, cls):
    n = name.replace(' ' + cls, '').replace(cls + ' ', '').strip()
    return {'(Bear)': 'Bear', 'Feral (Bear)': 'Bear', 'Feral (Cat)': 'Cat', '(Damage)': 'Shadow', 'Priest (Damage)': 'Shadow'}.get(n, n)

def groups(G, name):
    gs = [g for g in (G['MAC'] or {'groups': []})['groups'] if g['class'] == name]
    return sorted(gs, key=lambda g: (g['world'] != 'retail', ORDER[g['role']]))

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def spec_html(G, g, cls, cid):
    esc = G['esc']; st = None; macs = ''; plays = []; builds = []
    for m in g['seqs']:
        if not m.get('aoe'): st = m['key']
        hero = next((b['h'] for b in TAL.get(m['key']) or TAL.get(st) or []), '')
        kind = 'PvP, one target' if g['role'] == 'PvP' else 'Damage, for solo play' if m.get('damage') else 'DoTs and wand, saves mana' if m.get('wand') else ('3 or more targets' if g['role'] != 'Heal' else 'Group heal') if m.get('aoe') else 'All targets' if g['role'] == 'Tank' and g['world'] == 'retail' else 'One target' if g['role'] != 'Heal' else 'Heal'
        ver = 'Level 10 to 60, by itself' if g['role'] == 'PvP' else 'Every level by itself: 1-10, 10-40, 40-60' if g['world'] == 'forever' else ', '.join('Mythic+' if v == 'Mythic' else v for v in m['versions'])
        macs += f'<div class="mac"><b>{esc(hero + ", " + kind[0].lower() + kind[1:] if hero else kind)}</b><code>{esc(m["key"])}</code><small>{esc(ver)}</small></div>'
        for c in m.get('core') or []:
            if c not in plays: plays.append(c)
        if not m.get('aoe'):
            for b in TAL.get(m['key'], []): builds.append({'h': b['h'], 'l': b['l'], 's': b['s'], 'i': b['i']})
    mods = {}
    for m in g['seqs']:
        for k, v in m['mods'].items():
            for x in v:
                if x not in mods.setdefault(k, []): mods[k].append(x)
    what = {'Shift': 'Heal or survive', 'Ctrl': 'Interrupt', 'Alt': 'Crowd control'} if g['world'] == 'retail' else {'Shift': 'Heal', 'Ctrl': 'Interrupt or control', 'Alt': 'Class extra'}
    if g['world'] == 'retail' and g['role'] == 'Heal' and 'Wind Shear' not in mods.get('Ctrl', []): what['Ctrl'] = 'Dispel'
    if g['role'] == 'PvP': what = {'Shift': 'Heal, shield or stop', 'Ctrl': 'Interrupt, stun or control', 'Alt': 'Escape or control'}
    elif cls == 'Rogue' and g['world'] == 'forever': what = {'Shift': 'Opener from Stealth', 'Ctrl': 'Interrupt', 'Alt': 'Evade'}
    if cls == 'Demon Hunter' and 'Disrupt' in mods.get('Shift', []): what['Shift'] = 'Interrupt'
    def sp(v): v = v[:3]; return v[0] if len(v) == 1 else ', '.join(v[:-1]) + ' or ' + v[-1]
    keys = '<div class="kr"><span class="kcap">Your key</span><div><b>The whole rotation</b><span>Press it again and again</span></div></div>' + ''.join(f'<div class="kr"><span class="kcap">{k}</span><div><b>{esc(sp(mods[k]))}</b><span>{what[k]}</span></div></div>' for k in ('Shift', 'Ctrl', 'Alt') if mods.get(k))
    tal = ''
    if builds:
        tal = (f'<div class="tal" data-cls="{cid}"><h3>Talents</h3><div class="hsel seg"></div><div class="cont seg"></div><div class="bar2"><button class="cpy" type="button">Copy talent string</button><span class="mute" aria-live="polite">In game: Talents, Import, paste.</span>{'<span class="mute dlv">Delve: the same talents as Mythic+. The macro only has one more defensive.</span>' if g['role'] != 'Heal' else ''}</div>'
               f'<noscript>{"".join("<p>" + esc(b["h"]) + ", " + esc(b["l"]) + "</p><code>" + b["s"] + "</code>" for b in builds)}</noscript>'
               f'<div class="tsay"><b>Tap a talent to see its name</b><span></span></div><div class="trees"></div><script type="application/json">{json.dumps(builds)}</script></div>')
    elif g['role'] == 'PvP':
        tal = '<div class="tal"><h3>First version, help us</h3><p class="lede">This is the first time Ronin does PvP. Insignia in the upper trinket slot, it stays your press. Please open your battleground combat log in <a href="/tools.html">Ronin Tools</a> and send it: every fight makes the next version better.</p></div>'
    elif g['world'] == 'forever':
        tal = '<div class="tal"><h3>Talents</h3><p class="lede">Every tree works: the macro skips what you have not learned. <kbd>/ronin check</kbd> shows the spells you still miss.</p></div>'
    n = short(g['name'], cls); role = {'Tank': 'Tank', 'DPS': 'Damage', 'Heal': 'Healer', 'PvP': 'PvP, first version'}[g['role']]
    i = ('retail-' if g['world'] == 'retail' else 'forever-') + slug(n) + ('-pvp' if g['role'] == 'PvP' else '')
    cg = None if g['role'] == 'PvP' else GUIDE[g['world']].get(g['name'])
    assert cg or g['role'] == 'PvP', 'no guide text for ' + g['name']
    return i, n, role, (f'<section class="sec" id="{i}" data-w="{g["world"]}"><div class="top"><h2>{esc(n)}</h2><span class="chk">{role}, {"Retail" if g["world"] == "retail" else "WoW: Forever"}. Tested on {G["UPDATED"]}.</span></div>'
        + (f'<p class="lede how">{esc(cg["how"])}</p>' if cg else '')
        + f'<div class="two"><div><h3>Your keys</h3>{keys}</div><div><h3>Your macros</h3>{macs}</div></div>'
        + (f'<h3>What it plays</h3><ul class="plays">{"".join("<li>" + esc(c) + "</li>" for c in plays)}</ul>' if plays else '') + (f'<h3>Good to know</h3><div class="tips">{"".join("<p>" + esc(x) + "</p>" for x in cg["tips"] + ([cg["note"]] if cg["note"] else []))}</div>' if cg else '') + tal + '</section>')

def class_page(G, c):
    cid, name, colour, tag, ret, fov = c; esc = G['esc']
    S = [(g, *spec_html(G, g, name, cid)) for g in groups(G, name)]
    worlds = [w for w in ('retail', 'forever') if any(s[0]['world'] == w for s in S)]
    wb = ''.join(f'<button type="button" data-w="{w}" aria-pressed="{"true" if w == worlds[0] else "false"}">{"Retail" if w == "retail" else "WoW: Forever"}</button>' for w in worlds) if len(worlds) > 1 else ''
    sb = ''.join(f'<button type="button" data-s="{i}" data-w="{g["world"]}" aria-pressed="false"><i></i><span>{esc(n)}<small>{role}</small></span></button>' for g, i, n, role, _ in S)
    where = ' and '.join('Retail' if w == 'retail' else 'WoW: Forever' for w in worlds)
    body = f'''<div style="--c:{colour}" class="cpage">
<header class="scene"><div class="pic"><img src="/assets/scenes/{cid}.webp" alt="" width="1350" height="1170" fetchpriority="high"></div>
<div class="wrap" style="width:100%"><div class="in"><p class="kick">{where}</p><h1 class="big1">{name}</h1><p class="lede">{tag}</p>
{'<div class="seg" id="wsel" role="group" aria-label="Game">' + wb + '</div>' if wb else ''}</div></div></header>
<main class="wrap lay"><aside class="stabs" id="ssel" role="group" aria-label="Specialization">{sb}</aside><div class="cont0">{"".join(h for *_, h in S)}
<section style="padding:0 0 40px"><div class="goes"><div><h3 style="font:400 1.7rem Poppins,system-ui,sans-serif;color:#fff">Play it tonight</h3><p>Install Ronin and GSE, type <kbd>/ronin</kbd>, press Install my macros.</p></div><div class="cta" style="margin:0"><a class="btn big dlg" href="/downloads/Ronin.zip" download>Download V{G["VERSION"]}</a><a class="btn big rep" href="/report.html"><span class="dot"></span>Send a report</a></div></div></section>
</div></main></div><script src="/assets/class.js?v=2" defer></script>'''
    w2 = ' + '.join('Retail' if w == 'retail' else 'WoW: Forever' for w in worlds)
    return G['page'](f'class/{cid}.html', f'{name} GSE Macros · {w2} · Ronin', f'Free {name} GSE macros by Ronin for {w2}: your keys, talents with copy button, tested every release. {tag}', body, 'Classes',
                     CSS + f'<link rel="preload" as="image" href="/assets/scenes/{cid}.webp">\n')

PVPB = '<em class="pvb"><img src="/assets/swords.svg" alt="" width="22" height="22">PvP</em>'
def cards(G, only=None):
    out = ''
    for c in G['CLASSES']:
        rs = c[4] if only == 'retail' else c[5] if only == 'forever' else c[4] + c[5]
        if not rs: continue
        roles = sorted({r for r, _ in rs}, key=[G['T'], G['D'], G['H']].index)
        nice = {G['T']: 'Tank', G['D']: 'Damage', G['H']: 'Healer'}
        pvp = only != 'retail' and any(r == G['D'] for r, _ in c[5])   # 5.6: every WoW: Forever damage spec has a PvP macro
        out += (f'<a class="cc" href="/class/{c[0]}.html{"#" + only if only else ""}" style="--c:{c[2]}" data-w="{"retail " if c[4] else ""}{"forever" if c[5] else ""}" data-r="{" ".join(nice[r] for r in roles)}{" PvP" if pvp else ""}">'
                f'<img src="/assets/scenes/{c[0]}-s.webp" alt="" width="480" height="600" loading="lazy">{PVPB if pvp else ""}<div><u></u><strong>{c[1]}</strong><span>{", ".join(nice[r] for r in roles)}</span></div></a>')
    return f'<div class="cards">{out}</div>'

def classes_page(G):
    f = ''.join(f'<button type="button" data-f="{v}" aria-pressed="{"true" if v == "" else "false"}">{n}</button>' for v, n in (('', 'All'), ('retail', 'Retail'), ('forever', 'WoW: Forever'), ('Tank', 'Tank'), ('Damage', 'Damage'), ('Healer', 'Healer'), ('PvP', 'PvP')))
    body = f'<main class="wrap"><header class="phead"><h1 class="big1" style="font-size:clamp(2.6rem,6vw,4rem)">Choose your class</h1><p class="lede">Your keys, your talents and what the macro plays. All on one page.</p></header><div class="flt" role="group" aria-label="Filter">{f}</div>{cards(G)}<div style="height:44px"></div></main><script src="/assets/class.js?v=2" defer></script>'
    return G['page']('classes.html', 'GSE Macros for Every Class · Ronin', 'Ronin GSE macros for every World of Warcraft class: Death Knight, Demon Hunter, Druid, Hunter, Mage, Monk, Paladin, Priest, Rogue, Shaman, Warlock, Warrior.', body, 'Classes', CSS)
