# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""Results (Ron1n, 27 Dec 2026): the page "Ronin Simulation against the real game" and what the last release changed. New with every release:
tools/proof.json (ronin-source: x/roninsim/log_compare.py -> tools/proof_check.py add) and tools/results.json (the numbers of tools/last_release.py)."""
import json, os, html
import proof_block as PB
H = os.path.dirname(os.path.abspath(__file__))
CSS = '''<style>.rs h2{font-size:clamp(1.7rem,4vw,2.5rem)}.how3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;list-style:none;padding:0;margin:0}.how3 li{padding:22px;border:1px solid var(--line);border-radius:20px;background:linear-gradient(160deg,rgba(18,29,64,.86),rgba(9,14,32,.9))}.how3 b{display:block;color:var(--gold);font-size:1.1rem;margin-bottom:6px}.how3 p{margin:0;color:var(--mute)}
.tn{display:grid;grid-template-columns:1fr auto 1fr;gap:18px;align-items:center;text-align:center;margin:18px 0 10px}.tn div{padding:20px 12px;border:1px solid var(--line2);border-radius:18px}.tn div+i+div{border-color:#62dc8c;box-shadow:0 0 40px -16px #62dc8c}.tn b{display:block;font-size:clamp(1.9rem,6vw,3rem);line-height:1.1}.tn div+i+div b{color:#7be0a0}.tn span{color:var(--mute);font-size:.92rem}.tn i{font-style:normal;color:var(--gold);font-size:1.6rem}
.rl{display:grid;grid-template-columns:1fr 1fr;gap:18px}.rl>div{padding:22px;border:1px solid var(--line);border-radius:20px;background:rgba(9,14,32,.7)}.rl h3{margin:0 0 4px}.rl .bg{display:flex;height:16px;border-radius:9px;overflow:hidden;gap:3px;margin:14px 0 10px}.rl .bg i{display:block;min-width:4px}.g1{background:#62dc8c}.g2{background:#33477d}.g3{background:#ff9a8c}.rl ul{list-style:none;padding:0;margin:0}.rl li{display:flex;gap:10px;align-items:center;margin:5px 0}.rl li i{width:12px;height:12px;border-radius:4px;flex:none}.rl li b{margin-left:auto}
@media(max-width:760px){.how3,.rl{grid-template-columns:1fr}.tn{gap:8px}}</style>'''
def fits(rows): return sum(abs(a - b) <= max(.15 * a, .6) for _, a, b in rows)   # the rule of log_compare.py: 15 %, or 0.6 casts a minute for rare spells
def page(G):
    e = html.escape; R = json.load(open(H + '/results.json', encoding='utf-8')); O = R['before'][0]; N = next(f for f in PB.D if f['spec'] == O['spec'])
    def world(name, d, what):
        same = d['n'] - d['better'] - d['weaker']; bar = ''.join(f'<i class="{c}" style="flex:{v}"></i>' for c, v in (('g1', d['better']), ('g2', same), ('g3', d['weaker'])) if v)
        return (f'<div><h3>{name}</h3><p class="mute" style="margin:0">{what}</p><div class="bg" aria-hidden="true">{bar}</div><ul><li><i class="g1"></i>better<b>{d["better"]}</b></li><li><i class="g2"></i>about the same<b>{same}</b></li>'
                f'<li><i class="g3"></i>weaker<b>{d["weaker"]}</b></li></ul></div>')
    body = f'''<main class="wrap rs"><header class="phead"><span class="eyebrow">Results</span><h1>Our simulator against <span class="gold">the real game</span></h1>
<p class="lede">Before a macro reaches you, our simulator plays it in many fights. But is the simulator right? Here you can see it. Players send us their real fights, and we play the same fight again.</p></header>
<section style="padding-top:10px"><ol class="how3"><li><b>1. A real fight</b><p>A player presses the Ronin macro. The game writes every cast into the combat log.</p></li><li><b>2. The same fight again</b><p>Our simulator plays the same macro, with the same talents and the same press speed.</p></li><li><b>3. Side by side</b><p>If both bars are the same length, our simulator is right. If not, we look for our mistake.</p></li></ol></section>
<section>{PB.block('page')}</section>
<section><div class="panel"><h2>Your fights make it better</h2><p class="mute">{e(O["spec"])}, in a Delve. How many of the most used spells does our simulator play as often as the player?</p>
<div class="tn"><div><b>{fits(O["rows"])} of {len(O["rows"])}</b><span>{e(O["date"])}<br>Ronin {e(O["macro"])}</span></div><i aria-hidden="true">→</i><div><b>{fits(N["rows"])} of {len(N["rows"])}</b><span>{e(N["date"])}<br>Ronin {e(N["macro"])}</span></div></div>
<p class="ver">A spell counts when the difference is not more than 15 %, or 0.6 casts a minute for a spell that comes rarely.</p></div></section>
<section><div class="panel"><h2>What {e(R["version"])} changed</h2><p class="mute">Every macro of the new release was played against the same macro of {e(R["against"])}, with the same talents and gear.</p>
<div class="rl">{world('Retail', R['retail'], f'{R["retail"]["n"]} versions, by damage. Middle gain {R["retail"]["middle"] + 0.0:+.1f} %.')}{world('WoW: Forever', R['forever'], f'{R["forever"]["n"]} level ranges. Most macros were good already and stayed as they are.')}</div>
<p class="ver">Better or weaker means more than 1 % in our simulator. {e(R["date"])}. This is a simulation, not a promise: your real numbers depend on your gear, your movement and the fight.</p></div></section>
<section><div class="panel center"><h2>Is your class missing here?</h2><p class="mute">Send us one good fight. With the Ronin Client it goes by itself, without names.</p><div class="cta" style="justify-content:center"><a class="btn primary" href="/client.html">Get the Ronin Client</a><a class="btn" href="/report.html#log">Send a combat log</a></div></div></section></main>''' + PB.JS
    return G['page']('results.html', 'Results · Ronin Simulation against the real game', 'The same macro played by a real player and by our simulator, side by side, and what the last Ronin release changed.', body, '', PB.CSS + CSS)
LINK = '<div class="panel" style="margin-top:22px"><h3>Is our simulator right?</h3><p>We play real fights again in our simulator and show both side by side.</p><div class="cta" style="justify-content:flex-start"><a class="btn" href="/results.html">See the results</a></div></div>'
