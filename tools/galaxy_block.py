# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""The Ronin galaxy (Ron1n, 24 Dec 2026: "oare putem face pe website-ul nostru sa fie 3D?"): start page = our real macros, Ronin Tools = the player's own fight.
Drawing: public/assets/galaxy.js (own WebGL, no library). Without WebGL, on a very slow device or before it starts: the picture galaxy.webp."""
import json, os, hashlib
H = os.path.dirname(os.path.abspath(__file__))
V = hashlib.sha1(open(H + '/../public/assets/galaxy.js', 'rb').read()).hexdigest()[:8]
CSS = '''<style>.gx{position:relative;overflow:hidden;isolation:isolate}.gx canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:grab;opacity:0;transition:opacity .8s}.gx canvas:active{cursor:grabbing}.gx.live canvas{opacity:1}
.gx-l{position:absolute;inset:0;z-index:1;pointer-events:none;overflow:hidden;opacity:0}.gx.live .gx-l{opacity:1}.gx-l button{position:absolute;left:0;top:0;pointer-events:auto;border:0;border-radius:10px;background:none;color:#fff;font:600 .95rem/1.15 Poppins,sans-serif;white-space:nowrap;text-shadow:0 0 14px var(--c),0 0 4px #070b18,0 1px 3px #070b18;padding:12px 8px;cursor:pointer;transition:opacity .4s;text-align:center}.gx-l button:hover,.gx-l button[aria-pressed=true]{color:var(--c)}.gx-l button:focus-visible{outline:2px solid var(--gold);outline-offset:-4px}.gx-l small{display:block;font-weight:500;font-size:.82rem;color:#c9d6f0}
.gxh{position:relative;overflow:hidden}.gxh .gx{height:min(88vh,880px)}.gxh .gx>img{-webkit-mask:linear-gradient(transparent,#000 10%,#000 90%,transparent);mask:linear-gradient(transparent,#000 10%,#000 90%,transparent)}.gxh .gx>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .8s}.gxh .gx.live>img{opacity:0}
.gxt{position:absolute;z-index:3;left:max(28px,calc(50vw - 640px));top:46px;max-width:300px;pointer-events:none}.gxt a{pointer-events:auto}.gxt h2{margin:0 0 .3em;font-size:clamp(1.9rem,3.6vw,2.9rem);line-height:1.08}.gxt p{color:#c9d6f0;margin:0 0 .7em}.gxt .hint{color:var(--mute);font-size:.94rem}
.gxc{position:absolute;z-index:4;left:50%;bottom:30px;transform:translate(-50%,24px);opacity:0;visibility:hidden;transition:opacity .35s,transform .35s,visibility .35s;display:flex;align-items:center;gap:20px;max-width:calc(100% - 32px);background:rgba(10,16,36,.94);border:1px solid var(--c,var(--line2));border-radius:18px;padding:14px 16px 14px 20px;box-shadow:0 12px 50px -18px var(--c,#000)}.gxc.on{opacity:1;visibility:visible;transform:translate(-50%,0)}.gxc b{display:block;font-size:1.15rem;color:#fff}.gxc span{color:#c9d6f0;font-size:.93rem}.gxc .btn{white-space:nowrap;margin:0}.gxc button{border:0;background:none;color:#c9d6f0;font:400 1.7rem/1 Poppins,sans-serif;width:44px;height:44px;margin:0 -8px 0 -14px;cursor:pointer;border-radius:10px}.gxc button:hover{color:#fff}
@media (min-width:1001px){.side~.gxh .gxt{left:max(120px,calc(50vw - 560px))}}
@media (max-width:860px){.gxt{position:static;max-width:none;padding:26px 20px 0;text-align:center}.gxh .gx{height:min(124vw,74vh);min-height:400px}.gx-l button{font-size:.82rem;padding:13px 5px}.gxc{bottom:18px;width:calc(100% - 32px);justify-content:space-between;gap:12px}.gxc .btn{padding-left:16px;padding-right:16px}}
@media (prefers-reduced-motion:reduce){.gx canvas,.gx-l button,.gxc,.gxh .gx>img{transition:none}}
.gxf{background:#070b18;height:min(112vw,560px);border-radius:16px;margin:14px 0 6px;border:1px solid var(--line2)}.gxb{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 6px}</style>'''


def data(classes):
    d = json.load(open(H + '/macros.json')); out = []; seen = set()
    for slug, name, col in classes:
        m = []
        for g in d['groups']:
            for s in g['seqs']:
                if g['class'] == name and s['key'] not in seen and not (g['role'] == 'Heal' and s.get('aoe')): seen.add(s['key']); m.append(len(s.get('core') or []))
        out.append({'n': name, 'c': col, 's': slug, 'm': m})
    return out


def home(classes, n_seq):
    D = data(classes); n = sum(len(x['m']) for x in D); assert abs(n - n_seq) <= 1, (n, n_seq)
    return f'''<section class="gxh" id="galaxy" style="padding:0" aria-label="Ronin galaxy"><div class="gxt"><span class="rust">Powered by Rust</span><h2>Every star is a macro</h2>
<p>All {n_seq} Ronin macros, with their core spells around them. Every spark is a key press on its way, the way our simulator plays them.</p><p class="hint">Turn it with your finger or mouse. Choose a class.</p></div>
<div class="gx" id="gx"><img src="/assets/galaxy.webp" alt="The Ronin galaxy: twelve arms in class colours around a golden core" width="1600" height="900" loading="lazy" decoding="async">
<div class="gxc" id="gxc" aria-live="polite"><div><b></b><span></span></div><a class="btn big" href="/classes.html">See macros</a><button type="button" aria-label="Back to all classes">&times;</button></div></div></section>
<script>(function(){{var D={json.dumps(D, separators=(",", ":"))},b=document.getElementById('gx'),c=document.getElementById('gxc'),ok=0;
function pick(i){{if(i<0){{c.classList.remove('on');return}}var x=D[i];c.style.setProperty('--c',x.c);c.querySelector('b').textContent=x.n;c.querySelector('span').textContent=x.m.length+(x.m.length==1?' macro':' macros');c.querySelector('a').href='/class/'+x.s+'.html';c.classList.add('on')}}
c.querySelector('button').addEventListener('click',function(){{if(window.GX)GX.focus(-1)}});function go(){{if(ok)return;ok=1;var s=document.createElement('script');s.src='/assets/galaxy.js?v={V}';s.onload=function(){{window.GX=RoninGalaxy.macros(b,D,pick)}};document.head.appendChild(s)}}
if(!window.IntersectionObserver)return;var o=new IntersectionObserver(function(e){{if(e.some(function(z){{return z.isIntersecting}})){{o.disconnect();go()}}}},{{rootMargin:'300px'}});o.observe(b)}})();</script>'''


# Ronin Tools: h = the result panel, tl = [[second, spell], ...], len = seconds
FIGHT = '''// a picture for friends: no player name on it, only the class, the boss, the spells
var CLASS='';function poster(g,x){var w=1080,h=1350,c=document.createElement('canvas'),k=c.getContext('2d'),im=new Image();c.width=w;c.height=h;im.src='/assets/logo-256.png';
return Promise.all([im.decode(),document.fonts?document.fonts.load('700 60px Poppins'):0,document.fonts?document.fonts.load('600 30px Poppins'):0]).then(function(){var b=k.createLinearGradient(0,0,0,h);b.addColorStop(0,'#0c1636');b.addColorStop(.5,'#060a18');b.addColorStop(1,'#0a1230');k.fillStyle=b;k.fillRect(0,0,w,h);
k.globalCompositeOperation='lighter';k.drawImage(g.picture(w,970),0,150);k.globalCompositeOperation='source-over';k.drawImage(im,56,52,104,104);k.textBaseline='alphabetic';k.fillStyle='#fff';k.font='700 46px Poppins,sans-serif';k.fillText('RONIN',182,100);k.fillStyle='#8cc8ff';k.font='600 27px Poppins,sans-serif';k.fillText('My fight as a galaxy',182,142);
k.textAlign='center';var t=x.boss||CLASS||'World of Warcraft',f=62;do{k.font='700 '+f+'px Poppins,sans-serif';f-=3}while(k.measureText(t).width>w-110&&f>26);k.fillStyle='#ffd27e';k.fillText(t,w/2,1196);k.fillStyle='#dbe5ff';k.font='600 31px Poppins,sans-serif';k.fillText((x.boss&&CLASS?CLASS+' · ':'')+mmss(x.len)+' · '+x.casts+' casts',w/2,1246);k.fillStyle='#8cc8ff';k.fillText('ron1n.cc/tools',w/2,1306);k.textAlign='left';k.fillStyle='#64749c';k.font='500 17px Poppins,sans-serif';k.fillText('© 2026 Ron1n90c',56,1322);
return new Promise(function(z){c.toBlob(z,'image/png')})}).then(function(bl){var F=new File([bl],'Ronin_Galaxy.png',{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[F]})&&matchMedia('(pointer:coarse)').matches)return navigator.share({files:[F],text:'My fight as a galaxy. ron1n.cc/tools'}).then(function(){return'Shared. Thank you!'},function(e){if(e&&e.name=='AbortError')return'';return dl(bl)});return dl(bl)})}
function dl(bl){var a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download='Ronin_Galaxy.png';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},9e3);return'Saved as Ronin_Galaxy.png. There is no player name on it.'}
function galaxy(h,x,many){var w=el('div','gx gxf'),bar=el('div','gxb'),b=el('button','btn','Play it again'),t=el('p','hint',(many?'Your longest fight: '+x.name+', '+mmss(x.len)+'. ':'')+'The fight starts at the core and runs outward'+(x.len>=84&&x.len<=540?', one turn a minute':'')+'. Every point of light is one cast at its second, a gap is a quiet moment. The stars outside are your spells: bigger means more often. Tap one to see only its casts.');
h.appendChild(el('h3',null,'Your fight as a galaxy'));h.appendChild(w);b.type='button';bar.appendChild(b);var pc=el('button','btn primary','Make a picture to share');pc.type='button';bar.appendChild(pc);var pm=el('p','hint');pm.setAttribute('role','status');h.appendChild(bar);h.appendChild(pm);h.appendChild(t);function no(){[w,bar,pm,t].forEach(function(z){z.remove()});var q=[].filter.call(h.querySelectorAll('h3'),function(z){return z.textContent=='Your fight as a galaxy'})[0];if(q)q.remove()}
function go(){var g=RoninGalaxy.fight(w,x.tl,x.len);if(!g)return no();b.addEventListener('click',function(){g.focus(-1);g.again()});pc.addEventListener('click',function(){pc.disabled=true;poster(g,x).then(function(m){pm.textContent=m},function(){pm.textContent='This browser could not make the picture.'}).then(function(){pc.disabled=false})})}
if(window.RoninGalaxy)setTimeout(go);else{var s=document.createElement('script');s.src='/assets/galaxy.js?v=%s';s.onload=go;s.onerror=no;document.head.appendChild(s)}}
''' % V
