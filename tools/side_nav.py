# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""5.5: the side bar of every page (Ron1n, 23 Dec 2026: tabs on the side that open nicely, not buttons on top)."""
I = lambda d: f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICON = {
 'Home': I('<path d="M4 11.5L12 4l8 7.5M6.5 10v9.5h11V10M10 19.5v-5h4v5"/>'),
 'Classes': I('<path d="M12 3l7.5 3v5.6c0 4.7-3.1 7.9-7.5 9.4-4.4-1.5-7.5-4.7-7.5-9.4V6zM12 8v8M9 10.5h6"/>'),
 'Review': I('<path d="M12 4l2.4 5 5.4.7-4 3.8 1 5.5-4.8-2.7L7.200 19l1-5.500-4-3.800 5.400-.7z"/>'),
 'Report': I('<path d="M5 5h14a1.500 1.500 0 0 1 1.500 1.500v8A1.500 1.500 0 0 1 19 16h-7l-4.500 4v-4H5a1.500 1.500 0 0 1-1.500-1.500v-8A1.500 1.500 0 0 1 5 5zM8 9h8M8 12h5"/>'),
 'Guide': I('<path d="M12 6.500C10 5 7 4.500 4 5v13c3-.5 6 0 8 1.500 2-1.500 5-2 8-1.500V5c-3-.5-6 0-8 1.500zM12 6.500v13"/>'),
 'Check your macro': I('<circle cx="11" cy="11" r="6.500"/><path d="M16 16l4.500 4.500M8.500 11l2 2 3.500-4"/>'),
 'About Ron1n': I('<circle cx="12" cy="8.500" r="3.800"/><path d="M5 20c.6-4 3.300-6 7-6s6.400 2 7 6"/>'),
 'Download': I('<path d="M12 4v11M7.500 11l4.500 4.500 4.500-4.500M5 20h14"/>'),
}
CSS = '''
/* ---------- side bar ---------- */
.side,.fly{font-family:Poppins,system-ui,sans-serif}
.mtop{position:sticky;top:0;z-index:15;display:flex;align-items:center;justify-content:space-between;height:62px;padding:0 16px;background:rgba(7,11,24,.86);backdrop-filter:blur(14px)}
.mtop .menu-btn,.side .menu-btn{display:grid;place-items:center;margin:0;width:46px;height:46px;border-radius:13px;font-size:1.25rem;border:1px solid var(--line2);background:#0f1730;color:#fff;cursor:pointer}
.side{position:fixed;inset:0 auto 0 0;z-index:30;display:flex;flex-direction:column;gap:5px;width:78px;padding:18px 13px;background:rgba(9,14,30,.9);backdrop-filter:blur(18px);transition:width .38s cubic-bezier(.2,.8,.2,1),box-shadow .38s;overflow:hidden auto;scrollbar-width:none}
.side::after{content:"";position:absolute;right:0;top:0;bottom:0;width:1px;background:linear-gradient(transparent,rgba(240,187,92,.55) 30%,rgba(69,177,255,.5) 70%,transparent)}
.side .lg0{display:flex;align-items:center;gap:15px;color:#fff;font-weight:700;letter-spacing:.1em;margin:0 0 20px;padding:0 3px;text-decoration:none;white-space:nowrap}.side .lg0 img{width:46px;height:46px;flex:0 0 46px;filter:drop-shadow(0 0 12px rgba(240,187,92,.4));transition:transform .6s cubic-bezier(.2,.8,.2,1)}.side .lg0:hover img{transform:rotate(-12deg) scale(1.08)}
.side .si{position:relative;display:flex;align-items:center;gap:17px;height:52px;flex:0 0 52px;padding:0 14px;border:0;border-radius:15px;background:none;color:#aebbd8;font:600 1rem Poppins,sans-serif;text-align:left;text-decoration:none;white-space:nowrap;cursor:pointer;transition:color .2s,background .25s}
.side .si svg{flex:0 0 24px;transition:transform .3s cubic-bezier(.2,.8,.2,1)}.side .si:hover svg,.side .si[aria-expanded=true] svg{transform:scale(1.16)}
.side .si:hover,.side .si[aria-expanded=true]{color:#fff;background:linear-gradient(90deg,rgba(69,177,255,.20),rgba(69,177,255,.03));text-decoration:none}
.side .si.on{color:#ffd98a}.side .si.on::before,.side .si[aria-expanded=true]::before{content:"";position:absolute;left:-13px;top:12px;bottom:12px;width:4px;border-radius:0 5px 5px 0;background:var(--gold);box-shadow:0 0 16px var(--gold)}
.side .si span,.side .lg0 span{opacity:0;transform:translateX(-10px);transition:opacity .22s,transform .32s}.side .si .ar{margin-left:auto;font-size:1.3rem;line-height:1}
.side .sp0{flex:1 1 auto;min-height:10px}.side .si.rp0{color:#fff}.side .si.rp0 svg{color:#7cc8ff}.side .si.rp0::after{content:"";position:absolute;left:33px;top:12px;width:9px;height:9px;border-radius:50%;background:#62dc8c;box-shadow:0 0 0 3px #0a1022;animation:rdot 1.8s infinite}
.side .si.dl0{color:#14100a;background:linear-gradient(135deg,#ffd27e,#f0bb5c 55%,#e0a23c);box-shadow:0 0 24px rgba(240,187,92,.3)}.side .si.dl0:hover{color:#14100a;box-shadow:0 0 38px rgba(240,187,92,.6)}
.side:is(:hover,:focus-within,.open){width:248px;box-shadow:30px 0 80px rgba(0,0,0,.55)}.side:is(:hover,:focus-within,.open) :is(.si,.lg0) span{opacity:1;transform:none}
.side :focus-visible,.fly :focus-visible{outline:2px solid #fff;outline-offset:2px}
.fly{position:fixed;z-index:29;left:248px;top:0;bottom:0;width:min(640px,calc(100vw - 248px));padding:30px 30px 40px;overflow-y:auto;background:rgba(9,14,30,.95);backdrop-filter:blur(20px);box-shadow:40px 0 90px rgba(0,0,0,.5);visibility:hidden;opacity:0;clip-path:inset(0 100% 0 0);transition:clip-path .48s cubic-bezier(.2,.8,.2,1),opacity .25s,visibility 0s .48s}
.fly.open{visibility:visible;opacity:1;clip-path:inset(0 -80px 0 0);transition:clip-path .48s cubic-bezier(.2,.8,.2,1),opacity .2s}
.fly .ft{display:flex;align-items:baseline;justify-content:space-between;gap:14px;margin:0 0 20px}.fly .ft b{font:400 2rem/1.1 Marcellus,Georgia,serif;color:#fff}
.fg{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.fly .fg{height:calc(100vh - 126px);min-height:480px;grid-auto-rows:1fr}.fly .fc{height:auto}
.fc{position:relative;display:block;height:118px;border-radius:15px;overflow:hidden;color:#fff;text-decoration:none;isolation:isolate;opacity:0;transform:translateX(-26px);transition:box-shadow .25s}
.fly.open .fc,.drawer .fc{animation:fcin .5s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*28ms + 60ms)}@keyframes fcin{to{opacity:1;transform:none}}
.fc img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 38%;z-index:-2;transition:transform .7s cubic-bezier(.2,.7,.2,1),filter .3s;filter:brightness(.82)}.fc::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(0deg,rgba(7,11,24,.92),transparent 72%)}
.fc:hover{text-decoration:none;box-shadow:0 0 0 2px var(--c),0 12px 34px -10px var(--c)}.fc:hover img{transform:scale(1.14);filter:none}.fc span{position:absolute;left:13px;bottom:9px;font-weight:600;font-size:.98rem;text-shadow:0 1px 8px #070b18}.fc.on{box-shadow:0 0 0 2px var(--c)}
.shade{position:fixed;inset:0;z-index:28;background:rgba(4,7,16,.6);opacity:0;pointer-events:none;transition:opacity .35s}.shade.open{opacity:1;pointer-events:auto}
@media (min-width:1001px){body{padding-left:78px}.mtop,.drawer,.drawer-bg{display:none}.phead .fx{left:calc(50% - 50vw + 39px);width:calc(100vw - 78px)}}
@media (max-width:1000px){.side,.fly,.shade{display:none}}
.drawer{width:min(400px,92vw);padding:14px 16px 44px;background:#090e1e;border:0;transition:transform .42s cubic-bezier(.2,.8,.2,1)}.drawer .fg{grid-template-columns:1fr 1fr;gap:10px;margin:8px 0 20px}.drawer .fc{height:92px;animation:none}.drawer .dcl.open .fc{animation:fcin .45s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*24ms + 60ms)}
.drawer .dcl{display:grid;grid-template-rows:0fr;visibility:hidden;transition:grid-template-rows .38s cubic-bezier(.2,.8,.2,1),visibility 0s .38s}.drawer .dcl.open{grid-template-rows:1fr;visibility:visible;transition:grid-template-rows .38s cubic-bezier(.2,.8,.2,1),visibility 0s}.drawer .dcl>div{overflow:hidden;min-height:0;padding:0 3px;margin:0 -3px}
.drawer button.it{display:flex;align-items:center;gap:15px;width:100%;border:0;background:none;color:var(--fg);font:inherit;font-weight:500;font-size:1.06rem;padding:12px 6px;border-radius:12px;text-align:left;cursor:pointer}.drawer button.it svg{color:#7cc8ff}.drawer button.it .ar{margin-left:auto;padding-right:8px;font-size:1.5rem;line-height:1;color:var(--gold);transition:transform .3s}.drawer button.it[aria-expanded=true] .ar{transform:rotate(90deg)}
.drawer a.it{display:flex;align-items:center;gap:15px;border:0;padding:12px 6px;font-size:1.06rem;border-radius:12px}.drawer a.it svg{color:#7cc8ff}.drawer a.it.dl0{background:linear-gradient(135deg,#ffd27e,#f0bb5c);color:#14100a;font-weight:700;padding:14px 16px;margin-top:12px}.drawer a.it.dl0 svg{color:inherit}
@media (prefers-reduced-motion:reduce){.side,.side *,.fly,.fc,.fc img,.drawer,.drawer .dcl,.drawer .ar,.shade{transition:none!important;animation:none!important}.fc{opacity:1;transform:none}}
'''
JS = '''<script>(function(){var s=document.getElementById('side'),b=document.getElementById('clsBtn'),f=document.getElementById('fly'),h=document.getElementById('shade');if(!s)return;var t,pin=false;
function set(o,p){clearTimeout(t);pin=!!p&&o;s.classList.toggle('open',o);f.classList.toggle('open',o);h.classList.toggle('open',o);b.setAttribute('aria-expanded',o);f.setAttribute('aria-hidden',!o);if(o)[].forEach.call(f.querySelectorAll('img[data-src]'),function(i){i.src=i.dataset.src;i.removeAttribute('data-src')})}
function later(o,ms){clearTimeout(t);t=setTimeout(function(){set(o)},ms)}
b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')!=='true'||!pin;set(o,true)});
if(matchMedia('(hover:hover)').matches){b.addEventListener('mouseenter',function(){if(!pin)later(true,130)});[].forEach.call(s.querySelectorAll('.si'),function(x){if(x!==b)x.addEventListener('mouseenter',function(){if(!pin)later(false,240)})});[s,f].forEach(function(x){x.addEventListener('mouseleave',function(e){if(!pin&&!(e.relatedTarget&&(f.contains(e.relatedTarget)||s.contains(e.relatedTarget))))later(false,280)})});f.addEventListener('mouseenter',function(){clearTimeout(t)})}
h.addEventListener('click',function(){set(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape'&&f.classList.contains('open')){set(false);b.focus()}});
var m=document.getElementById('menuBtn'),k=document.getElementById('dclBtn'),w=document.getElementById('dcl');function cl(o){k.setAttribute('aria-expanded',o);w.classList.toggle('open',o);if(o)[].forEach.call(w.querySelectorAll('img[data-src]'),function(i){i.src=i.dataset.src;i.removeAttribute('data-src')})}if(k){k.addEventListener('click',function(){cl(k.getAttribute('aria-expanded')!=='true')});m.addEventListener('click',function(){cl(false)})}
})();</script>'''

def cards(G, path):
    return '<div class="fg">' + ''.join(f'<a class="fc{" on" if path == f"class/{c[0]}.html" else ""}" href="/class/{c[0]}.html" style="--c:{c[2]};--i:{i}"><img data-src="/assets/scenes/{c[0]}-s.webp" alt="" width="480" height="600"><span>{c[1]}</span></a>' for i, c in enumerate(G['CLASSES'])) + '</div>'

def links(G):
    return [('Home', '/')] + [n for n in G['NAV'] if n[0] != 'Classes'] + [('Check your macro', '/check.html'), ('About Ron1n', '/about.html')]

def nav(G, path, active):
    cur = lambda n, h: ' on' if n == active or h == '/' + path or (n == 'Home' and path == 'index.html') else ''
    item = lambda n, h: f'<a class="si{" rp0" if n == "Report" else ""}{cur(n, h)}" href="{h}">{ICON[n]}<span>{n}</span></a>'
    L = links(G); cls = f'<button class="si{cur("Classes", "/classes.html")}" id="clsBtn" type="button" aria-expanded="false" aria-controls="fly">{ICON["Classes"]}<span>Classes</span><span class="ar">›</span></button>'
    return (f'<div class="mtop"><a class="logo" href="/"><img src="/assets/logo-256.png" alt="" width="36" height="36">RONIN</a><button class="menu-btn" id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">☰</button></div>'
            f'<nav class="side" id="side" aria-label="Ronin"><a class="lg0" href="/"><img src="/assets/logo-256.png" alt="Ronin home" width="46" height="46"><span>RONIN</span></a>{item(*L[0])}{cls}{"".join(item(*x) for x in L[1:])}<div class="sp0"></div>'
            f'<a class="si dl0" href="/downloads/Ronin.zip" download>{ICON["Download"]}<span>Download</span></a></nav>'
            f'<div class="fly" id="fly" aria-hidden="true"><div class="ft"><b>Choose your class</b><a href="/classes.html">See all</a></div>{cards(G, path)}</div><div class="shade" id="shade"></div>')

def drawer(G, path):
    L = links(G)
    return ''.join(f'<a class="it" href="{h}">{ICON[n]}{n}</a>' for n, h in L[:1]) + f'<button class="it" id="dclBtn" type="button" aria-expanded="false" aria-controls="dcl">{ICON["Classes"]}Classes<span class="ar" aria-hidden="true">›</span></button><div class="dcl" id="dcl"><div>{cards(G, path)}</div></div>' + ''.join(f'<a class="it" href="{h}">{ICON[n]}{n}</a>' for n, h in L[1:]) + f'<a class="it dl0" href="/downloads/Ronin.zip" download>{ICON["Download"]}Download V{G["VERSION"]}</a>'
