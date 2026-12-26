#!/usr/bin/env python3
"""Ronin site generator (4.4.2 overhaul): builds EVERY page of ron1n.cc from this one file.
Run from the repo root:  python3 tools/gen_classes.py
Pages: / (home), /retail.html, /forever.html, /classes.html, /guide.html, /about.html, /tested.html (from
tools/tested.json = SIM numbers only, never the recipe), /class/<slug>.html, sitemap.xml.
Style = the Ronin add-on style: deep violet, warm gold, teal, Poppins (self-hosted, SIL OFL, assets/fonts/OFL.txt).
Emblems are original Ronin drawings (SVG) in the class colours. No game art anywhere."""
import galaxy_block as GB
import sys, json, os, datetime, html, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, 'public')
TODAY = datetime.date.today().isoformat()
TJ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tested.json')
T_DATA = json.load(open(TJ)) if os.path.exists(TJ) else None

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class_pages as CP
import side_nav as SN
import tools_page as TP
import proof_block as PB
import review_page as RP

# ---- release facts (update on every full release) ----
VERSION = T_DATA['addon'] if T_DATA else '4.4.2'
RET = T_DATA['ret'] if T_DATA else '7.3.8'
FORE = T_DATA['fore'] if T_DATA else '4.2.1'
UPDATED = T_DATA['date'] if T_DATA else '1 December 2026'
N_SEQ = len(T_DATA['rows']) if T_DATA else 163
N_VER = sum(len(r['v']) for r in T_DATA['rows']) if T_DATA else 717
HERE = os.path.dirname(os.path.abspath(__file__))
# 4.8.6: picker + quality cards (tools/macros.json = ronin-source lab/site_macros.json: row + macro names, version
# labels, modifier keys, Class Book core spells that lead a step), class changes (tools/changelog.txt = the package
# CHANGELOG), known issues (tools/known_issues.json). Never macro text or talent strings.
MAC = json.load(open(os.path.join(HERE, 'macros.json'))) if os.path.exists(os.path.join(HERE, 'macros.json')) else None
CHG = open(os.path.join(HERE, 'changelog.txt'), encoding='utf-8').read() if os.path.exists(os.path.join(HERE, 'changelog.txt')) else ''
PD = json.load(open(os.path.join(HERE, 'post_dates.json'))) if os.path.exists(os.path.join(HERE, 'post_dates.json')) else {}
LEARN = json.load(open(os.path.join(HERE, 'learned.json'))) if os.path.exists(os.path.join(HERE, 'learned.json')) else {'fixed': []}
KI = json.load(open(os.path.join(HERE, 'known_issues.json'))) if os.path.exists(os.path.join(HERE, 'known_issues.json')) else None
CF = 'https://www.curseforge.com/wow/addons/ronin'
KOFI = 'https://ko-fi.com/ron1n90c'
PATREON = 'https://www.patreon.com/RON1N90C'
GSEU = 'https://gseunited.com/u/ron1n'
# 4.7.8: own chat icon in the Discord colour (no third-party logo); 21 Dec 2026 (Ron1n): no Discord name on the site, only Ronin
DCHAT = '<svg class="dchat" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="6" fill="#5865F2"/><path d="M6 7.5h12a1.5 1.5 0 0 1 1.5 1.5v5a1.5 1.5 0 0 1-1.5 1.5h-7l-3.5 3v-3H6A1.5 1.5 0 0 1 4.5 14V9A1.5 1.5 0 0 1 6 7.5z" fill="#fff"/><circle cx="9" cy="11.5" r="1.1" fill="#5865F2"/><circle cx="12" cy="11.5" r="1.1" fill="#5865F2"/><circle cx="15" cy="11.5" r="1.1" fill="#5865F2"/></svg>'
BADGE = ('<a class="badge" href="' + GSEU + '" target="_blank" rel="noopener" title="Ron1n on GSE United">'
         '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l8 3.5v6c0 5-3.4 8.8-8 10.5-4.6-1.7-8-5.5-8-10.5v-6z" fill="rgba(240,187,92,.18)" stroke="#f0bb5c" stroke-width="1.6"/>'
         '<path d="M8 12.2l2.7 2.7L16.2 9.4" fill="none" stroke="#f0bb5c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
         '<span>GSE United <b>Creator Team</b></span></a>')

T, D, H = 'TANK', 'DPS', 'HEAL'
# slug, name, colour, tagline, retail [(role, text)], forever [(role, text)]
CLASSES = [
    ('death-knight', 'Death Knight', '#C41E3A', 'Runes, plague and a wall that never falls.',
     [(T, 'Blood'), (D, 'Unholy · Frost')], []),
    ('demon-hunter', 'Demon Hunter', '#A330C9', 'Fast, fierce and always in the fight.',
     [(T, 'Vengeance'), (D, 'Havoc · Devourer')], []),
    ('druid', 'Druid', '#FF7C0A', 'Four forms. One key.',
     [(T, 'Guardian'), (D, 'Balance · Feral'), (H, 'Restoration')],
     [(T, 'Bear'), (D, 'Cat · Balance'), (H, 'Restoration')]),
    ('hunter', 'Hunter', '#AAD372', 'Your pet, your bow, one button.',
     [(D, 'Beast Mastery · Marksmanship · Survival')], [(D, 'Beast Mastery · Marksmanship · Survival')]),
    ('mage', 'Mage', '#3FC7EB', 'Pure burst. Clean rotation.',
     [(D, 'Arcane · Fire · Frost')], [(D, 'Arcane · Fire · Frost')]),
    ('monk', 'Monk', '#00FF98', 'Tank, heal or strike, always in balance.',
     [(T, 'Brewmaster'), (D, 'Windwalker'), (H, 'Mistweaver')], []),
    ('paladin', 'Paladin', '#F48CBA', 'The Light in every role.',
     [(T, 'Protection'), (D, 'Retribution'), (H, 'Holy')],
     [(T, 'Protection'), (D, 'Retribution'), (H, 'Holy')]),
    ('priest', 'Priest', '#D9D9E6', 'Shadow and Light on WoW: Forever.',
     [], [(D, 'Shadow'), (H, 'Holy')]),
    ('rogue', 'Rogue', '#FFF468', 'Combo points, poisons and perfect timing.',
     [(D, 'Assassination · Outlaw · Subtlety')], [(D, 'Assassination · Combat · Subtlety')]),
    ('shaman', 'Shaman', '#0070DD', 'The elements on one key.',
     [(D, 'Elemental · Enhancement'), (H, 'Restoration')],
     [(D, 'Elemental · Enhancement'), (H, 'Restoration')]),
    ('warlock', 'Warlock', '#8788EE', 'DoTs, demons and chaos, perfectly timed.',
     [(D, 'Affliction · Demonology · Destruction')], [(D, 'Affliction · Demonology · Destruction')]),
    ('warrior', 'Warrior', '#C69B6D', 'Rage, steel and nothing else.',
     [(T, 'Protection'), (D, 'Arms · Fury')], [(T, 'Protection'), (D, 'Arms · Fury')]),
]

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="currentColor"'
GLYPH = {
    'death-knight': f'<path {S} d="M32 13v38M17 22l30 20M47 22L17 42M27 15l5 5 5-5M27 49l5-5 5 5"/>',
    'demon-hunter': f'<path {S} d="M23 51c-6-12-4-27 5-38M41 51c6-12 4-27-5-38M26 38h12"/>',
    'druid': f'<path {S} d="M17 47c0-20 12-31 31-31 0 19-11 31-31 31zM17 47l21-21"/>',
    'hunter': f'<path {S} d="M17 47L45 19M34 19h11v11M17 47v-8M17 47h8"/>',
    'mage': f'<path {F} d="M32 11l4.2 16.8L53 32l-16.8 4.2L32 53l-4.2-16.8L11 32l16.8-4.2z"/>',
    'monk': f'<circle cx="32" cy="32" r="17" {S}/><path {S} d="M32 15a8.5 8.5 0 0 1 0 17 8.5 8.5 0 0 0 0 17"/><circle cx="32" cy="23.5" r="2.4" {F}/><circle cx="32" cy="40.5" r="2.4" {F}/>',
    'paladin': f'<path {S} d="M32 25v26"/><rect x="21" y="13" width="22" height="12" rx="2.5" {S}/>',
    'priest': f'<circle cx="32" cy="32" r="9" {S}/><path {S} d="M32 12v6M32 46v6M12 32h6M46 32h6M18 18l4 4M42 42l4 4M46 18l-4 4M22 42l-4 4"/>',
    'rogue': f'<path {S} d="M20 46L40 16l3 3-20 30zM44 46L24 16l-3 3 20 30M17 49l6-3M47 49l-6-3"/>',
    'shaman': f'<path {F} d="M36 10L19 36h12l-4 18 18-28H33z"/>',
    'warlock': f'<path {F} d="M32 11c8 10 14 16 12 27-1 8-6 14-12 14s-11-6-11-13c0-7 5-11 7-17 2 6 4 8 6 8 0-6-1-12-2-19z"/>',
    'warrior': f'<path {S} d="M18 46L46 18M46 46L18 18M21 38l5 5M38 43l5-5"/>',
}

_eid = [0]
def emblem(slug, colour, size=56):
    _eid[0] += 1
    gid = f'g{_eid[0]}-{slug}'
    return (f'<svg class="emb" width="{size}" height="{size}" viewBox="0 0 64 64" aria-hidden="true" style="color:{colour}">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{colour}" stop-opacity=".38"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity=".08"/></linearGradient></defs>'
            f'<path d="M32 3l25 14.5v29L32 61 7 46.5v-29z" fill="url(#{gid})" stroke="{colour}" stroke-width="2"/>'
            f'{GLYPH[slug]}</svg>')

CSS = '''<style>
@font-face{font-family:Poppins;src:url(/assets/fonts/Poppins-Medium.woff2) format("woff2");font-weight:400 600;font-display:swap}
@font-face{font-family:Poppins;src:url(/assets/fonts/Poppins-Bold.woff2) format("woff2");font-weight:700 900;font-display:swap}
:root{--bg:#070b18;--panel:#0f1730;--panel2:#152142;--line:rgba(110,160,255,.16);--line2:rgba(110,160,255,.30);
 --fg:#eaf0fb;--mute:#9fb0cc;--gold:#f0bb5c;--teal:#45b1ff;--green:#62dc8c;--violet:#8f9bff;--red:#ff7a6b;--retail:#62dc8c;--forever:#f0bb5c;--heal:#f06cc6}
*{box-sizing:border-box}
img{height:auto;max-width:100%}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:400 16px/1.65 Poppins,system-ui,sans-serif;
 background-image:radial-gradient(900px 520px at 12% -8%,rgba(40,110,255,.16),transparent 70%),radial-gradient(800px 520px at 100% 0%,rgba(240,187,92,.10),transparent 70%),radial-gradient(900px 600px at 90% 100%,rgba(69,177,255,.07),transparent 70%);background-attachment:fixed}
a{color:var(--teal);text-decoration:none}a:hover{text-decoration:underline}
h1,h2,h3{font-weight:700;line-height:1.15;margin:0 0 .5em;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,5.6vw,3.5rem)}h2{font-size:clamp(1.45rem,3.2vw,2rem)}h3{font-size:1.1rem}
p{margin:.4em 0 .9em}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
.gold{color:var(--gold)}.teal{color:var(--teal)}.mute{color:var(--mute)}.green{color:var(--green)}
.glow{text-shadow:0 0 22px rgba(240,187,92,.35)}
nav.top{position:sticky;top:0;z-index:10;backdrop-filter:blur(14px);background:rgba(7,11,24,.78);border-bottom:1px solid var(--line)}
nav.top .wrap{display:flex;align-items:center;gap:22px;height:64px}
.logo{display:flex;align-items:center;gap:10px;font-weight:700;font-size:1.05rem;color:var(--fg);letter-spacing:.08em}
.logo:hover{text-decoration:none}.logo small{font-weight:500;font-size:.66rem;color:var(--mute);letter-spacing:.16em}
.links{display:flex;gap:4px;margin-left:auto}
.links a{color:var(--mute);font-weight:500;font-size:.93rem;padding:8px 12px;border-radius:10px}
.links a:hover,.links a.on{color:var(--fg);background:var(--panel2);text-decoration:none}
.dl{padding:9px 16px!important;background:var(--gold);color:#070b18!important;font-weight:700!important;border-radius:11px!important;box-shadow:0 0 22px rgba(240,187,92,.25)}
.dl:hover{background:#ffd27e!important}
.menu-btn{display:none;margin-left:auto;border:1px solid var(--line2);background:var(--panel);color:var(--fg);border-radius:10px;width:42px;height:42px;font-size:1.2rem;cursor:pointer}
@media (max-width:1000px){.links{display:none}.menu-btn{display:block}}
.drawer-bg{position:fixed;inset:0;background:rgba(3,5,12,.6);opacity:0;pointer-events:none;transition:opacity .2s;z-index:20}
.drawer{position:fixed;top:0;right:0;height:100%;width:min(320px,86vw);background:var(--bg);border-left:1px solid var(--line);z-index:21;transform:translateX(100%);transition:transform .25s;overflow-y:auto;padding:16px 18px 40px}
.menu-open .drawer{transform:none}.menu-open .drawer-bg{opacity:1;pointer-events:auto}
.drawer .head{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.drawer a.it{display:block;padding:12px 4px;border-bottom:1px solid var(--line);color:var(--fg);font-weight:500}
.drawer a.it:hover{color:var(--gold);text-decoration:none}
section{padding:34px 0}
.eyebrow{display:inline-block;font-weight:600;font-size:.74rem;letter-spacing:.22em;text-transform:uppercase;color:var(--teal);margin-bottom:10px}
.lede{font-size:1.12rem;color:var(--mute);max-width:38em}
.panel{background:linear-gradient(180deg,rgba(21,33,66,.85),rgba(15,23,48,.85));border:1px solid var(--line);border-radius:20px;padding:24px}
.grid2,.grid3,.grid4{display:grid;gap:16px}
.grid2{grid-template-columns:repeat(2,1fr)}.grid3{grid-template-columns:repeat(3,1fr)}.grid4{grid-template-columns:repeat(4,1fr)}
@media (max-width:900px){.grid4{grid-template-columns:repeat(2,1fr)}.grid3{grid-template-columns:1fr}}
@media (max-width:640px){.grid2,.grid4{grid-template-columns:1fr}}
.btn{font-family:Poppins,system-ui,sans-serif;display:inline-flex;align-items:center;gap:8px;padding:13px 22px;border-radius:13px;border:1px solid var(--line2);background:var(--panel);color:var(--fg);font-weight:600;font-size:1rem;cursor:pointer}
.btn:hover{text-decoration:none;border-color:var(--teal);transform:translateY(-1px)}
.btn.primary{background:var(--gold);border-color:transparent;color:#070b18;font-weight:700;box-shadow:0 0 30px rgba(240,187,92,.28)}
.btn.primary:hover{background:#ffd27e}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 12px}
.ver{color:var(--mute);font-size:.88rem}
.hero,.phead{position:relative}.hero{padding:84px 0 56px;overflow:hidden}.hero>.wrap,.phead>*{position:relative;z-index:1}
.fx{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0;-webkit-mask:linear-gradient(#000 70%,transparent);mask:linear-gradient(#000 70%,transparent)}
.phead .fx{position:absolute;z-index:0;left:calc(50% - 50vw);width:100vw;opacity:.6}
.hero .txt::before{content:"";position:absolute;z-index:-1;inset:-30px -10px;background:radial-gradient(closest-side,rgba(7,11,24,.82),rgba(7,11,24,.55) 70%,transparent)}.hero .txt{position:relative}
.panel,.stat,.btn,.card,.cls,details.faq,details.tcls,.dl{position:relative}
.panel::after,.stat::after,.btn::after,.card::after,.cls::after,details.faq::after,details.tcls::after,.dl::after{content:"";position:absolute;inset:-1px;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .35s;background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(69,177,255,.20),rgba(240,187,92,.07) 45%,transparent 72%)}
.btn::after,.dl::after{background:radial-gradient(110px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.38),transparent 72%)}
.lit::after{opacity:1}.panel.lit,.stat.lit,.card.lit,.cls.lit{border-color:rgba(69,177,255,.55);box-shadow:0 0 34px rgba(69,177,255,.14)}.btn.lit{box-shadow:0 0 26px rgba(69,177,255,.35)}
.first{margin:0 0 18px;padding-left:16px;border-left:3px solid var(--gold);font-size:1.08rem;color:#ffe3a8;line-height:1.45}.first small{display:block;color:var(--mute);font-size:.84rem}
.rust{display:inline-block;background:var(--gold);color:#0b1020;font-weight:700;font-size:.9rem;border-radius:9px;padding:6px 14px;margin-bottom:14px}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:22px 0 10px}.facts b{display:block;font-size:clamp(1.7rem,4.6vw,2.7rem);line-height:1.1;color:#ffd98a}.facts span{color:var(--mute)}
@media (max-width:640px){.facts{grid-template-columns:1fr;gap:14px}}
.pvpb{display:grid;grid-template-columns:auto 1fr;gap:34px;align-items:center;padding:30px 36px;border-color:rgba(240,187,92,.62);box-shadow:0 0 46px rgba(240,187,92,.24),inset 0 0 60px rgba(240,187,92,.07);background:radial-gradient(520px 300px at 8% 50%,rgba(240,187,92,.2),transparent 70%),linear-gradient(120deg,rgba(40,110,255,.16),rgba(10,16,36,.92))}.pvpb h2{font-size:clamp(1.8rem,5vw,3rem);line-height:1.12;margin:.15em 0 .3em}.pvpb>img{width:clamp(96px,15vw,170px);height:auto;animation:pvg 3.4s ease-in-out infinite}@keyframes pvg{50%{filter:drop-shadow(0 0 22px rgba(240,187,92,.75))}}.btn.pv{background:linear-gradient(180deg,#ffd98a,#e0a03c);color:#0b1020;border-color:#ffe3a8}@media (max-width:640px){.pvpb{grid-template-columns:1fr;gap:12px;padding:22px 20px}}@media (prefers-reduced-motion:reduce){.pvpb>img{animation:none}}
.hol{position:relative;overflow:hidden;border-color:rgba(240,187,92,.45);background:radial-gradient(700px 300px at 85% 0,rgba(240,187,92,.16),transparent 70%),linear-gradient(150deg,rgba(40,110,255,.16),rgba(10,16,36,.9))}.hol h2{font-size:clamp(1.8rem,5vw,3rem);line-height:1.08;margin:.1em 0 .35em}
.hero-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:52px;align-items:center}
.hero-art img{width:100%;max-width:360px;display:block;margin:auto;filter:drop-shadow(0 0 46px rgba(240,187,92,.42))}
@media (max-width:800px){.hero{padding:40px 0 22px}.hero-grid{grid-template-columns:1fr;gap:10px}.hero-art img{max-width:150px;margin:0}.hero .cta .btn{flex:1 1 100%;justify-content:center}}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.stat b{display:block;font-size:1.7rem;font-weight:700;color:var(--gold);line-height:1.2}
.stat span{color:var(--mute);font-size:.86rem}
@media (max-width:640px){.stats{grid-template-columns:repeat(2,1fr)}}
.cat{display:flex;flex-direction:column;gap:6px;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:22px;color:var(--fg);transition:transform .15s,border-color .15s}
.cat:hover{text-decoration:none;transform:translateY(-2px);border-color:var(--line2)}
.cat .ic{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;font-size:1.2rem;margin-bottom:6px}
.cat h3{margin:0}.cat p{margin:0;color:var(--mute);font-size:.93rem}
.cat .go{margin-top:auto;padding-top:10px;color:var(--teal);font-weight:600;font-size:.9rem}
.feat h3{display:flex;align-items:center;gap:10px}.feat h3 kbd{font-size:1rem;padding:2px 8px}.feat p{color:var(--mute);margin:0}
.roles{margin:0;padding:0;list-style:none}
.roles li{padding:11px 0;border-top:1px solid var(--line)}.roles li:first-child{border-top:0}
.roles b{display:inline-block;min-width:62px;font-size:.8rem;letter-spacing:.12em}
.roles .t{color:var(--retail)}.roles .d{color:var(--violet)}.roles .h{color:var(--heal)}
.ctiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}
.ctile{display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:14px;border:1px solid var(--line);background:var(--panel);color:var(--fg);font-weight:600;font-size:.95rem}
.ctile:hover{text-decoration:none;border-color:var(--gold)}
.ctile small{display:block;font-weight:500;font-size:.72rem;color:var(--mute);letter-spacing:.06em}
kbd{font:600 .82rem Poppins,sans-serif;background:#0a1226;border:1px solid var(--line2);border-bottom-width:2px;border-radius:7px;padding:2px 8px;color:var(--fg)}
code{font:500 .92em ui-monospace,Menlo,Consolas,monospace;color:var(--teal)}
table.kv{width:100%;border-collapse:collapse}
table.kv td{padding:11px 8px;border-top:1px solid var(--line);vertical-align:top}table.kv tr:first-child td{border-top:0}
table.kv td:first-child{white-space:nowrap;width:1%;padding-right:18px}
.steps{counter-reset:s;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.steps li{counter-increment:s;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:20px}
.steps li::before{content:counter(s);display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--gold);color:#070b18;font-weight:700;margin-bottom:10px}
.blocks{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0 6px;position:relative}
.blocks>div{background:rgba(7,11,24,.55);border:1px solid rgba(69,177,255,.22);border-radius:14px;padding:14px}
.blocks b{display:block;font-size:1.02rem;margin-bottom:6px}
.blocks code{display:block;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.86rem;color:var(--teal);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:6px}
.blocks code i{font-style:normal;color:var(--gold)}
.blocks p{margin:0;font-size:.9rem;color:var(--mute)}
.blocks .win{border-color:rgba(240,187,92,.6);box-shadow:0 0 22px rgba(240,187,92,.18);background:linear-gradient(135deg,rgba(240,187,92,.10),rgba(7,11,24,.6))}
@media (max-width:860px){.blocks{grid-template-columns:repeat(2,1fr)}}
@media (max-width:480px){.blocks{grid-template-columns:1fr}}
.sim{position:relative;overflow:hidden;border-color:rgba(69,177,255,.35)}
.sim::before{content:"";position:absolute;inset:-40% -10% auto auto;width:520px;height:520px;background:radial-gradient(circle,rgba(69,177,255,.16),transparent 65%);pointer-events:none}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0 8px}
.flow div{background:rgba(7,11,24,.55);border:1px solid var(--line);border-radius:14px;padding:14px}
.flow b{display:block;color:var(--gold);font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;margin-bottom:6px}
.flow p{margin:0;color:var(--mute);font-size:.92rem}
.bars{display:grid;gap:12px;margin-top:14px}
.bar{display:grid;grid-template-columns:190px 1fr 64px;gap:12px;align-items:center;font-size:.92rem}
.bar .tr{height:12px;border-radius:8px;background:rgba(255,255,255,.06);position:relative;overflow:hidden}
.bar .old{position:absolute;inset:0 auto 0 0;background:#4a5672;border-right:2px solid #eaf0fb;border-radius:8px 0 0 8px;z-index:1}
.bar .new{position:absolute;inset:0 auto 0 0;background:linear-gradient(90deg,var(--teal),var(--gold));border-radius:8px;box-shadow:0 0 14px rgba(240,187,92,.35)}
.bar em{font-style:normal;color:var(--gold);font-weight:700;text-align:right}
.legend{display:flex;gap:18px;color:var(--mute);font-size:.85rem;margin-top:10px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:6px;vertical-align:-1px}
@media (max-width:640px){.flow{grid-template-columns:1fr 1fr}.bar{grid-template-columns:1fr 54px}.bar .tr{grid-column:1/-1;order:3}}
.steps b{display:block}.steps span{color:var(--mute);font-size:.92rem}
@media (max-width:820px){.steps{grid-template-columns:1fr}}
details.faq{background:var(--panel);border:1px solid var(--line);border-radius:16px;margin:10px 0;padding:0 20px}
details.faq summary{cursor:pointer;padding:16px 0;font-weight:600;list-style:none}
details.faq summary::after{content:"+";float:right;color:var(--gold);font-weight:700}
details.faq[open] summary::after{content:"–"}
details.faq p{color:var(--mute);margin-top:0}
.new{border:1px solid rgba(240,187,92,.35);background:linear-gradient(135deg,rgba(240,187,92,.10),rgba(40,110,255,.08))}
.new ul{margin:.4em 0 0;padding-left:1.1em}.new li{margin:.35em 0}
.about-grid{display:grid;grid-template-columns:280px 1fr;gap:34px;align-items:center}
.portrait{width:100%;max-width:280px;border-radius:24px;border:1px solid var(--line2);box-shadow:0 0 0 6px rgba(40,110,255,.08),0 0 50px rgba(240,187,92,.18)}
@media (max-width:760px){.about-grid{grid-template-columns:1fr}.portrait{max-width:220px}}
.dchat{vertical-align:-5px;margin-right:4px}.dname{display:inline-flex;align-items:center;gap:6px;color:var(--fg);font-size:.95rem}
.quote{font-size:1.2rem;line-height:1.55;border-left:3px solid var(--gold);padding-left:18px;margin:18px 0;color:var(--fg)}
.ai{border-color:rgba(69,177,255,.35);background:linear-gradient(135deg,rgba(69,177,255,.08),rgba(240,187,92,.06))}
.badge{display:inline-flex;align-items:center;gap:9px;margin-top:12px;padding:8px 14px 8px 11px;border-radius:12px;border:1px solid rgba(240,187,92,.45);background:linear-gradient(135deg,rgba(240,187,92,.12),rgba(69,177,255,.06));color:var(--fg);font-size:.86rem;font-weight:500;box-shadow:0 0 22px rgba(240,187,92,.14)}
.badge:hover{text-decoration:none;border-color:var(--gold)}.badge b{color:var(--gold);font-weight:700}
.copybox{background:#0a1226;border:1px solid var(--line2);border-radius:14px;padding:14px 16px;white-space:pre-wrap;font-size:.93rem;margin:10px 0}
.copybox button{float:right;margin:0 0 6px 10px;border:1px solid var(--line2);background:var(--panel2);color:var(--fg);border-radius:9px;padding:6px 12px;font:600 .85rem Poppins;cursor:pointer}
.crumb{font-size:.86rem;margin-top:22px;color:var(--mute)}.crumb a{color:var(--mute)}
.phead{padding:40px 0 6px}
.chero{display:flex;align-items:center;gap:22px;padding:30px 0 6px}
.chero p{margin:.2em 0 0;color:var(--mute);font-size:1.08rem}
@media (max-width:560px){.chero{flex-direction:column;align-items:flex-start;gap:12px}}
.center{text-align:center}.center .cta{justify-content:center}.center .lede{margin:0 auto}
footer{border-top:1px solid var(--line);margin-top:30px;padding:34px 0 46px;color:var(--mute);font-size:.88rem}
footer .foot{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:26px}
footer h4{color:var(--fg);font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;margin:0 0 10px}
footer a{color:var(--mute);display:block;padding:3px 0}footer a:hover{color:var(--fg)}
@media (max-width:760px){footer .foot{grid-template-columns:1fr}}
.tstat{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:18px 0}
.tstat div{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px}
.tstat b{display:block;font-size:1.6rem;color:var(--gold)}.tstat span{font-size:.82rem;color:var(--mute)}
details.tcls{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin:10px 0;padding:0 16px}
details.tcls summary{cursor:pointer;padding:12px 0;display:flex;align-items:center;gap:10px;font-weight:600}
details.tcls summary small{margin-left:auto;color:var(--mute);font-weight:500}
.tscroll{overflow-x:auto;margin-bottom:12px}
table.tt{border-collapse:collapse;width:100%;font-size:.8rem;min-width:560px}
table.tt th,table.tt td{padding:6px 8px;border-top:1px solid var(--line);text-align:left;white-space:nowrap}
table.tt th{color:var(--mute);font-weight:600}table.tt td.n{font-variant-numeric:tabular-nums}
.g{color:var(--green)}.y{color:var(--gold)}.r{color:var(--red)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}
.chip{border:1px solid var(--line2);background:var(--panel);color:var(--fg);border-radius:12px;padding:10px 16px;font:600 .95rem Poppins,sans-serif;cursor:pointer;min-height:44px}
.chip:hover{border-color:var(--teal)}.chip[aria-pressed="true"]{border-color:var(--gold);background:linear-gradient(135deg,rgba(240,187,92,.18),rgba(15,23,48,.9));color:var(--gold)}
.pstep{margin:22px 0 4px;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal);font-weight:600}
.pstep b{color:var(--gold)}
.mcard{background:linear-gradient(180deg,rgba(21,33,66,.85),rgba(15,23,48,.85));border:1px solid var(--line);border-radius:18px;padding:18px 20px;margin:12px 0}
.mcard h3{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-bottom:6px}.mcard h3 code{font-size:.95rem;color:var(--fg);background:#0a1226;border:1px solid var(--line2);border-radius:8px;padding:3px 9px;word-break:break-all}
.mcard .tag{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);border:1px solid var(--line);border-radius:999px;padding:2px 9px}
.mcard table.kv td{padding:8px 6px}
@media (max-width:560px){table.kv td:first-child{white-space:normal}table.kv code{overflow-wrap:anywhere}}
.copybox{overflow-wrap:anywhere}
.qcard{border-color:rgba(98,220,140,.32)}
.qcard ul{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 14px}
.qcard li{font-size:.92rem}.qcard li::before{content:"✓";color:var(--green);font-weight:700;margin-right:6px}
.qhead{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:baseline;justify-content:space-between}
.qhead small{color:var(--mute)}
.lvl{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.lvl input{width:min(360px,100%);accent-color:#f0bb5c}.lvl output{font-weight:700;color:var(--gold);min-width:2.5em}
.chg{border-left:3px solid var(--line2);padding:2px 0 2px 16px;margin:16px 0}
.chg h3{font-size:1rem;margin:0 0 4px}.chg h3 small{color:var(--mute);font-weight:500}
.chg ul{margin:.2em 0;padding-left:1.1em}.chg li{margin:.3em 0;color:var(--fg)}
.chg li .ct{font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--teal);margin-right:6px}
.issue{border-left:3px solid var(--gold);padding:4px 0 4px 16px;margin:14px 0}
.issue h3{font-size:1rem;margin:0 0 4px}.issue p{margin:0;color:var(--mute)}
.issue .st{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);margin-left:8px}
.quick{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media (max-width:860px){.quick{grid-template-columns:1fr 1fr}}@media (max-width:520px){.quick{grid-template-columns:1fr}}
.intro{display:block;width:100%;max-width:880px;height:auto;margin:16px 0 22px;border-radius:18px;border:1px solid var(--line);background:#070b18}
.quick li{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:16px;position:relative;animation:qpulse 12s infinite}
.quick li:nth-child(2){animation-delay:2s}.quick li:nth-child(3){animation-delay:4s}.quick li:nth-child(4){animation-delay:6s}.quick li:nth-child(5){animation-delay:8s}.quick li:nth-child(6){animation-delay:10s}
@keyframes qpulse{0%,14%{border-color:rgba(240,187,92,.9);box-shadow:0 0 26px rgba(240,187,92,.25)}18%,100%{border-color:var(--line);box-shadow:none}}
@media (prefers-reduced-motion:reduce){.quick li,.mock .caret{animation:none}}
.quick .n{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--gold);color:#070b18;font-weight:700;font-size:.9rem;margin-right:8px}
.quick b{font-size:1rem}.quick p{margin:.5em 0 0;color:var(--mute);font-size:.9rem}
.mock{margin-top:12px;border-radius:12px;background:#0a1226;border:1px solid var(--line2);padding:10px;font-size:.78rem;min-height:92px;overflow:hidden}
.mock .mbar{display:block;height:8px;border-radius:5px;background:rgba(110,160,255,.25);margin:6px 0}
.mock .row{display:flex;align-items:center;gap:8px;padding:5px 7px;border:1px solid var(--line);border-radius:8px;margin:5px 0;color:var(--fg)}
.mock .row.fy{border-color:var(--gold);box-shadow:inset 4px 0 0 var(--gold)}
.mock .bt{display:inline-block;padding:4px 10px;border-radius:7px;background:var(--gold);color:#070b18;font-weight:700}
.mock .chat{color:var(--fg)}.mock .chat i{font-style:normal;color:var(--teal)}
.mock .caret{display:inline-block;width:7px;height:1em;background:var(--fg);vertical-align:-2px;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.mock .slots{display:grid;grid-template-columns:repeat(6,1fr);gap:5px;margin-top:6px}.mock .slots span{aspect-ratio:1;border-radius:7px;border:1px solid var(--line2);background:#0f1730}
.mock .slots span.on{border-color:var(--gold);background:radial-gradient(circle,rgba(240,187,92,.5),rgba(15,23,48,.9));box-shadow:0 0 12px rgba(240,187,92,.4)}
.mock .key{display:inline-block;border:1px solid var(--line2);border-bottom-width:3px;border-radius:7px;padding:4px 10px;font-weight:700;margin-right:6px}
/* 5.3.0 revamp: two glowing calls, tabs, trust certificate, player quotes */
.btn.big{padding:16px 30px;font-size:1.08rem;border-radius:15px}
.btn.dlg{background:linear-gradient(135deg,#ffd27e,#f0bb5c 55%,#e0a23c);border-color:transparent;color:#070b18;font-weight:700;animation:gpulse 3.2s ease-in-out infinite}
.btn.dlg:hover{background:#ffd27e}
@keyframes gpulse{0%,100%{box-shadow:0 0 22px rgba(240,187,92,.30)}50%{box-shadow:0 0 44px rgba(240,187,92,.60)}}
.btn.rep{position:relative;color:#fff;font-weight:700;border:0;background:linear-gradient(120deg,#2c6bff,#45b1ff 45%,#9a7cf6);background-size:200% 200%;animation:rshift 6s ease infinite,rpulse 2.6s ease-in-out infinite}
.btn.rep:hover{filter:brightness(1.1)}
.btn.rep .dot{width:9px;height:9px;border-radius:50%;background:#62dc8c;box-shadow:0 0 0 0 rgba(98,220,140,.7);animation:rdot 1.8s infinite}
@keyframes rshift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
@keyframes rpulse{0%,100%{box-shadow:0 0 22px rgba(69,177,255,.35)}50%{box-shadow:0 0 46px rgba(154,124,246,.65)}}
@keyframes rdot{0%{box-shadow:0 0 0 0 rgba(98,220,140,.7)}70%{box-shadow:0 0 0 10px rgba(98,220,140,0)}100%{box-shadow:0 0 0 0 rgba(98,220,140,0)}}
@media (prefers-reduced-motion:reduce){.btn.dlg,.btn.rep,.btn.rep .dot{animation:none}}
.links a.rp{color:#fff;background:linear-gradient(120deg,#2c6bff,#9a7cf6);box-shadow:0 0 18px rgba(69,177,255,.35)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:10px 0 18px}
.tabs button{border:0;background:none;color:var(--mute);font:600 .98rem Poppins,sans-serif;padding:12px 16px;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-1px;min-height:44px}
.tabs button[aria-selected="true"]{color:var(--fg);border-bottom-color:var(--gold)}
.tabs button:hover{color:var(--fg)}
.tabs button:focus-visible{outline:2px solid var(--teal);outline-offset:2px;border-radius:8px}
.cert{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:center;border-color:rgba(240,187,92,.45);background:linear-gradient(135deg,rgba(240,187,92,.10),rgba(15,23,48,.9) 55%)}
.cert svg{width:150px;height:150px;filter:drop-shadow(0 0 24px rgba(240,187,92,.35))}
@media (max-width:640px){.cert{grid-template-columns:1fr;justify-items:center;text-align:center}}
.quotes{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px}
@media (max-width:860px){.quotes{grid-template-columns:1fr}}
.quotes blockquote{margin:0;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px}
.quotes blockquote p{margin:0 0 10px;color:var(--fg)}.quotes cite{font-style:normal;color:var(--mute);font-size:.85rem}
.quotes blockquote::before{content:"“";display:block;font-size:2.2rem;line-height:1;color:var(--gold)}
.howto{list-style:none;counter-reset:h;margin:0;padding:0}
.howto li{counter-increment:h;position:relative;padding:12px 0 12px 46px;border-top:1px solid var(--line)}.howto li:first-child{border-top:0}
.howto li::before{content:counter(h);position:absolute;left:0;top:12px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--gold);color:#070b18;font-weight:700}
.howto li>b{display:block}.howto li>span{color:var(--mute);font-size:.94rem}
.tip{border-left:3px solid var(--teal);padding:4px 0 4px 14px;margin:12px 0;color:var(--fg)}
.rfile{display:block;border:2px dashed var(--line2);border-radius:16px;padding:22px;text-align:center;cursor:pointer;color:var(--mute)}
.rfile:hover{border-color:var(--teal)}.rfile input{display:block;margin:10px auto 0;color:var(--fg)}
</style>'''

# 5.3.0 (Ron1n, 21 Dec 2026: "much cleaner"): four links + Download; Report has its own glow
REVIEW_LIVE = os.path.exists(os.path.join(HERE, 'REVIEW_LIVE'))   # 5.5: the review page is linked only after Ron1n's yes
NAV = [('Classes', '/classes.html')] + ([('Review', '/review.html')] if REVIEW_LIVE else []) + [('Report', '/report.html'), ('Guide', '/guide.html')]

JS = '''<script>
(function(){var r=document.documentElement,b=document.getElementById('menuBtn'),c=document.getElementById('menuClose'),bg=document.getElementById('drawerBg'),d=document.getElementById('drawer');
function set(o){r.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o?'true':'false');d.setAttribute('aria-hidden',o?'false':'true');}
b.addEventListener('click',function(){set(true);c.focus();});c.addEventListener('click',function(){set(false);b.focus();});bg.addEventListener('click',function(){set(false);});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false);});
document.querySelectorAll('[data-copy]').forEach(function(x){x.addEventListener('click',function(){
 var box=document.getElementById(x.getAttribute('data-copy'));var t=box.textContent.replace(x.textContent,'').trim();
 var done=function(){x.textContent='Copied';setTimeout(function(){x.textContent='Copy';},1500);};
 if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){});}else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');done();}catch(e){}a.remove();}
});});
// 5.3.0 tabs: <div class="tabs" role="tablist"> buttons with aria-controls; #hash opens a tab
document.querySelectorAll('.tabs[role=tablist]').forEach(function(tl){var bs=tl.querySelectorAll('button[role=tab]');
 function open(b,push){bs.forEach(function(x){var on=x===b;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});if(push)history.replaceState(null,'','#'+b.dataset.h);}
 bs.forEach(function(b,i){b.addEventListener('click',function(){open(b,true);});b.addEventListener('keydown',function(e){var k=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(k){var n=bs[(i+k+bs.length)%bs.length];n.focus();open(n,true);}});});
 var h=location.hash.slice(1),hit=null;bs.forEach(function(b){if(b.dataset.h===h)hit=b;});
 if(!hit&&h){var el=document.getElementById(h),pn=el&&el.closest('[role=tabpanel]');if(pn)bs.forEach(function(b){if(b.getAttribute('aria-controls')===pn.id)hit=b;});}
 open(hit||bs[0],false);if(hit&&!hit.dataset.h!==h){var e2=document.getElementById(h);if(e2&&e2.getAttribute('role')!=='tabpanel')setTimeout(function(){e2.scrollIntoView();},0);}});
})();
</script>'''


def page(path, title, desc, body, active='', extra_head=''):
    url = 'https://ron1n.cc' + ('/' if path == 'index.html' else '/' + path)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><meta name="robots" content="index,follow">
<link rel="icon" type="image/png" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Poppins-Medium.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="{url}"><meta property="og:site_name" content="Ronin - GSE SUITE"><meta property="og:image" content="https://ron1n.cc/assets/og.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://ron1n.cc/assets/og.png"><meta name="theme-color" content="#070b18"><meta name="author" content="Ron1n90c (Ron1n)"><meta name="copyright" content="(c) 2026 Ron1n90c (Ron1n). All rights reserved." data-p="RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A">
{extra_head}{CSS.replace('</style>', '@font-face{font-family:Marcellus;src:url(/assets/fonts/Marcellus.woff2) format("woff2");font-display:swap}' + SN.CSS + '</style>')}
</head>
<body>
{SN.nav(globals(), path, active)}
{body}
<script src="/assets/fx.js?v=2" defer></script>
<footer><div class="wrap foot">
  <div><a class="logo" href="/" style="display:flex"><img src="/assets/logo-256.png" alt="" width="30" height="30">RONIN</a>
    <p>Free GSE macros for World of Warcraft, Retail and WoW: Forever. Made by Ron1n, tested every week.</p>
    <p>© 2026 Ron1n90c (Ron1n). All rights reserved. Free to play; not free to copy, resell or publish under another name. <a href="/copyright.html" style="display:inline;color:var(--teal)">Copyright and license</a>.</p></div>
  <div><h4>Ronin</h4><a href="/classes.html">Classes</a><a href="/retail.html">Retail</a><a href="/forever.html">WoW: Forever</a><a href="/guide.html">Guide</a><a href="/about.html">About Ron1n</a></div>
  <div><h4>Your reports</h4><a href="/report.html">Send a report</a><a href="/tools.html">Ronin Tools</a><a href="/learned.html">What we fixed</a><a href="/known-issues.html">Known issues</a></div>
  <div><h4>Links</h4><a href="{CF}" target="_blank" rel="noopener">CurseForge</a><a href="{KOFI}" target="_blank" rel="noopener">Ko-fi</a><a href="{PATREON}" target="_blank" rel="noopener">Patreon</a><a href="{GSEU}" target="_blank" rel="noopener">GSE United</a><a href="/downloads/Ronin.zip" download>Download V{VERSION}</a></div>
</div><div class="wrap" style="margin-top:18px;font-size:.78rem">World of Warcraft® and Blizzard Entertainment® are trademarks or registered trademarks of Blizzard Entertainment, Inc. Ronin is not affiliated with or endorsed by Blizzard Entertainment. GSE is a separate add-on by its own authors. Ronin is AI-assisted: <a href="/about.html#ai" style="display:inline;color:var(--teal)">how it is made</a>. Poppins font: SIL Open Font License.</div></footer>
<div class="drawer-bg" id="drawerBg"></div>
<aside class="drawer" id="drawer" aria-hidden="true" aria-label="Menu"><div class="head"><a class="logo" href="/"><img src="/assets/logo-256.png" alt="" width="30" height="30">RONIN</a><button class="menu-btn" style="display:block;margin:0" id="menuClose" type="button" aria-label="Close menu">✕</button></div>{SN.drawer(globals(), path)}</aside>
{JS}{SN.JS}
</body></html>
'''


def roles_of(c):
    roles = sorted({r for r, _ in c[4] + c[5]}, key=[T, D, H].index)
    return ' · '.join(roles)


def roles_list(rows):
    cls = {T: 't', D: 'd', H: 'h'}
    return '<ul class="roles">' + ''.join(f'<li><b class="{cls[r]}">{r}</b> {t}</li>' for r, t in rows) + '</ul>'


GET = f'''<section><div class="panel center">
  <span class="eyebrow">Free, always</span><h2>Ready in two minutes</h2>
  <p class="lede">Install GSE and Ronin, type <kbd>/ronin</kbd>, pick your world and role, import. One click on Update keeps it current.</p>
  <div class="cta"><a class="btn primary" href="/downloads/Ronin.zip" download>Download Ronin V{VERSION}</a><a class="btn" href="{CF}" target="_blank" rel="noopener">CurseForge</a></div>
</div></section>'''


def tabs(name, items):
    """5.3.0: accessible tabs. items = [(hash, label, html)]"""
    bt = ''.join(f'<button type="button" role="tab" id="t-{name}-{h}" data-h="{h}" aria-controls="p-{name}-{h}" aria-selected="false">{lab}</button>' for h, lab, _ in items)
    ps = ''.join(f'<div role="tabpanel" id="p-{name}-{h}" aria-labelledby="t-{name}-{h}" hidden>{body}</div>' for h, _, body in items)
    return f'<div class="tabs" role="tablist" aria-label="{name}">{bt}</div>{ps}'


CERT_SVG = ('<svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd27e"/><stop offset="1" stop-color="#c98a2b"/></linearGradient></defs>'
            '<path d="M60 6l12 9 15-2 6 14 14 6-2 15 9 12-9 12 2 15-14 6-6 14-15-2-12 9-12-9-15 2-6-14-14-6 2-15-9-12 9-12-2-15 14-6 6-14 15 2z" fill="url(#cg)"/>'
            '<circle cx="60" cy="60" r="34" fill="#0f1730" stroke="#f0bb5c" stroke-width="2"/>'
            '<path d="M45 61l10 10 21-22" fill="none" stroke="#f0bb5c" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            '<text x="60" y="88" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="8" fill="#f0bb5c" letter-spacing="1.5">RONIN</text></svg>')
# 5.3.0 (Ron1n, 21 Dec 2026): kind words players wrote about Ronin. No player names (anonymous, as they posted them).
QUOTES = [
    ('Tested it out today and it\'s working as intended, I haven\'t seen any seal hangs or any input lags. The add-on is great for controller users like myself. Keep up the good work!', 'Paladin player on a controller · CurseForge'),
    ('Still working amazing.', 'Feral Druid player, level 39 · WoW: Forever community forum'),
    ('Really big improvements on both worlds.', 'Tester of the 4.6 betas · Retail + WoW: Forever'),
]


def trust():
    q = ''.join(f'<blockquote><p>{esc(t)}</p><cite>{esc(w)}</cite></blockquote>' for t, w in QUOTES)
    return (f'<section id="trusted"><div class="panel cert">{CERT_SVG}<div><span class="eyebrow" style="color:var(--gold)">Trusted by players</span>'
            f'<h2>Checked spell by spell, every release</h2><p class="mute">16,000+ downloads. Every Ronin macro is played in Ronin Simulation and checked step by step, '
            f'at every level range, against the last good version before it ships. Real player reports and combat logs decide what changes next.</p>'
            f'<p class="ver">{N_SEQ} macros · {N_VER} versions tested · release {VERSION} ({UPDATED})</p></div></div><div class="quotes">{q}</div></section>')


SAID = [   # real reports; no names. (who, their words, when, what we did, result)
    ('Balance Druid, on Christmas Eve', 'In all string Null is red not work.', 'Fixed the same day', 'He was right. In 223 seconds his combat log had one Moonfire, and it showed a mistake in our simulator. The DoTs of all Retail classes come back by themselves now. Out in 5.6.1.'),
    ('Subtlety Rogue, on Christmas Eve', 'You must be on stealth mode.', 'Fixed the same day', 'Shadowstrike was pressed outside Stealth too. Now only in Stealth and Shadow Dance. Out in 5.6.0, two hours after the report.'),
    ('Marksmanship Hunter', 'A lot of procs missing on the AoE rotation.', 'Fixed in 1 day', 'The combat log showed that our simulator misread one macro condition. All touched macros were searched again.'),
    ('Protection Paladin', '\u2026 a logging issue or a sequence issue?', 'Fixed the same day', 'The macro was fine, our log named the wrong spell. Now it knows what every spell costs.'),
]


def said():
    line = [('23 December, 11:35', 'Report sent', 'Ten seconds: /ronin report, copy, paste.'), ('Two hours later', 'Found the reason', 'Eclipse and Convoke stopped the presses, and our simulator had missed it. We fixed both.'),
            ('Before 17:00', '5.4.2 for everyone', 'Arms, Protection and four healers got better too.'), ('20:11', 'The answer from the game', 'Presses lost on Eclipse: from 15 in 100 to 1 in 100. Grazie mille!')]
    t = ''.join(f'<li><small>{a}</small><b>{b}</b><span>{esc(c)}</span></li>' for a, b, c in line)
    c = ''.join(f'<div class="sfix"><small>{esc(w)}</small>{chr(60) + 'q>' + esc(q) + '</q>' if q else ''}<b>{esc(f)}</b><span>{esc(h)}</span></div>' for w, q, f, h in SAID)
    return f'''<section id="fixed" class="said"><h2 class="big1">You said, we fixed.</h2><p class="lede">Every report is read. These are real ones, from players like you.</p>
<div class="story"><div><small>Balance Druid, plays in Italian</small><q>In single target the macro blocks.</q></div><ol>{t}</ol></div><div class="sfixes">{c}</div>
<div class="cta"><a class="btn rep big" href="/report.html"><span class="dot"></span>What should we fix next?</a><a class="btn big" href="/learned.html">See everything we fixed</a></div></section>'''


SAID_CSS = '''<style>
@font-face{font-family:Marcellus;src:url(/assets/fonts/Marcellus.woff2) format("woff2");font-display:swap}
.said{padding:64px 0 40px}.said .big1{font:400 clamp(2.4rem,6vw,4rem)/1.05 Marcellus,Georgia,serif;letter-spacing:0;color:#fff;margin:0 0 .25em}
.said small{display:block;color:var(--gold);font-weight:600;font-size:.92rem}.said q{display:block;quotes:"\\201C" "\\201D";font:400 clamp(1.5rem,3.4vw,2.3rem)/1.2 Marcellus,Georgia,serif;color:#fff;margin:.2em 0}
.story{position:relative;margin:34px 0 26px;padding:38px 36px 34px;border-radius:24px;overflow:hidden;isolation:isolate;background:#0f1730}.story::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,#0f1730 30%,rgba(15,23,48,.66)),url(/assets/scenes/druid.webp) 100% 40%/auto 210%;transition:transform 1.2s cubic-bezier(.2,.7,.2,1);transform:scale(1.02)}.story:hover::before{transform:scale(1.07)}
.story ol{list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;position:relative}.story ol::before{content:"";position:absolute;left:0;right:0;top:7px;height:2px;background:linear-gradient(90deg,var(--teal),var(--gold))}
.story li{position:relative;padding-top:30px}.story li::before{content:"";position:absolute;left:0;top:0;width:16px;height:16px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 5px #0f1730,0 0 22px var(--gold);transition:transform .2s}.story li:hover::before{transform:scale(1.35)}.story li b{display:block;color:#fff;font-size:1.08rem}.story li span{color:#c9d6f0}
.sfixes{display:grid;grid-template-columns:repeat(3,1fr);gap:34px;margin:36px 0 30px}.sfix q{font-size:1.45rem}.sfix b{display:block;color:var(--green);margin:.5em 0 .1em}.sfix span{color:var(--mute)}
@media (max-width:860px){.story{padding:28px 22px}.story::before{background:linear-gradient(180deg,rgba(15,23,48,.72),#0f1730 60%),url(/assets/scenes/druid.webp) 60% 0/auto 320px no-repeat}.story ol{grid-template-columns:1fr;gap:20px}.story ol::before{left:7px;right:auto;top:0;bottom:20px;width:2px;height:auto;background:linear-gradient(var(--teal),var(--gold))}.story li{padding:0 0 0 36px}.sfixes{grid-template-columns:1fr;gap:26px}}
@media (prefers-reduced-motion:reduce){.story::before,.story li::before{transition:none}}
</style>'''


# ---------------- pages ----------------

def home():
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "SoftwareApplication", "name": "Ronin - GSE SUITE", "alternateName": ["Ronin GSE macros", "Ronin WoW macros"],
         "applicationCategory": "GameApplication", "operatingSystem": "Windows, macOS", "url": "https://ron1n.cc/",
         "downloadUrl": CF, "softwareVersion": VERSION, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "description": "Free World of Warcraft GSE macros: Tank, DPS and Heal sequences for Retail (Midnight) and WoW: Forever, with Mythic+, Raid, Delve, Beginner and Leveling versions and a one-click installer.",
         "author": {"@type": "Person", "name": "Ron1n", "url": "https://ron1n.cc/about.html"}},
        {"@type": "WebSite", "name": "Ronin - GSE SUITE", "url": "https://ron1n.cc/"}]}
    # 5.3.0 (Ron1n, 21 Dec 2026): a cleaner home: two calls (Download + Report), then only what a player needs
    body = f'''<header class="hero"><div class="wrap hero-grid">
  <div class="hero-art"><img src="/assets/logo.webp" alt="Ronin - GSE SUITE logo" width="640" height="640" fetchpriority="high"></div>
  <div class="txt">
    <a class="rust" href="#galaxy" style="text-decoration:none">Powered by Rust</a>
    <h1>One add-on.<br><span class="gold glow">Two worlds.</span></h1>
    <p class="lede">Tank, DPS and Heal macros for <b>Retail (Midnight)</b> and <b>WoW: Forever</b>, and now <b class="gold">PvP</b> on Forever. One key, every class, always free.</p>
    <p class="first"><b>The first GSE add-on with its own simulator, powered by Rust.</b><small>As far as we know.</small></p>
    <div class="cta"><a class="btn big dlg" href="/downloads/Ronin.zip" download>Download V{VERSION}</a><a class="btn big rep" href="/report.html"><span class="dot"></span>Send a report</a></div>
    <p class="ver">Retail pack {RET} · Forever pack {FORE} · updated {UPDATED} · needs <b>GSE</b> · also on <a href="{CF}" target="_blank" rel="noopener">CurseForge</a></p>
    {BADGE}
  </div>
</div></header>
{GB.home([(c[0], c[1], c[2]) for c in CLASSES], N_SEQ)}
<main class="wrap">
<section style="padding:10px 0 6px"><div class="panel pvpb"><img src="/assets/swords.svg" alt="Two crossed swords" width="150" height="150"><div><span class="eyebrow">New in 5.6</span><h2>PvP for <span class="gold">WoW: Forever</span></h2>
<p class="lede">21 macros, one for every damage spec, level 10 to 60. For battlegrounds, duels and world PvP.</p>
<p class="mute">Our first PvP version: played thousands of times in our simulator, now it needs real battlegrounds. Your log makes it better, and your name is removed first.</p>
<div class="cta" style="justify-content:flex-start"><a class="btn big pv" href="/classes.html#PvP">See the PvP macros</a><a class="btn big" href="/tools.html">Send a battleground log</a></div></div></div></section>
<section id="hol" hidden style="padding-top:6px"><div class="panel hol"><h2>Happy holidays, <span class="gold">Azeroth!</span></h2>
<p class="lede">Ronin wishes you and the people you love happy holidays and a wonderful new year. Thank you for every fight, every report and every kind word this year.</p>
<p class="mute">We take a short break with our families. Your reports still count: every one is read before the next release.</p>
<div class="cta" style="justify-content:flex-start"><a class="btn rep" href="/report.html"><span class="dot"></span>Send a report</a></div></div></section>
<section style="padding-top:6px"><div class="stats">
  <div class="stat"><b>{N_SEQ}</b><span>macros</span></div><div class="stat"><b>{N_VER}</b><span>versions tested</span></div>
  <div class="stat"><b>12</b><span>classes</span></div><div class="stat"><b>Free</b><span>always</span></div>
</div></section>
{said()}
<section><span class="eyebrow">How it works</span><h2>Three steps, then just play</h2>
<div class="grid3">
  <div class="panel feat"><h3><span class="gold">1</span> Install</h3><p>GSE and Ronin, then type <kbd>/ronin</kbd> and press <b>Quick Start</b>: it picks the macro for your character.</p></div>
  <div class="panel feat"><h3><span class="teal">2</span> Import and bind</h3><p>One click imports it, one key plays it. One button is enough: Shift, Ctrl and Alt are optional.</p></div>
  <div class="panel feat"><h3><span class="green">3</span> Play, then tell us</h3><p><kbd>/ronin report</kbd> after a few fights, pasted on <a href="/report.html">ron1n.cc/report</a>. Anonymous.</p></div>
</div>
<div class="cta"><a class="btn" href="/classes.html">Find your class</a><a class="btn" href="/guide.html#quick">&#9654; 30-second video</a></div></section>
{trust()}
<section><div class="panel new"><span class="eyebrow" style="color:var(--gold)">New in {VERSION}</span><h2 style="margin-bottom:.3em">A repair for Retail, thanks to you</h2>
<ul>
  <li><b>We are sorry</b>: in many Retail macros the DoTs came once per target and never again. Now they come back by themselves.</li>
  <li><b>Healers too</b>: Lifebloom after every Swiftmend, Flame Shock renewed.</li>
  <li><b>Paladin</b>: Hammer of Wrath at the right moment, no lost presses during Avenging Wrath.</li>
  <li><b>Delve and Beginner</b>: the defensive spell is back in every version.</li>
  <li><b>Shift, Ctrl and Alt</b>: the same keys in many more steps.</li>
  <li><b>Still new in 5.6</b>: PvP for WoW: Forever, 21 macros.</li>
  <li><b>A player's <a href="/report.html#log">combat log</a> showed us the reason.</b> 5 minutes of yours can do the same. Thank you!</li>
</ul><p class="ver"><a href="/learned.html">Everything we fixed</a> · <a href="/known-issues.html">Known issues</a></p></div></section>
<section id="proof">@@PROOF@@</section>
<section id="simulation"><div class="panel sim"><span class="rust">Powered by Rust</span><h2>Played before you play it</h2>
<p class="lede">Every macro runs in our own combat simulator before you get it: how a key press really plays in game, cooldowns, rage, energy and mana, calibrated on real combat logs. In 5.4 we rebuilt it in Rust, a very fast programming language.</p>
<video class="intro" style="margin-left:auto;margin-right:auto" src="/assets/ronin-rust.mp4" poster="/assets/ronin-rust.jpg" controls playsinline preload="none" width="1280" height="720" aria-label="Ronin film, 23 seconds, with music: one key press, 10.8 million simulated fights, our simulator in Rust about 50 times faster, the /ronin window"></video>
<div class="facts"><div><b>50 times</b><span>faster than our old simulator</span></div><div><b>10 million</b><span>fights in one search for WoW: Forever</span></div><div><b>1,920</b><span>fights compared, old and new: 0 differences</span></div></div>
<p>It tries thousands of step orders for one macro and keeps a new one only when it plays better. For Retail, SimulationCraft measures the damage. And your combat logs keep it honest: a hunter's log showed us where our simulator was wrong, and dozens of macros are better for it.</p>
<div class="cta" style="margin-top:6px"><a class="btn" href="/classes.html">See your class</a><a class="btn" href="/tools.html">Ronin Tools</a></div></div></section>
<section><div class="panel"><div class="about-grid">
  <img class="portrait" src="/assets/ron1n.webp" alt="Ron1n, creator of Ronin" width="640" height="640" loading="lazy">
  <div><span class="eyebrow">The person behind Ronin</span><h2>Hi, I'm Ron1n.</h2>
  <p class="lede">A father, a nurse in an operating room and a tank at heart. Ronin started as my own project and grew from one simple wish: to help every player enjoy Azeroth.</p>
  <div class="cta" style="justify-content:flex-start"><a class="btn" href="/about.html">Read my story</a></div></div>
</div></div></section>
<section><div class="panel center"><span class="eyebrow">Support</span><h2>Like the macros?</h2>
<p class="lede">Everything stays free. If Ronin helps you, you can support the updates.</p>
<div class="cta"><a class="btn" href="{KOFI}" target="_blank" rel="noopener">Ko-fi</a><a class="btn" href="{PATREON}" target="_blank" rel="noopener">Patreon</a></div></div></section>
</main>'''
    return page('index.html', 'Ronin - GSE SUITE · Free WoW GSE Macros',
                'Free WoW GSE macros: Tank, DPS and Heal for Retail (Midnight) and WoW: Forever. One add-on, easy installer, tested every release.',
                body.replace('@@PROOF@@', PB.block()) + PB.JS, '', f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' + SAID_CSS + PB.CSS + GB.CSS)


def retail():
    body = f'''<main class="wrap">
<header class="phead"><span class="eyebrow" style="color:var(--retail)">Retail · Midnight</span><h1>GSE macros for Retail</h1>
<p class="lede">Every tank and healer of Midnight and DPS for eleven classes. Each macro comes in five versions, for both hero trees, built on the build it was made for.</p></header>
<section><div class="grid3">
  <div class="panel"><h3 style="color:var(--retail)">Tank</h3><p class="mute">Blood Death Knight, Vengeance Demon Hunter, Guardian Druid, Brewmaster Monk, Protection Paladin, Protection Warrior.</p></div>
  <div class="panel"><h3 style="color:var(--violet)">DPS</h3><p class="mute">Death Knight, Demon Hunter (incl. Devourer), Druid, Hunter, Mage, Monk, Paladin, Rogue, Shaman, Warlock, Warrior. Single target + a separate AoE macro.</p></div>
  <div class="panel"><h3 style="color:var(--heal)">Heal</h3><p class="mute">Mistweaver, Holy Paladin, Restoration Druid, Restoration Shaman: Heal single target, Heal AoE and a Damage macro for solo and Delves.</p></div>
</div></section>
<section><h2>Five versions, one key</h2><div class="panel"><table class="kv">
  <tr><td><b class="gold">Mythic+</b></td><td class="mute">Cooldowns from the second step, made for keys.</td></tr>
  <tr><td><b class="gold">Raid</b></td><td class="mute">Cooldowns early, keeps your target.</td></tr>
  <tr><td><b class="gold">Delve</b></td><td class="mute">Cooldowns early and one defensive, for solo play.</td></tr>
  <tr><td><b class="gold">Beginner</b></td><td class="mute">A calmer rotation to learn the class.</td></tr>
  <tr><td><b class="gold">Leveling</b></td><td class="mute">Uses spells as they unlock while you level.</td></tr>
</table></div></section>
<section><div class="grid2">
  <div class="panel"><h3>Talents included</h3><p class="mute">Press <b>Talents</b> next to a macro in <kbd>/ronin</kbd>: Mythic+, Delve, Raid and Leveling strings for your hero tree, ready to copy and import. <kbd>/ronin check</kbd> tells you whether your talents fit.</p></div>
  <div class="panel"><h3>Keys</h3><table class="kv"><tr><td><kbd>Shift</kbd></td><td class="mute">heal (healers: heal the friend under your mouse, otherwise you)</td></tr><tr><td><kbd>Ctrl</kbd></td><td class="mute">interrupt (healers: dispel)</td></tr><tr><td><kbd>Alt</kbd></td><td class="mute">crowd control</td></tr></table></div>
</div></section>
<section><h2>Choose your class</h2>{CP.cards(globals(), 'retail')}</section>
{GET}
</main>'''
    return page('retail.html', 'Retail GSE Macros (Midnight) · Tank, DPS, Heal · Ronin',
                'Free Retail (Midnight) GSE macros by Ronin: every tank and healer, DPS for eleven classes, Mythic+, Raid, Delve, Beginner and Leveling versions, talents included.',
                body, 'Retail', CP.CSS + '<script src="/assets/class.js?v=1" defer></script>')


def forever():
    body = f'''<main class="wrap">
<header class="phead"><span class="eyebrow" style="color:var(--gold)">WoW: Forever</span><h1>GSE macros for WoW: Forever</h1>
<p class="lede">Every class from level 1 to 60. One macro for every level: GSE switches to the steps of your level by itself, and Ronin marks the macro for your talent tree.</p></header>
<section><div class="grid3">
  <div class="panel"><h3 style="color:var(--retail)">Tank</h3><p class="mute">Protection Paladin, Protection Warrior, Bear Druid.</p></div>
  <div class="panel"><h3 style="color:var(--violet)">DPS</h3><p class="mute">Retribution Paladin, Arms and Fury Warrior, Cat and Balance Druid, Beast Mastery, Marksmanship and Survival Hunter, Elemental and Enhancement Shaman, Affliction, Demonology and Destruction Warlock, Arcane, Fire and Frost Mage, Shadow Priest, Assassination, Combat and Subtlety Rogue.</p></div>
  <div class="panel"><h3 style="color:var(--heal)">Heal</h3><p class="mute">Holy Paladin, Restoration Druid, Restoration Shaman, Holy Priest: a Heal macro for one friend and the group, plus a Damage macro.</p></div>
</div>
<div class="panel" style="margin-top:18px"><h3 class="gold">⚔️ PvP, new in 5.6</h3><p class="mute">One macro for every damage spec, for battlegrounds, duels and world PvP. Single target only, so your team's Polymorph, Sap and roots stay on. One macro from level 10 to 60. Your Insignia stays your press: wear it in the upper trinket slot.</p><p class="mute">It is our first PvP version. It is played thousands of times in our simulator, but real battlegrounds are different: <a href="/tools.html">open your combat log and send it</a>. Your name is removed first.</p></div></section>
<section><div class="grid2">
  <div class="panel"><h3>Level ranges</h3><table class="kv"><tr><td><b class="gold">1-10</b></td><td class="mute">your first spells</td></tr><tr><td><b class="gold">10-40</b></td><td class="mute">the core rotation</td></tr><tr><td><b class="gold">40-60</b></td><td class="mute">everything, including your big talents</td></tr></table>
  <p class="ver">Tanks and DPS get a single target and an AoE macro (Shadow Priest and Rogue: one macro). Every spell is a WoW: Forever spell, so it works in every client language.</p></div>
  <div class="panel"><h3>Keys</h3><table class="kv"><tr><td><kbd>Shift</kbd></td><td class="mute">heal</td></tr><tr><td><kbd>Ctrl</kbd></td><td class="mute">interrupt / stun</td></tr><tr><td><kbd>Alt</kbd></td><td class="mute">class extra</td></tr><tr><td>Rogue</td><td class="mute"><kbd>Shift</kbd> opener from Stealth · <kbd>Ctrl</kbd> Kick · <kbd>Alt</kbd> Evasion</td></tr><tr><td>Hunter</td><td class="mute"><kbd>Shift</kbd> Mend Pet · <kbd>Ctrl</kbd> Concussive Shot · <kbd>Alt</kbd> Freezing Trap</td></tr></table></div>
</div></section>
<section><h2>Choose your class</h2>{CP.cards(globals(), 'forever')}</section>
{GET}
</main>'''
    return page('forever.html', 'WoW: Forever GSE Macros · Level 1-60 · Ronin',
                'Free WoW: Forever GSE macros by Ronin: every class from level 1 to 60, tank, DPS, heal and PvP, single target and AoE, one macro for every level.',
                body, 'WoW: Forever', CP.CSS + '<script src="/assets/class.js?v=1" defer></script>')


def classes():
    return CP.classes_page(globals())


FAQ = [
    ('Do I have to use Shift, Ctrl and Alt?', 'No. One button is enough: press the Ronin macro again and again and it plays your rotation. Shift (heal), Ctrl (interrupt or crowd control) and Alt (a class extra) are there when you want them.'),
    ('What is a GSE macro?', 'GSE is a World of Warcraft add-on that plays a sequence of spells on one key, one spell per press. Ronin gives you ready sequences for your class: press one key and the rotation follows the priority.'),
    ('Does it work in Midnight?', 'Yes. The Retail pack is made for Midnight (12.x) and checked every week against the current class guides and Blizzard changes.'),
    ('And WoW: Forever?', 'Yes. Tank, DPS and Heal for every class from level 1 to 60, in the same add-on.'),
    ('Which talents should I use?', 'Press Talents next to your macro in /ronin and copy the string for your content (Mythic+, Delve, Raid or Leveling). /ronin check tells you if your talents fit the macro.'),
    ('My macro does nothing. Why?', 'Type /ronin log after a fight: it shows what the game refused, for example "Not enough rage", "Out of range" or "You can\'t do that yet" (a talent or level is missing). /ronin check shows which spells you still miss.'),
    ('WoW: Forever Feral Druid: how do I switch between Bear and Cat?', 'Put the Bear macro (RoninForever_Druid) and the Cat macro (RoninFDPS_Druid_Cat) on two buttons. You need no extra shapeshift key: press the button of the role you want and the macro puts you in that form by itself, Cat for damage, Bear for tanking or many mobs. Pressing the same button again never cancels your form.'),
    ('Will Update overwrite my own changes?', 'No. Update replaces only Ronin macros that changed. Your keybinds stay, and macros you edited yourself are marked "Edited by you" and left alone.'),
    ('Is Ronin free?', 'Always. On CurseForge and here on ron1n.cc. Support on Ko-fi or Patreon is welcome but never required.'),
]


def guide():
    faq = ''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    g_start = f'''<div><ol class="steps">
  <li><b>Install GSE, then Ronin</b><span>With the CurseForge app, or download the zip.</span></li>
  <li><b>Type <kbd>/ronin</kbd>, press Quick Start</b><span>Retail: your macro is imported right away. WoW: Forever: the macros of your class, the one of your talent tree ticked. Or choose world and role yourself.</span></li>
  <li><b>Look for "For you"</b><span>The gold mark shows the macro for your spec and hero tree.</span></li>
  <li><b>Import the talents</b><span>Press Talents, copy the string, import it in your talent window.</span></li>
  <li><b>Bind it in GSE</b><span>Put the macro on your bar and play.</span></li>
  <li><b>Check after a few fights</b><span><kbd>/ronin log</kbd> shows whether the game refused anything.</span></li>
</ol></div>
<div id="quick"><h2>30-second install</h2><p class="mute">Six steps, the same for Retail and WoW: Forever.</p>
<video class="intro" src="/assets/ronin-install-54.mp4" poster="/assets/ronin-install-54.jpg" controls muted playsinline preload="none" width="1280" height="720" aria-label="Ronin in 30 seconds: install GSE and Ronin, type /ronin, press Quick Start, copy the talents, bind the key and play"></video>
<ol class="quick">
  <li><span class="n">1</span><b>Install GSE + Ronin</b><p>CurseForge app or the zip, then log in.</p><div class="mock"><div class="row">GSE <span style="margin-left:auto" class="green">✓ enabled</span></div><div class="row">Ronin - GSE SUITE <span style="margin-left:auto" class="green">✓ enabled</span></div></div></li>
  <li><span class="n">2</span><b>Type /ronin</b><p>In the chat box.</p><div class="mock"><div class="chat"><i>[Say]:</i> /ronin<span class="caret"></span></div><span class="mbar" style="width:70%"></span><span class="mbar" style="width:45%"></span></div></li>
  <li><span class="n">3</span><b>Choose your role</b><p>Retail or WoW: Forever, then Tank, DPS or Heal.</p><div class="mock"><div class="row" style="justify-content:space-around"><span>Tank</span><span class="gold">DPS</span><span>Heal</span></div><div class="row fy">Your class <span style="margin-left:auto" class="gold">For you</span></div></div></li>
  <li><span class="n">4</span><b>Import</b><p>Tick the row with the gold "For you" mark, press Import.</p><div class="mock"><div class="row fy">☑ Your spec</div><div style="text-align:right;margin-top:8px"><span class="bt">Import Selected</span></div></div></li>
  <li><span class="n">5</span><b>Bind the key in GSE</b><p>Open GSE (<kbd>/gse</kbd>), put the Ronin macro on a key or your action bar.</p><div class="mock"><span class="key">1</span><span class="key">2</span><span class="key" style="border-color:var(--gold);color:var(--gold)">3</span><div class="slots"><span></span><span></span><span class="on"></span><span></span><span></span><span></span></div></div></li>
  <li><span class="n">6</span><b>Play</b><p>Press the key again and again. Hold <kbd>Shift</kbd> / <kbd>Alt</kbd> / <kbd>Ctrl</kbd> for the extras.</p><div class="mock"><div class="slots"><span class="on"></span><span class="on"></span><span class="on"></span><span></span><span></span><span></span></div><span class="mbar" style="width:88%;background:linear-gradient(90deg,#45b1ff,#f0bb5c)"></span></div></li>
</ol>
<p class="ver">Your class page shows the macro, the keys and the talents: <a href="/classes.html">Classes</a></p></div>
'''
    g_cmds = f'''<div><h2>Commands</h2><div class="panel"><table class="kv">
  <tr><td><code>/ronin</code></td><td class="mute">Opens the installer: import, Update, Talents.</td></tr>
  <tr><td><code>/ronin check</code></td><td class="mute">Your spells and talents against your Ronin macro. Works in every game language.</td></tr>
  <tr><td><code>/ronin talents</code></td><td class="mute">The talent strings for your macro, your hero tree first.</td></tr>
  <tr><td><code>/ronin log</code></td><td class="mute">What the game refused while your macro ran. <code>/ronin log off</code> turns it off.</td></tr>
  <tr><td><code>/ronin log reset</code></td><td class="mute"><b>Clears the log.</b> Use it after every update and before you send a report: the log counts until you clear it, so old errors from older versions disappear.</td></tr>
  <tr><td><code>/combatlog</code></td><td class="mute">The game's own combat log (on / off). Send the file on the <a href="/report.html#log">report page</a>: the best help for the simulator.</td></tr>
  <tr><td><code>/ronin log summary on</code></td><td class="mute">One chat line after each fight of 20 s or more: presses, how many went through, the most common error. Off by default.</td></tr>
  <tr><td><code>/ronin talents warn off</code></td><td class="mute">Turns off the line that tells you when your talents differ from your Ronin macro after a spec or talent change.</td></tr>
  <tr><td><code>/ronin report</code></td><td class="mute">The Report panel: anonymous report for ron1n.cc/report (report off / on: the weekly chat line).</td></tr>
  <tr><td><code>/ronin update</code></td><td class="mute">Updates every Ronin macro that has a new version.</td></tr>
  <tr><td><code>/ronin help</code></td><td class="mute">All commands in game.</td></tr>
</table></div></div>
'''
    g_help = f'''<div id="problems"><h2>Common problems</h2>
<details class="faq"><summary>"/ronin" says GSE is missing</summary><p>Ronin needs the GSE add-on. Install GSE, enable both add-ons in the add-on list and log in again.</p></details>
<details class="faq"><summary>My heal macro does not heal me</summary><p>Ronin heals the friend under your mouse, then your friendly target, then you. The last part needs the game option <b>Auto Self Cast</b> (Options, Combat). Ronin tells you once if it is off.</p></details>
<details class="faq"><summary>Which modifier key does what?</summary><p>The keys are in the macro description (GSE Notes) and on your class page here. Hold the key while you press the macro.</p></details>
<details class="faq"><summary>"You can't do that yet"</summary><p>The spell is not learned yet: a talent, a trainer rank or a higher level. Below max level some lines wait for you. <kbd>/ronin check</kbd> lists what you still miss.</p></details>
<details class="faq"><summary>Something feels wrong</summary><p>Type <kbd>/ronin report</kbd>, press Open my report, copy and paste it on the <a href="/report.html">report page</a> (anonymous) or in a CurseForge comment. <kbd>/ronin log</kbd> shows what the game refused. Open problems: <a href="/known-issues.html">Known issues</a>.</p></details>
</div>
<div><h2>Questions</h2>{faq}</div>
'''
    g_more = f'''<div><h2>Beta and release</h2><div class="grid2">
  <div class="panel"><h3 class="gold">Release, every week (Wednesday)</h3><p class="mute">The fully tested version for everyone, checked against the week's class changes.</p></div>
  <div class="panel"><h3 class="teal">Beta, during the week</h3><p class="mute">New features and fixes arrive first as a Beta. Want them early? Set Ronin to Beta in the CurseForge app.</p></div>
</div></div>
<div><div class="panel"><h2>Feedback</h2><p class="mute">Found a bug or have an idea? Type <kbd>/ronin report</kbd>, copy the box and paste it on the <a href="/report.html">report page</a> (anonymous). I read every one.</p>
<div class="cta"><a class="btn primary" href="{CF}" target="_blank" rel="noopener">Comment on CurseForge</a></div>
<h3 style="margin-top:18px">Share Ronin</h3>
<div class="copybox" id="share-text"><button type="button" data-copy="share-text">Copy</button>Ronin - GSE SUITE: free Tank, DPS and Heal macros for GSE, for Retail and WoW: Forever. One add-on, easy installer (/ronin), tested every week.
Download: https://ron1n.cc · CurseForge: {CF}</div></div></div>
'''
    body = f'''<main class="wrap"><header class="phead"><span class="eyebrow">Guide</span><h1>Start in two minutes</h1><p class="lede">Everything you need: install, first import, commands and answers.</p></header>
<section style="padding-top:6px">{tabs('guide', [('start', 'Start', g_start), ('commands', 'Commands', g_cmds), ('reports', 'Reports and combat logs', HOW), ('help', 'Problems and FAQ', g_help), ('more', 'Beta and sharing', g_more)])}</section>
</main>'''
    return page('guide.html', 'Guide & FAQ · How to use Ronin GSE Macros',
                'How to install and use Ronin GSE macros: first import, talents, /ronin check, /ronin log, /ronin report and answers to common questions.',
                body, 'Guide', f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')


def about():
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": {"@type": "Person", "name": "Ron1n",
          "url": "https://ron1n.cc/about.html", "image": "https://ron1n.cc/assets/ron1n.webp", "description": "Creator of Ronin - GSE SUITE, free World of Warcraft GSE macros.",
          "sameAs": [CF, KOFI, PATREON, GSEU]}}
    body = f'''<main class="wrap">
<section style="padding-top:44px"><div class="about-grid">
  <img class="portrait" src="/assets/ron1n.webp" alt="Ron1n, creator of Ronin" width="640" height="640">
  <div><span class="eyebrow">About me</span><h1>Hi, I'm <span class="gold glow">Ron1n</span>.</h1>
  <p class="lede">A father, a working man and a World of Warcraft player. Ronin is my project: free GSE macros, made with care, for everyone who loves Azeroth.</p>
  <p class="mute">Since December 2026 I am part of the GSE United Creator Team.</p>{BADGE}</div>
</div></section>
<section><div class="grid2">
  <div class="panel"><h2>Why I made Ronin</h2>
  <p>I know what it is like to have little time to play. After work and family, the hours in Azeroth are precious, and I wanted them to be fun, not a fight with a spreadsheet.</p>
  <p>So I built Ronin: a way for every player, casual or hardcore, to learn the rotation of their class and enjoy the game. It is also for players for whom many keys are hard, because of time, age or a disability. One key should be enough to play well.</p>
  <p class="quote">Ronin takes care of the rotation. Mechanics and positioning stay yours, and that is where you grow.</p></div>
  <div class="panel"><h2>How Ronin is made</h2>
  <p>Every sequence is written from scratch for Ronin and built on the talent build it is meant for. Before each release every macro runs in a simulation, every version on its own, and every class page shows the day it was tested.</p>
  <p>Every week (Wednesday morning, after the weekly maintenance) I check the latest class changes from Blizzard and Wowhead, for Retail and WoW: Forever, and update what changed. Your feedback from the CurseForge comments and the Ronin log goes straight into the next update.</p>
  <p>Ronin is and will stay free.</p></div>
</div></section>
<section id="story"><div class="panel"><span class="eyebrow">My story</span><h2>From one tank to everyone</h2>
<p>Ronin started as a personal project. As a tank player I always wanted to give my absolute best in every fight. At some point I thought: why keep this to myself? So I decided to share what I was building with everyone.</p>
<p>Step by step it grew. First tanks, then DPS, then healers. It all came from one simple wish: to help.</p>
<p>But Ronin was never meant to be just some sequences you import and you are done. I wanted something more: a simulator that gets as close as possible to how the game really works and how a real player actually presses buttons. Only then can the macros make you feel like you are truly performing at your best: smooth, strong and natural.</p>
<p class="quote"><b>P.S.</b> In real life I work as a nurse in a hospital operating room. Helping people is simply part of who I am.</p></div></section>
<section id="contact"><div class="panel center"><span class="eyebrow">Talk to Ronin</span><h2>Send your report</h2>
<p class="lede">Send your <kbd>/ronin report</kbd> and your combat log on the <a href="/report.html">Report page</a>, anonymous. Every real fight makes the simulator sharper, for your class and for everyone.</p>
<p class="mute">Ronin is made by one person in his free time. Kind words and honest feedback help a lot, so please keep it friendly. Thank you!</p>
<div class="cta"><a class="btn rep" href="/report.html">Report</a></div></div></section>
<section id="ai"><div class="panel ai"><span class="eyebrow">AI usage</span><h2>Made with AI, openly</h2>
<p class="lede" style="max-width:none">I'm one person, a father with a full-time job, and I want to give the community something big for free. That is only possible with AI. I use it as my team: it writes and reviews the code, builds the sequences from the current class guides and runs every macro through simulations. I decide how Ronin works, set the rules every macro must follow, test in game and read your feedback. I've been open about this from the start, and I always will be.</p>
</div></section>
<section><div class="grid3">
  <div class="panel feat"><h3><span class="gold">●</span>For everyone</h3><p>From your first level to Mythic+ keys, Retail and WoW: Forever.</p></div>
  <div class="panel feat"><h3><span class="teal">●</span>Honest</h3><p>Tested numbers are public, weak spots are named and fixed.</p></div>
  <div class="panel feat"><h3><span class="green">●</span>Free</h3><p>No paywall, no locked macros. Support is a thank-you, never a must.</p></div>
</div></section>
<section><div class="panel center"><span class="eyebrow">Support</span><h2>Help Ronin grow</h2>
<p class="lede">If Ronin saves you time, you can support the weekly updates. Every coffee keeps the macros up to date for everyone.</p>
<div class="cta"><a class="btn primary" href="{KOFI}" target="_blank" rel="noopener">Ko-fi</a><a class="btn" href="{PATREON}" target="_blank" rel="noopener">Patreon</a><a class="btn" href="{CF}" target="_blank" rel="noopener">CurseForge</a></div>
<p class="ver">Thank you for playing with Ronin. See you in Azeroth!</p></div></section>
</main>'''
    return page('about.html', 'About Ron1n · The creator of Ronin GSE Macros',
                'Meet Ron1n, the father and working man behind Ronin - GSE SUITE: free, tested World of Warcraft GSE macros for every player.',
                body, 'About', f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')


# 5.3.0 (Ron1n, 21 Dec 2026: "when I open a class I want its guide and what changed"): short class tips, per world
CLASS_TIPS = {
    'death-knight': [('Retail', 'Blood: the tank macro keeps Bone Shield up and spends runic power on Death Strike. Use the AoE macro of your DPS spec for 3 or more targets.')],
    'demon-hunter': [('Retail', 'Vengeance and Havoc / Devourer: one key for the rotation; the AoE macro for packs. Movement (Fel Rush, Infernal Strike) stays yours.')],
    'druid': [('WoW: Forever', 'Feral: put the Bear macro (RoninForever_Druid) and the Cat macro (RoninFDPS_Druid_Cat) on two buttons. Each one shifts you into its form by itself and never cancels it: Cat for damage, Bear when you take the hits or pull many mobs.'),
              ('WoW: Forever', 'Before level 20 the Cat macro casts Moonfire and Wrath; before the Bear Form quest (level 10) the Bear macro casts Wrath. "Not enough energy" or "Not enough rage" in the Ronin log is normal: the macro waits and goes on.'),
              ('Both', 'Restoration: the heal macro heals the friend under your mouse, then your friendly target, then you (game option Auto Self Cast).')],
    'hunter': [('WoW: Forever', 'Call your pet by hand before the pull. Shift Mend Pet, Ctrl Concussive Shot, Alt Freezing Trap. Melee shots (Raptor Strike, Mongoose Bite) are tried every few presses, so a press is never lost at range.'),
               ('WoW: Forever', 'Survival is a melee spec: stay close to your target.')],
    'mage': [('WoW: Forever', 'Fire Blast reaches only 20 yards. Ronin plays it where it does not block your Frostbolt or Fireball. Drink between pulls: Ronin Simulation now checks your mana at every level.')],
    'monk': [('Retail', 'Brewmaster keeps Keg Smash and the brews rolling; Windwalker has its own AoE macro. Mistweaver: heal the friend under your mouse.')],
    'paladin': [('WoW: Forever', 'Seals come by themselves: on the first press of a fight and again after every third Holy Strike. Judgement is in every step. Consecration stays on Alt.'),
                ('WoW: Forever', 'From level 1 the macro starts your melee swing by itself.'),
                ('Retail', 'Holy: heal the friend under your mouse, then your target, then you.')],
    'priest': [('WoW: Forever', 'Shadow: Mind Flay reaches 20 yards, so fight within 20 yards. Holy: the Heal macro heals the friend under your mouse; the Damage macro is for solo play.')],
    'rogue': [('Both', 'Shift = opener from Stealth. Poisons and Stealth stay yours. "Not enough energy" in the Ronin log is normal: the macro waits for energy.')],
    'shaman': [('WoW: Forever', 'Enhancement fights in melee and starts the swing by itself. Elemental: Flame Shock reaches 20 yards. Restoration: heal the friend under your mouse.')],
    'warlock': [('WoW: Forever', 'Summon your pet by hand. Life Tap stays yours (a macro cannot see your mana). Long fights: the Wand macros save mana.')],
    'warrior': [('WoW: Forever', 'Battle Shout comes by itself and again in long fights. Execute and Overpower are tried every few presses, so a press never waits on them. From level 1 the macro starts your melee swing.'),
                ('WoW: Forever', 'Protection keeps you in Defensive Stance.')],
}


def class_page(c):
    return CP.class_page(globals(), c)


VORDER = ['Mythic', 'Raid', 'Delve', 'Beginner', 'Leveling', 'Level 1-10', 'Level 10-40', 'Level 40-60']
CHECKED = (MAC or {}).get('date') or UPDATED


def esc(x):
    return html.escape(str(x))


def known_issues():
    items = (KI or {}).get('items', [])
    lis = ''.join(f'<div class="issue"><h3>{esc(i["title"])}<span class="st">{esc(i.get("status", "being checked"))}</span></h3><p>{esc(i["text"])}</p></div>' for i in items)
    if not lis: lis = '<p class="mute">Nothing open right now.</p>'
    body = (f'<main class="wrap">\n<header class="phead"><span class="eyebrow">Honest list</span><h1>Known issues</h1>\n'
            f'<p class="lede">What is open or being checked right now. Updated with every release (last: {esc((KI or {}).get("date", UPDATED))}).</p></header>\n'
            f'<section style="padding-top:8px"><div class="panel">{lis}</div></section>\n'
            f'<section><div class="panel"><h2>Found something?</h2><p class="mute">Type <kbd>/ronin report</kbd> in game, press Copy and paste it on our <a href="/report.html">report page</a> with one line about what happened: anonymous, and you can follow what happens with it. <kbd>/ronin log</kbd> shows what the game refused while your macro ran.</p>\n'
            f'<div class="cta"><a class="btn primary" href="/report.html">Send a report</a><a class="btn" href="{CF}" target="_blank" rel="noopener">Comment on CurseForge</a><a class="btn" href="/guide.html#problems">Common problems</a></div></div></section>\n</main>')
    return page('known-issues.html', 'Known issues · Ronin GSE macros', 'Open and checked issues of Ronin GSE macros, and how to report a problem with /ronin report.', body, '')


REPORT_JS = r"""<script>(function(){var f=document.getElementById('rf'),o=document.getElementById('ro'),b=document.getElementById('rb');
f.addEventListener('submit',function(e){e.preventDefault();var t=document.getElementById('rt').value.trim();
 if(t.length<40){o.innerHTML='<p class="err">Paste the whole text from <kbd>/ronin report</kbd> first.</p>';return;}
 b.disabled=true;b.textContent='Sending…';
 fetch('/api/report',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({text:t,what:document.getElementById('rw').value,website:document.getElementById('rh').value})})
 .then(function(r){return r.json().then(function(j){return [r.ok,j];});}).then(function(x){b.disabled=false;b.textContent='Send report';
  if(!x[0]){o.innerHTML='<p class="err">'+(x[1].error||'Something went wrong, please try again.')+'</p>';return;}
  var id=x[1].id;o.innerHTML='<div class="okbox"><p><b>Thank you!</b> '+(x[1].again?'This report was already sent: same code.':'Your report is in.')+'</p><p>Your code: <code class="big">'+id+'</code></p><p class="ver">Keep it to follow what happens: <a href="/status.html?id='+id+'">status of '+id+'</a>.</p></div>';f.reset();})
 .catch(function(){b.disabled=false;b.textContent='Send report';o.innerHTML='<p class="err">No connection. Please try again.</p>';});});})();</script>"""

STATUS_JS = r"""<script>(function(){var f=document.getElementById('sf'),i=document.getElementById('si'),o=document.getElementById('so');
var S={received:['Received','Your report is in the queue.'],checking:['Being checked','We are looking at it in Ronin Simulation.'],fixed:['Fixed','The fix is out.'],answered:['Answered','No macro change needed: see the note.']};
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function show(id){id=id.trim().toUpperCase();if(!/^[RL]-[A-Z0-9]{8}$/.test(id)){o.innerHTML='<p class="err">A code looks like R-AB12CD34 (report) or L-AB12CD34 (combat log).</p>';return;}
 o.innerHTML='<p class="mute">Looking…</p>';
 fetch('/api/report/'+id).then(function(r){return r.json();}).then(function(j){if(j.error){o.innerHTML='<p class="err">'+esc(j.error)+'</p>';return;}
  var order=['received','checking','fixed'],st=j.status||'received',k=order.indexOf(st);
  var steps=order.map(function(s,n){return '<li class="'+(n<=k||(st==='answered'&&n===0)?'on':'')+'">'+S[s][0]+'</li>';}).join('');
  o.innerHTML='<div class="okbox"><p><code class="big">'+esc(j.id)+'</code> · '+esc(j.world==='forever'?'WoW: Forever':'Retail')+(j.class?' · '+esc(j.class)+' '+esc(j.spec||''):'')+(j.log?'':' · Ronin '+esc(j.version||'?'))+' · sent '+esc((j.created||'').slice(0,10))+'</p>'
   +'<ol class="track">'+steps+'</ol><p><b>'+esc((S[st]||S.received)[0])+'</b>: '+esc((S[st]||S.received)[1])+(j.fixed_in?' Fixed in Ronin <b>'+esc(j.fixed_in)+'</b>: update with <kbd>/ronin</kbd>.':'')+'</p>'+(j.note?'<p class="ver">Note: '+esc(j.note)+'</p>':'')+'</div>';})
 .catch(function(){o.innerHTML='<p class="err">No connection. Please try again.</p>';});}
f.addEventListener('submit',function(e){e.preventDefault();history.replaceState(null,'','?id='+encodeURIComponent(i.value.trim()));show(i.value);});
var q=new URLSearchParams(location.search).get('id');if(q){i.value=q;show(q);}})();</script>"""

LOG_JS = r"""<script>(function(){
// 5.3.0: combat log upload. Everything happens in YOUR browser first: only your own lines are kept, every player name and
// player id becomes P1, P2..., then it is packed (gzip). Nothing leaves your computer before you press Send.
var $=function(i){return document.getElementById(i)};var file=null,me=null,players={};
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function lines(f,cb,done){var dec=new TextDecoder(),rd=f.stream().getReader(),rest='',seen=0;
 function pump(){rd.read().then(function(r){if(r.done){if(rest)cb(rest);done();return;}seen+=r.value.length;
  var t=rest+dec.decode(r.value,{stream:true}),a=t.split('\n');rest=a.pop();for(var i=0;i<a.length;i++)cb(a[i]);
  $('lp').textContent=Math.round(seen*100/f.size)+'%';pump();});}pump();}
var GR=/(Player-[0-9A-Fa-f]+-[0-9A-Fa-f]+),"([^"]*)"/g;
$('lf').addEventListener('change',function(){file=this.files[0];players={};me=null;$('lpick').hidden=true;$('lo').innerHTML='';
 if(!file)return;$('lst').hidden=false;$('lmsg').textContent='Reading your log…';
 lines(file,function(l){if(l.indexOf('SPELL_CAST_SUCCESS')<0)return;var m=l.match(/SPELL_CAST_SUCCESS,(Player-[0-9A-Fa-f]+-[0-9A-Fa-f]+),"([^"]*)",0x([0-9A-Fa-f]+)/);
  if(m){var p=players[m[1]]||(players[m[1]]={n:m[2],c:0,me:0});p.c++;if(parseInt(m[3],16)&1)p.me++;}},function(){
  // the game marks your own character: a friend with more casts must never be the first choice (L-9YHBC2CW, 25 Dec 2026)
  var list=Object.keys(players).sort(function(a,b){return players[b].me-players[a].me||players[b].c-players[a].c;});if(list.some(function(g){return players[g].me}))list=list.filter(function(g){return players[g].me});
  if(!list.length){$('lmsg').textContent='No fights found. Is this a WoWCombatLog file? Turn logging on with /combatlog before you play.';return;}
  $('lmsg').textContent='Found '+list.length+' player'+(list.length>1?'s':'')+'. Pick YOUR character (the name stays on your computer):';
  $('lwho').innerHTML=list.slice(0,12).map(function(g,i){return '<button class="chip" type="button" data-g="'+g+'" aria-pressed="'+(i===0)+'">'+esc(players[g].n)+' <small class="mute">'+players[g].c+' casts</small></button>';}).join('');
  me=list[0];$('lpick').hidden=false;
  $('lwho').querySelectorAll('button').forEach(function(b){b.onclick=function(){me=b.dataset.g;$('lwho').querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b);});};});});});
$('ls').addEventListener('click',function(){if(!file||!me)return;var btn=this;btn.disabled=true;$('lmsg').textContent='Keeping only your fights and hiding every name…';
 var map={},n=1,keep=[],fights=0,world='retail',raw=0;map[me]='Player-0-1';var mine={};mine[me]=1;
 function tok(g){if(!map[g]){n++;map[g]='Player-0-'+n;}return map[g];}
 lines(file,function(l){raw+=l.length+1;
  if(l.indexOf('COMBAT_LOG_VERSION')>=0){if(/BUILD_VERSION,1\./.test(l))world='forever';keep.push(l);return;}
  var hit=false;for(var g in mine){if(l.indexOf(g)>=0){hit=true;break;}}
  if(!hit&&!/ENCOUNTER_(START|END)|ZONE_CHANGE|MAP_CHANGE/.test(l))return;
  if(l.indexOf('SPELL_SUMMON')>=0&&l.indexOf(me)>=0){var s=l.split(',');if(s[5])mine[s[5]]=1;}
  if(l.indexOf('PARTY_KILL')>=0&&l.indexOf(me)>=0)fights++;
  l=l.replace(/(Player-[0-9A-Fa-f]+-[0-9A-Fa-f]+)(,"[^"]*")?/g,function(_,g,nm){var t=tok(g);return t+(nm?',"P'+t.split('-')[2]+'"':'');});
  keep.push(l);},function(){
  var txt=keep.join('\n');$('lmsg').textContent='Packing '+keep.length.toLocaleString('en')+' lines…';
  new Response(new Blob([txt]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer().then(function(gz){
   if(gz.byteLength>10*1024*1024){btn.disabled=false;$('lmsg').textContent='';$('lo').innerHTML='<p class="err">Still '+Math.round(gz.byteLength/1048576)+' MB after packing (max 10). Please send a shorter log: delete the old file, play 10-20 fights, send again.</p>';return;}
   $('lmsg').textContent='Sending '+(gz.byteLength/1048576).toFixed(1)+' MB…';
   fetch('/api/log',{method:'POST',body:gz,headers:{'content-type':'application/gzip','x-ronin-raw':String(raw),'x-ronin-lines':String(keep.length),'x-ronin-fights':String(fights),'x-ronin-world':world,'x-ronin-note':encodeURIComponent($('ln').value.slice(0,600))}})
   .then(function(r){return r.json().then(function(j){return[r.ok,j];});}).then(function(x){btn.disabled=false;$('lmsg').textContent='';
    if(!x[0]){$('lo').innerHTML='<p class="err">'+esc(x[1].error||'Something went wrong, please try again.')+'</p>';return;}
    var id=x[1].id;$('lo').innerHTML='<div class="okbox"><p><b>Thank you!</b> '+(x[1].again?'This log was already sent: same code.':'Your combat log is in.')+'</p><p>Your code: <code class="big">'+id+'</code></p><p class="ver">Follow it: <a href="/status.html?id='+id+'">status of '+id+'</a>.</p></div>';})
   .catch(function(){btn.disabled=false;$('lo').innerHTML='<p class="err">No connection. Please try again.</p>';});});});});
})();</script>
"""

LEARN_JS = r"""<script>(function(){fetch('/api/stats').then(function(r){return r.json();}).then(function(j){
 var n=function(id,v){var e=document.getElementById(id);if(e)e.textContent=Number(v||0).toLocaleString('en');};
 n('lr',j.reports);n('lw',j.week);n('lf',j.fights);n('lp',j.presses);var fx=0;(j.status||[]).forEach(function(s){if(s.status==='fixed')fx=s.n;});n('lx',fx);n('cl',j.logs);n('cw',j.logweek);n('cn',j.loglines);n('cx',j.logfixed);
}).catch(function(){});})();</script>"""

RCSS = '''<style>
.rform textarea{width:100%;min-height:220px;background:#0a1024;color:var(--fg);border:1px solid var(--line2);border-radius:12px;padding:14px;font:500 .85rem ui-monospace,Consolas,monospace;resize:vertical}
.rform input[type=text]{width:100%;background:#0a1024;color:var(--fg);border:1px solid var(--line2);border-radius:12px;padding:12px 14px;font:500 .95rem Poppins,sans-serif;min-height:44px}
.rform label{display:block;font-weight:700;margin:14px 0 6px}.rform .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.err{color:#ff8a8a}.okbox{border:1px solid var(--gold);border-radius:14px;padding:14px 18px;margin-top:16px;background:rgba(240,187,92,.06)}
code.big{font-size:1.15rem;color:var(--gold);letter-spacing:.06em}
.track{display:flex;gap:8px;list-style:none;padding:0;margin:12px 0;flex-wrap:wrap}.track li{flex:1;min-width:90px;text-align:center;border:1px solid var(--line2);border-radius:10px;padding:8px;color:var(--mute);font-weight:600;font-size:.85rem}
.track li.on{border-color:var(--gold);color:var(--gold);background:rgba(240,187,92,.08)}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}.nums div{border:1px solid var(--line2);border-radius:14px;padding:14px;text-align:center}
.nums b{display:block;font-size:1.7rem;color:var(--gold)}.nums span{color:var(--mute);font-size:.85rem}
</style>'''


def report_page():
    # 5.3.0 (Ron1n, 21 Dec 2026): report + combat log + a clear how-to, as tabs
    rep = ('<div class="panel">'
           '<p class="pstep"><b>1</b> · In game: <kbd>/ronin log reset</kbd>, play a few fights, then <kbd>/ronin report</kbd> and press <b>Copy</b> (then Ctrl+C)</p>'
           '<p class="pstep"><b>2</b> · Paste it here, add one line about what happened, press Send</p>'
           '<form id="rf" class="rform" autocomplete="off"><label for="rt">Your /ronin report</label><textarea id="rt" required placeholder="Ronin 5.3.0 (Retail 7.14.0, Forever 5.3.0) | GSE ... "></textarea>'
           '<label for="rw">What happened? (optional, one line)</label><input type="text" id="rw" maxlength="600" placeholder="For example: runs out of mana at bosses">'
           '<div class="hp" aria-hidden="true"><label for="rh">Leave empty</label><input type="text" id="rh" tabindex="-1"></div>'
           '<div class="cta"><button class="btn rep" id="rb" type="submit"><span class="dot"></span>Send report</button><a class="btn" href="/status.html">Check a code</a></div></form>'
           '<div id="ro" aria-live="polite"></div></div>')
    log = ('<div class="panel"><p class="mute">The best way to make your macro better: a real fight, exactly as you played it. '
           'Your browser does all the work: it keeps only <b>your</b> lines, turns every player name into P1, P2..., packs the file, and only then sends it.</p>'
           '<p><b>Please send at least 5 minutes of fighting</b> with one macro: a boss, a training dummy or a dungeon. A long fight shows us what comes back and what gets lost, a short one hides it.</p>'
           '<label class="rfile" for="lf"><b>Choose your WoWCombatLog file</b><br><span class="ver">Logs folder of your game · type /combatlog in game before you play</span><input type="file" id="lf" accept=".txt,text/plain"></label>'
           '<div id="lst" hidden><p class="ver"><span id="lmsg"></span> <span id="lp"></span></p></div>'
           '<div id="lpick" hidden><div class="chips" id="lwho" role="group" aria-label="Your character"></div>'
           '<label class="rform" style="display:block"><b style="display:block;margin:14px 0 6px">What did you play? (optional, one line)</b><input type="text" id="ln" maxlength="600" placeholder="For example: Paladin level 22, Protection, dungeon" style="width:100%;background:#0a1024;color:var(--fg);border:1px solid var(--line2);border-radius:12px;padding:12px 14px;font:500 .95rem Poppins,sans-serif;min-height:44px"></label>'
           '<div class="cta"><button class="btn rep" id="ls" type="button"><span class="dot"></span>Hide names, pack and send</button></div></div>'
           '<div id="lo" aria-live="polite"></div><p class="ver">Max 10 MB after packing (about 100 MB of log). Works on a computer; a phone cannot open the game folder.</p></div>')
    body = ('<main class="wrap">\n<header class="phead"><span class="eyebrow">Make Ronin better</span><h1>Send your report</h1>\n'
            '<p class="lede">Your fights make every macro better, for everyone, just like a good group in a dungeon. A report takes ten seconds, a combat log a minute. Both are anonymous, and you can follow what happens with them.</p></header>\n'
            '<section style="padding-top:6px">' + tabs('rep', [('report', 'Report', rep), ('log', 'Combat log', log), ('how', 'How it works', HOW)]) + '</section>\n'
            '<p class="ver">Strings only (no add-on)? <kbd>/ronin report</kbd> and the Ronin log exist only in the free <a href="' + CF + '" target="_blank" rel="noopener">Ronin add-on</a>.</p>\n</main>' + REPORT_JS + LOG_JS)
    return page('report.html', 'Send your report or combat log · Ronin GSE macros', 'Paste your /ronin report or send your combat log: anonymous, read by Ron1n and played through Ronin Simulation. Follow it with your code.', body, 'Report', RCSS).replace('https://ron1n.cc/assets/og.png', 'https://ron1n.cc/assets/og-report.png')


HOW = """<div class="grid2"><div class="panel"><h3>1 · Your report (10 seconds)</h3><ol class="howto">
<li><b>Update Ronin, then clear the log</b><span>Type <kbd>/ronin log reset</kbd>. The Ronin log counts until you clear it, so old errors from older versions go away and we see only what your macro does now.</span></li>
<li><b>Play a few fights</b><span>10 or more fights with your Ronin macro. Dungeons, quests, bosses: all count.</span></li>
<li><b>Type /ronin report</b><span>Press <b>Copy</b> (then Ctrl+C) and paste it in the <a href="#report">Report</a> tab with one line about what happened.</span></li></ol></div>
<div class="panel"><h3>2 · Your combat log (the best help)</h3><ol class="howto">
<li><b>Turn logging on</b><span>Type <kbd>/combatlog</kbd> in game before you play. The chat says "Combat being logged". On Retail also tick <b>Advanced Combat Logging</b> (Options, Network).</span></li>
<li><b>Play at least 5 minutes in combat</b><span>The best is one long fight: a boss, or 5 minutes on a training dummy, with the same Ronin macro all the time. A dungeon is great too. Type <kbd>/combatlog</kbd> again to stop.</span></li>
<li><b>Find the file</b><span>In your game folder: <code>World of Warcraft\\_retail_\\Logs</code> (WoW: Forever: its own game folder, also <code>Logs</code>), file <code>WoWCombatLog-....txt</code>.</span></li>
<li><b>Send it</b><span>Choose it in the <a href="#log">Combat log</a> tab. Your browser keeps only your own fights and hides every name before anything is sent.</span></li></ol></div></div>
<div class="panel" style="margin-top:16px"><h3>Anonymous, and what happens next</h3><ul class="mute">
<li>A report has no character name, no realm and no account. A combat log keeps only your own fights; every player name becomes P1, P2... in your browser, before you press Send.</li>
<li>We do not store your IP address or use cookies. Please do not type names in the note.</li>
<li>Every report and log is read and played through Ronin Simulation. When it leads to a fix, your code shows the version it is in. Logs are deleted after 30 days at the latest. What can stay is an average, like 24.6 Tiger Palms a minute, on the start page: no name, no character.</li>
<li>Everything we learn is public: <a href="/learned.html">What we learned</a> · <a href="/known-issues.html">Known issues</a>.</li></ul></div>"""


def status_page():
    body = ('<main class="wrap">\n<header class="phead"><span class="eyebrow">Your report</span><h1>Report status</h1>\n'
            '<p class="lede">Type the code you got when you sent your report (R-...) or your combat log (L-...).</p></header>\n'
            '<section style="padding-top:6px"><div class="panel"><form id="sf" class="rform"><label for="si">Your code</label><input type="text" id="si" placeholder="R-AB12CD34 or L-AB12CD34" maxlength="12">'
            '<div class="cta"><button class="btn primary" type="submit">Show status</button><a class="btn" href="/report.html">Send a report</a></div></form><div id="so" aria-live="polite"></div></div></section>\n</main>' + STATUS_JS)
    return page('status.html', 'Report status · Ronin GSE macros', 'Follow your Ronin report: received, being checked, fixed.', body, 'Report', RCSS)


def learned_page():
    fx = ''.join(f'<div class="issue"><h3>{esc(f["what"])}<span class="st">fixed in {esc(f["version"])} · {esc(f["date"])}</span></h3><p>{esc(f["world"])}: {esc(f["how"])}</p></div>' for f in LEARN.get('fixed', []))
    body = ('<main class="wrap">\n<header class="phead"><span class="eyebrow">Open about how we work</span><h1>What we learned from your reports</h1>\n'
            '<p class="lede">Every fix below started with a player report or a combat log. This is how Ronin gets better: your fights, Ronin Simulation, a check spell by spell, then a release.</p></header>\n'
            '<section style="padding-top:6px"><div class="panel"><h2>Live numbers</h2><div class="nums">'
            '<div><b id="lr">–</b><span>reports sent</span></div><div><b id="lw">–</b><span>this week</span></div><div><b id="lf">–</b><span>fights in them</span></div>'
            '<div><b id="lp">–</b><span>key presses</span></div><div><b id="lx">–</b><span>reports fixed</span></div></div>'
            '<h2 style="margin-top:28px">Combat logs</h2><div class="nums"><div><b id="cl">–</b><span>logs sent</span></div><div><b id="cw">–</b><span>this week</span></div>'
            '<div><b id="cn">–</b><span>lines read</span></div><div><b id="cx">–</b><span>led to a fix</span></div></div>'
            '<p class="mute">A combat log shows us every cast of your fight. It helps the most.</p><div class="cta"><a class="btn" href="/report.html#log">Send a combat log</a></div>'
            '<p class="ver">Counted live from the reports and combat logs sent on this site (anonymous). Before the report page: CurseForge comments and logs, listed below.</p></div></section>\n'
            f'<section><div class="panel"><h2>Fixed thanks to you</h2>{fx}</div></section>\n'
            '<section><div class="panel center"><h2>Help the next fix</h2><p class="mute">Play a few fights with the Ronin add-on, then <kbd>/ronin report</kbd>.</p>'
            '<div class="cta" style="justify-content:center"><a class="btn primary" href="/report.html">Send a report</a><a class="btn" href="/known-issues.html">Known issues</a></div></div></section>\n</main>' + LEARN_JS)
    return page('learned.html', 'What we learned from your reports · Ronin GSE macros', 'Every Ronin fix that started with a player report, and live numbers of the reports sent.', body, '', RCSS)


CHECK_JS = r'''<script>(function(){
var M={fail:['Can fail','As the first spell of a step it costs the whole press while it cannot be used. Put it in its own Repeat block and let an always-ready spell start the step.'],
failrep:['Fine as Repeat','It sits in a Repeat block: tried now and then, it blocks nothing.'],
rank:['Fixed rank','is a fixed rank. Until your character has learned exactly this rank, the line does nothing, and a /castsequence stops on it. Without a rank the game casts your highest one.'],
len:['Too long','A macro step can hold 255 letters. The game cuts off the rest.'],
lang:['Too long in other languages','GSE writes spell names in the language of the player. Where they are longer, the end of this step is cut off.'],
cond:['Not a condition','is not a condition Blizzard macros know, so the line does not work as you want. A macro cannot see buffs or cooldowns.'],
noreset:['No reset','This /castsequence has no reset. When one spell cannot be cast it waits there, also in the next fight.'],
once:['Only once per target','comes once and then never again while you keep pressing: the game counts the reset time from your last press, not from the cast. For a DoT, count your casts instead: /castsequence reset=target/combat Moonfire, Wrath, Wrath, Wrath, Wrath. Fine for a mark that lasts the whole fight.'],
seqcd:['Waits on a cooldown','stands in a /castsequence and has a cooldown. The sequence waits on it. Fine when that is on purpose and other steps keep playing.'],
keylate:['Key line comes too late','stands above the line with your Shift, Ctrl or Alt spell and takes the press first. Key lines belong at the top of the step.'],
tgt:['Jumps between targets','This line picks a new enemy on every press, even in the middle of a fight. With [noexists][dead] it only helps when you have no living target.'],
stopcast:['Stops your own cast','/stopcasting without a key interrupts you on every press. Keep it for a key, for example your interrupt.'],
hidden:['Never comes first','A press goes to the first spell of the step that your character knows, ready or not. These stand behind another spell in every step, so they only play for characters who have not learned the one before. Give each important one its own step.'],
cdmany:['One start is enough','While it is on cooldown, every one of these steps plays nothing on the global cooldown.'],
cdshare:['Many long cooldowns first','start with a spell of 20 seconds cooldown or more. Between two uses those presses are empty. Add more steps that start with your everyday spells.'],
keypart:['Key works only sometimes','The key does nothing on the other steps. Put the same line at the top of every step and it answers at once.'],
noattack:['No /startattack','only lands while your character is already swinging. A /startattack line at the top makes sure of it.'],
channel:['A channel can be cut short','is a spell you hold. The next press can end it early. Put /stopmacro [channeling] at the top of the steps, or [nochanneling] on the lines.'],
lvl:['Not learned yet','comes after the levels in the name of this version. Until then the step plays its next spell.'],
offback:['Put it in front','has no global cooldown, but it stands behind a spell that has one. In our own macro such a spell never came until we moved it. In front it costs no press.'],
altself:['Tip: the Alt key','WoW often uses Alt as its own Self Cast Key. Then your Alt spell for an enemy does not come. Tell your players: Options, Combat, Self Cast Key: None. Leave Self Cast on Auto.'],
trinket:['Idea: trinkets','/use 13 and /use 14 in the step of your big cooldown use both trinkets with it. In this version that could be the step with']},
G={goodlang:'Every step fits, in all client languages',goodlen:'Every step fits in 255 letters',goodrank:'No fixed ranks',goodreset:'Every sequence has a reset',goodrep:'Spells that can fail sit in Repeat blocks',goodkeys:'A key answers on every step',goodlead:'Every spell gets its turn'},
O=['len','fail','rank','keylate','tgt','stopcast','cond','hidden','offback','lang','cdshare','cdmany','noreset','channel','keypart','noattack','seqcd','lvl'],
FK={step:'The step, repaired',second:'New step, right after it',repeat:'New Repeat block'},
E={sealed:'This string is sealed by its author: only the game can open it.',read:'This string could not be read. Copy it again, from !GSE3! to the very end.',old:'This is an older GSE format. Import it in game and export it again with GSE 3.3.',what:'Paste a GSE string (it starts with !GSE3!) or macro steps with /cast lines, an empty line between two steps.',empty:'No macro steps found in this string.'},
X='/targetenemy\n/cast Colossus Smash\n/cast [mod:shift] Impending Victory\n/cast Mortal Strike\n/cast Overpower\n\n/cast Mortal Strike\n/cast [nobuff:Avatar] Avatar\n/cast Slam\n\n/castsequence Overpower, Mortal Strike, Slam\n/cast Slam';
var w=null,$=function(i){return document.getElementById(i)};
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function say(i){var m=M[i.c],d=i.d;return i.c=='hidden'?d+'. '+m[1]:i.c=='trinket'?m[1]+' '+d+'.':/^(len|lang|fail|failrep|cdmany|keypart)$/.test(i.c)?d+'. '+m[1]:(d&&i.c!='noreset'&&i.c!='tgt'?d+' ':'')+m[1]}
function note(i){var c=el('p','ci '+i.l);c.appendChild(el('b',null,M[i.c][0]+'. '));c.appendChild(document.createTextNode(say(i)));return c}
function copy(t){var b=el('button','btn cpy','Copy');b.type='button';b.addEventListener('click',function(){navigator.clipboard.writeText(t).then(function(){b.textContent='Copied'},function(){b.textContent='Select and copy the text'});setTimeout(function(){b.textContent='Copy'},1800)});return b}
async function load(){if(!w){var r=await fetch('/assets/ronin_analyzer.wasm?v=20');w=(await WebAssembly.instantiate(await r.arrayBuffer(),{})).instance.exports}return w}
$('ce').addEventListener('click',function(){$('ct').value=X;$('cw').value='2';$('cf').requestSubmit()});
$('cf').addEventListener('submit',async function(ev){ev.preventDefault();var o=$('co');o.textContent='';var b=$('cb');b.disabled=true;
try{var x=await load(),t=new TextEncoder().encode($('ct').value),n=t.length+1,p=x.alloc(n),m=new Uint8Array(x.memory.buffer,p,n);m[0]=+$('cw').value;m.set(t,1);
var l=x.check(p,n),d=JSON.parse(new TextDecoder().decode(new Uint8Array(x.memory.buffer,x.out_ptr(),l)));show(o,d);o.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})}catch(e){w=null;o.appendChild(el('p','cerr','The check could not start in this browser. Please try a current version of Chrome, Edge, Firefox or Safari.'))}b.disabled=false});
function show(o,d){if(d.error){o.appendChild(el('p','cerr',E[d.error]||E.read));return}
var T={},bad=0,look=0,st=0,g={},nv=d.versions.length;
function add(i,v,j){if(i.l!='bad'&&i.l!='look')return;if(i.l=='bad')bad++;else look++;var t=T[i.c]||(T[i.c]={n:0,l:i.l,w:[]});t.n++;if(i.l=='bad')t.l='bad';var p=(nv>1?v.label+(j==null?'':', '):'')+(j==null?(nv>1?'':'the whole macro'):'step '+(j+1));if(t.w.indexOf(p)<0)t.w.push(p)}
d.versions.forEach(function(v){v.whole.forEach(function(i){add(i,v)});v.good.forEach(function(x){g[x]=(g[x]||0)+1});v.steps.forEach(function(s,j){st++;s.issues.forEach(function(i){add(i,v,j)})})});
var h=el('div','panel cres'),k=O.filter(function(c){return T[c]}).sort(function(a,b){return (T[b].l=='bad')-(T[a].l=='bad')});
h.appendChild(el('h2',null,bad?(bad==1?'One thing costs':bad+' things cost')+' you presses':look?'Nothing here blocks a press':'Clean. Nicely done!'));
h.appendChild(el('p','mute',(d.name?d.name+' · ':'')+(d.world=='forever'?'WoW: Forever':'Retail')+' · '+nv+(nv==1?' version':' versions')+' · '+st+(st==1?' step':' steps')+(look?' · '+look+' worth a look':'')));
if(k.length){h.appendChild(el('h3',null,bad?'Start here':'Worth a look first'));var ol=el('ol','cfirst');k.slice(0,3).forEach(function(c){var t=T[c],li=el('li',t.l);li.appendChild(el('b',null,M[c][0]));li.appendChild(el('span',null,t.w.slice(0,3).join(' · ')+(t.w.length>3?' and '+(t.w.length-3)+' more':'')));ol.appendChild(li)});h.appendChild(ol)}
var gs=Object.keys(G).filter(function(x){return g[x]==nv});if(gs.length){h.appendChild(el('h3',null,'Already good'));var u=el('div','cgood');gs.forEach(function(x){u.appendChild(el('span',null,G[x]))});h.appendChild(u)}
if(/^Ronin/.test(d.name)&&T.lang)h.appendChild(el('p','ver','The Ronin add-on shortens these steps for your language when it installs them.'));
o.appendChild(h);
d.versions.forEach(function(v,n){var b=v.steps.reduce(function(a,s){return a+s.issues.filter(function(i){return i.l=='bad'}).length},0),D=el('details','tcls'),S=el('summary',null,v.label);D.open=n==0||(b>0&&nv<4);S.appendChild(el('small',null,v.steps.length+(v.steps.length==1?' step':' steps')+' · '+(b?b+' to fix':'nothing to fix')));D.appendChild(S);
var L={};v.steps.forEach(function(s){if(s.lead)L[s.lead]=(L[s.lead]||0)+1});var ks=Object.keys(L);if(v.steps.length>1&&ks.length){D.appendChild(el('p','clt','What your presses start with'));var q=el('div','clead');ks.sort(function(a,b){return L[b]-L[a]}).forEach(function(x){var c=el('span',null,x);c.appendChild(el('b',null,L[x]+'×'));q.appendChild(c)});D.appendChild(q)}
v.whole.forEach(function(i){D.appendChild(note(i))});
v.steps.forEach(function(s,j){var q=el('div','cstep'),r=el('div','chead');r.appendChild(el('b',null,'Step '+(j+1)));r.appendChild(el('span','ver',s.len+' of 255 letters'+(s.max>s.len&&s.max>230?' · '+s.lang+' '+s.max:'')+(s.rep?' · Repeat block':'')));q.appendChild(r);q.appendChild(el('pre',null,s.text));
s.issues.forEach(function(i){q.appendChild(note(i))});
s.fix.forEach(function(f){var x=el('div','cfix'),y=el('div','chead');y.appendChild(el('b',null,FK[f.k]));y.appendChild(copy(f.t));x.appendChild(y);x.appendChild(el('pre',null,f.t));q.appendChild(x)});
if(s.fix.length&&s.issues.some(function(i){return i.c=='cond'}))q.appendChild(el('p','ver','The condition is gone, so the spell is now tried on every pass. Check that this is what you want.'));
D.appendChild(q)});o.appendChild(D)})}
})()</script>'''
CHECK_CSS = '''<style>.cform textarea{width:100%;min-height:150px;background:#0a1024;color:var(--fg);border:1px solid var(--line2);border-radius:12px;padding:12px 14px;font:500 16px/1.5 ui-monospace,Consolas,monospace;resize:vertical}
.cform select{background:#0a1024;color:var(--fg);border:1px solid var(--line2);border-radius:12px;padding:10px 12px;font:500 1rem Poppins,sans-serif;min-height:44px}.cform label{display:block;margin:14px 0 6px;font-weight:600}
#co{scroll-margin-top:84px}.cres{margin:22px 0 14px}.cres h2{margin:0 0 .2em}.cres h3{margin:1.1em 0 .5em}.cstep{border-top:1px solid var(--line2);padding:14px 4px}.chead{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.cstep pre{margin:8px 0;padding:12px 14px;background:#0a1024;border-radius:10px;overflow-x:auto;font:500 .84rem/1.55 ui-monospace,Consolas,monospace;white-space:pre-wrap;word-break:break-word}
.ci{margin:10px 0;padding-left:14px;border-left:3px solid var(--line2);font-size:.95rem}.ci.bad{border-color:#ff7a6b}.ci.bad b{color:#ff9a8c}.ci.look{border-color:var(--gold)}.ci.look b{color:var(--gold)}.ci.ok{border-color:#62dc8c}.ci.ok b{color:#62dc8c}.ci.idea{border-color:var(--teal)}.ci.idea b{color:var(--teal)}.cerr{color:#ff9a8c;margin:18px 0}
.cfirst{margin:0;padding:0;list-style:none;display:grid;gap:8px}.cfirst li{display:flex;flex-wrap:wrap;gap:2px 12px;align-items:baseline;background:#0a1024;border-radius:12px;padding:10px 14px}.cfirst li.bad b{color:#ff9a8c}.cfirst li.look b{color:var(--gold)}.cfirst span{color:var(--mute);font-size:.92rem}
.cgood,.clead{display:flex;flex-wrap:wrap;gap:8px}.cgood span{background:rgba(98,220,140,.12);color:#8fe9ae;border-radius:10px;padding:6px 12px;font-size:.9rem}.clt{margin:12px 0 6px;font-weight:600}.clead{margin-bottom:12px}.clead span{background:var(--panel2);border-radius:10px;padding:5px 11px;font-size:.88rem}.clead b{color:var(--gold);margin-left:7px}
.cfix{margin:12px 0;padding:12px 14px;border:1px solid rgba(98,220,140,.35);border-radius:12px}.cfix .chead b{color:#62dc8c}.cfix pre{margin:8px 0 0}.btn.cpy{padding:6px 16px;min-height:44px;font-size:.92rem}
.cvid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}.cvid video{width:100%;aspect-ratio:1;border-radius:20px;border:1px solid var(--line2);display:block;background:#070b18}.cvid ul{margin:0;padding:0;list-style:none;display:grid;gap:14px}.cvid li b{display:block;color:var(--gold)}.cvid li{color:var(--mute)}@media (max-width:800px){.cvid{grid-template-columns:minmax(0,1fr)}}</style>'''
def check_page():
    # 22 Dec 2026 (Ron1n): Ronin Analyzer, the release checks of Ronin for everyone; 24 Dec 2026: 2.0 with repaired steps, languages and the whole macro (rust/ronin_analyzer in the private repo)
    body = '''<main class="wrap"><header class="phead"><span class="rust">Powered by Rust</span><h1>Ronin <span class="gold glow">Analyzer</span></h1>
<p class="lede">Check your macro. For new and veteran creators: paste any GSE string or macro steps: you see what costs a press, why, and the repaired step ready to copy.</p>
<p class="first"><b>The first GSE add-on with its own macro analyzer, powered by Rust.</b><small>As far as we know.</small></p></header>
<section style="padding-top:6px"><div class="panel"><form id="cf" class="cform" autocomplete="off"><label for="ct" style="margin-top:0">GSE string or macro steps</label>
<textarea id="ct" required spellcheck="false" placeholder="!GSE3!..."></textarea>
<label for="cw">Game</label><select id="cw"><option value="0">Find out by itself</option><option value="1">WoW: Forever</option><option value="2">Retail</option></select>
<div class="cta" style="justify-content:flex-start"><button class="btn primary" id="cb" type="submit">Check my macro</button><button class="btn" id="ce" type="button">Show me an example</button></div></form>
<p class="ver">Your string stays with you: the Analyzer is written in Rust and runs inside your browser. Nothing is sent and nothing is saved.</p></div><div id="co" aria-live="polite"></div></section>
<section><h2>Ronin learned this the hard way</h2><p class="lede" style="margin-bottom:22px">Much of what this check knows comes from our own mistakes and from reports players sent us. When we learn something new, it learns it too.</p>
<div class="cvid"><video controls playsinline preload="none" poster="/assets/ronin-helps.jpg" src="/assets/ronin-helps.mp4" aria-label="Short film: Ronin wants to help"></video>
<ul><li><b>Too long in Italian</b>Our steps fit in English. In Italian some were too long, and a player told us. Now every step is measured in all client languages.</li>
<li><b>Spells that never came</b>Some of our important spells stood behind another one in every step. They looked fine in the text and were never cast.</li>
<li><b>Presses that did nothing</b>Execute, Exorcism or Hammer of Wrath at the start of a step: most of the time they cannot be used, and the press was gone.</li>
<li><b>A key with no answer</b>Our Alt key pointed to a spell many builds do not have. A player told us, and we fixed it for every class.</li></ul></div></section>
<section><div class="grid2"><div class="panel"><h3>What it can tell you</h3><p>It reads the text of the macro, step by step and as a whole. It knows the cooldowns, ranks and levels of about 1,600 spell ranks that Ronin uses. A spell it does not know is simply not judged.</p></div>
<div class="panel"><h3>What it cannot tell you</h3><p>How much damage a macro does. For that Ronin has its own simulator. A macro with a remark here can still play well: you know your macro best.</p></div></div></section></main>''' + CHECK_JS
    return page('check.html', 'Check your GSE macro · Ronin Analyzer', 'Free GSE macro checker for new and veteran creators: paste a GSE string, see what costs a press and copy the repaired step. Runs in your browser, nothing is sent.', body, '', CHECK_CSS)


def copyright_page():
    body = '''<main class="wrap"><header class="phead"><span class="eyebrow">Copyright and license</span><h1>Our work, your game</h1>
<p class="lede">© 2026 Ron1n90c (Ron1n). All rights reserved. This covers the Ronin add-on, its macros and exported GSE strings, Ronin Simulation and Ronin Analyzer, this website, the texts, the images and the Ronin logo.</p></header>
<section style="padding-top:6px"><div class="grid2"><div class="panel"><h3 style="color:#62dc8c">You may</h3><ul><li>play with Ronin, for free, on as many characters as you like</li><li>change your own macros for your own play</li><li>share the unmodified add-on with credit to "Ronin - GSE SUITE by Ron1n" and a link to ron1n.cc</li><li>show Ronin in videos and streams</li></ul></div>
<div class="panel"><h3 style="color:#ff9a8c">You may not, without written permission</h3><ul><li>sell Ronin or any part of it, or put it behind a paywall</li><li>publish the macros, GSE strings, code, texts or images under another name or in another package</li><li>remove or change the author information or the Ronin signature in a macro</li><li>use the name Ronin - GSE SUITE or the Ronin logo for another product</li></ul></div></div></section>
<section><div class="panel"><h3>Good to know</h3><p>Every Ronin macro carries its own signature. Want to use something from Ronin in your project? Ask first: leave a comment on <a href="''' + CF + '''" target="_blank" rel="noopener">CurseForge</a>.</p>
<p class="mute">World of Warcraft and all spell names belong to Blizzard Entertainment. GSE is a separate add-on by its own authors. The Poppins font is under the SIL Open Font License. These parts are not ours and this page does not claim them.</p></div></section></main>'''
    return page('copyright.html', 'Copyright and license · Ronin', 'Copyright and license of Ronin - GSE SUITE: free to play, not free to copy, resell or publish under another name.', body)


def main():
    out = {'index.html': home(), 'tools.html': TP.build(globals(), 'tools.html'), 'check.html': TP.build(globals(), 'check.html'), 'copyright.html': copyright_page(), 'retail.html': retail(), 'forever.html': forever(), 'classes.html': classes(),
           'guide.html': guide(), 'about.html': about()}
    for old in ('tested.html', 'pick.html', 'changes.html'):   # 5.5: gone, _redirects sends old links to the right page
        if os.path.exists(os.path.join(PUB, old)): os.remove(os.path.join(PUB, old))
    open(os.path.join(PUB, '_redirects'), 'w').write('/tested.html /classes.html 301\n/pick.html /classes.html 301\n/changes.html /learned.html 301\n/tested /classes.html 301\n/pick /classes.html 301\n/changes /learned.html 301\n')
    out['known-issues.html'] = known_issues()
    out['report.html'] = report_page(); out['status.html'] = status_page(); out['learned.html'] = learned_page()
    # 5.5: closed until Ron1n's yes: built, but not linked, not in the sitemap, not for search engines
    hidden = {'review.html': RP.review(globals()), 'privacy.html': RP.privacy(globals(), open(os.path.join(HERE, 'CONTACT.txt'), encoding='utf-8').read().strip() if os.path.exists(os.path.join(HERE, 'CONTACT.txt')) else 'Contact follows before the reviews open.')}
    if REVIEW_LIVE: out.update(hidden)
    else:
        for p, h in hidden.items(): open(os.path.join(PUB, p), 'w', encoding='utf-8').write(h.replace('content="index,follow"', 'content="noindex,nofollow"'))
    for c in CLASSES: out[f'class/{c[0]}.html'] = class_page(c)
    os.makedirs(os.path.join(PUB, 'class'), exist_ok=True)
    for p, s in out.items():
        open(os.path.join(PUB, p), 'w', encoding='utf-8').write(s)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p in out:
        u = 'https://ron1n.cc/' + ('' if p == 'index.html' else p)
        sm += f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{"1.0" if p == "index.html" else "0.8"}</priority></url>\n'
    open(os.path.join(PUB, 'sitemap.xml'), 'w').write(sm + '</urlset>\n')
    print('site built:', len(out), 'pages, version', VERSION)
    import i18n; i18n.build()


if __name__ == '__main__':
    main()
