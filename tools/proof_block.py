# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
# "Real fight against Ronin Simulation": one block for the start page and for Ronin Tools, made from tools/proof.json.
# Every usable combat log adds one entry (ronin-source: tools/proof_add.py). Good or bad result: it goes in.
import json, os, html
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proof.json')))['fights']
CSS = '''<style>
.prf{position:relative;overflow:hidden;border-color:rgba(240,187,92,.42);box-shadow:0 0 0 1px rgba(69,177,255,.14),0 0 60px -14px rgba(69,177,255,.45),0 0 90px -30px rgba(240,187,92,.55)}
.prf::before,.prf::after{content:"";position:absolute;width:480px;height:480px;border-radius:50%;pointer-events:none}
.prf::before{left:-190px;top:-230px;background:radial-gradient(circle,rgba(240,187,92,.2),transparent 65%)}
.prf::after{right:-190px;bottom:-230px;background:radial-gradient(circle,rgba(69,177,255,.22),transparent 65%)}
.prf>*{position:relative;z-index:1}
.prf .ptabs{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}
.prf .ptabs button{font:inherit;font-weight:600;font-size:.95rem;color:var(--ink,#e9eefc);background:rgba(4,9,26,.6);border:1px solid rgba(120,150,220,.3);border-radius:12px;padding:10px 14px;min-height:44px;cursor:pointer}
.prf .ptabs button[aria-selected=true]{border-color:var(--c);box-shadow:0 0 18px -4px var(--c)}
.prf .vs{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:start;margin:20px 0 14px;text-align:center}
.prf .vs b{display:block;font-size:clamp(2.3rem,9vw,3.8rem);line-height:1;font-variant-numeric:tabular-nums}
.prf .vs span{font-size:.92rem;color:#b3c0e0}
.prf .vs .r b{color:#ffd27e;text-shadow:0 0 26px rgba(240,187,92,.65)}.prf .vs .s b{color:#7cc9ff;text-shadow:0 0 26px rgba(69,177,255,.7)}
.prf .vs i{align-self:start;padding-top:clamp(.7rem,2.6vw,1.2rem);font-style:normal;font-weight:700;color:#8fa2cf}
.prf .pl{margin:14px 0}.prf .pl>span{display:block;font-weight:600;margin-bottom:5px}
.prf .pl div{display:flex;align-items:center;gap:10px;margin:4px 0}
.prf .pl u{display:block;height:11px;border-radius:7px;text-decoration:none;transform-origin:left;transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}
.prf .pl .r u{background:linear-gradient(90deg,#b67a1d,#ffd27e);box-shadow:0 0 14px rgba(240,187,92,.6)}
.prf .pl .s u{background:linear-gradient(90deg,#1f5fe0,#6cc6ff);box-shadow:0 0 14px rgba(69,177,255,.65)}
.prf .pl b{font-size:.92rem;font-variant-numeric:tabular-nums;color:#dbe5ff}
.prf.wait .pl u{transform:scaleX(0)}
@media (min-width:800px){.prf .pls{display:grid;grid-template-columns:1fr 1fr;column-gap:40px}}
@media (prefers-reduced-motion:reduce){.prf .pl u{transition:none}}
</style>'''
JS = '''<script>(function(){document.querySelectorAll('.prf').forEach(function(p){var T=[].slice.call(p.querySelectorAll('[role=tab]')),P=[].slice.call(p.querySelectorAll('[role=tabpanel]'));
function go(i,f){T.forEach(function(t,k){t.setAttribute('aria-selected',k==i);t.tabIndex=k==i?0:-1;P[k].hidden=k!=i});if(f)T[i].focus();p.classList.add('wait');void p.offsetWidth;p.classList.remove('wait')}
T.forEach(function(t,i){t.addEventListener('click',function(){go(i)});t.addEventListener('keydown',function(e){var d=e.key=='ArrowRight'?1:e.key=='ArrowLeft'?-1:0;if(d){e.preventDefault();go((i+d+T.length)%T.length,1)}})});
if(window.IntersectionObserver&&!matchMedia('(prefers-reduced-motion:reduce)').matches){p.classList.add('wait');var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){p.classList.remove('wait');o.disconnect()}},{threshold:.12});o.observe(p)}})})()</script>'''
def block(home=True):   # 'page' = the Results page
    e = html.escape; tabs = pans = ''; k = 'h' if home else 't'
    for i, f in enumerate(D):
        m = max(max(r[1:]) for r in f['rows'])
        tabs += f'<button type="button" role="tab" id="{k}pt{i}" aria-controls="{k}pp{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" style="--c:{f["color"]}">{e(f["spec"])}</button>'
        rows = ''.join(f'<div class="pl"><span>{e(n)}</span>' + ''.join(f'<div class="{c}"><u style="width:{max(1.5, v * 82 / m):.1f}%"></u><b>{v:.1f}</b></div>' for c, v in (('r', a), ('s', b))) + '</div>' for n, a, b in f['rows'])
        pans += (f'<div role="tabpanel" id="{k}pp{i}" aria-labelledby="{k}pt{i}"{"" if i == 0 else " hidden"}><div class="vs"><div class="r"><b>{f["casts"][0]:.1f}</b><span>casts per minute<br>in the real game</span></div><i>vs</i>'
                 f'<div class="s"><b>{f["casts"][1]:.1f}</b><span>casts per minute<br>in Ronin Simulation</span></div></div><div class="pls">{rows}</div><p class="ver">{e(f["where"])}, {e(f["date"])}, Ronin {e(f["macro"])}. {e(f["note"])}</p></div>')
    n = len(D)
    head = '<span class="eyebrow">Not a promise, a measurement</span><h2>Ronin Simulation against the real game</h2>' if home else '<h3>This is how we check ourselves</h3>'
    if home == 'page': head = '<h2>Real fights, played again</h2>'
    more = '' if home == 'page' else f'<div class="cta" style="margin-top:14px"><a class="btn primary" href="/report.html#log">Send your combat log</a><a class="btn" href="/tools.html#log">Read your own log here</a></div>' if home else ''
    return (f'<div class="panel prf">{head}<p class="lede">The same macro twice: played by a real person in the game, and played by our simulator. Gold is the combat log, blue is the simulation.</p>'
            f'<div class="ptabs" role="tablist" aria-label="Combat logs">{tabs}</div>{pans}'
            f'<p>{n} combat logs so far. Every log we can compare joins this list, whether it makes us look good or not: a difference shows us what to fix next.</p>'
            f'<p class="ver">Casts per minute, nothing adjusted to fit. Walking and pauses are taken out, because a simulator never walks. Retail runs on SimulationCraft with our own model of a key press. No names, only averages.</p>{more}</div>')
