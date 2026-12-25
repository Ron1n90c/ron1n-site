# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""5.5: the review page and the privacy page. Not linked and not in the sitemap until tools/REVIEW_LIVE exists (Ron1n's yes)."""
import json
import class_pages as CP
CSS = '''<style>
.rv{display:grid;grid-template-columns:1fr 1fr;gap:26px;align-items:start}@media (max-width:860px){.rv{grid-template-columns:1fr}}
.rbox{background:#0f1730;border-radius:22px;padding:28px}.rbox h2{font:400 2rem/1.15 Marcellus,Georgia,serif;letter-spacing:0;color:#fff;margin:0 0 6px}.rbox h3{font-size:1.05rem;margin:18px 0 6px;color:#fff}
.dsc{min-height:50px;padding:0 20px;border:0;border-radius:12px;background:#5865f2;color:#fff;font:600 1rem Poppins,sans-serif;display:inline-flex;align-items:center;gap:11px;cursor:pointer;text-decoration:none;transition:background .2s,transform .15s,box-shadow .25s}.dsc:hover{background:#4752c4;text-decoration:none;transform:translateY(-1px);box-shadow:0 10px 30px -8px #5865f2}.dsc img{width:24px}
.stars{display:flex;gap:4px;border:0;padding:0;margin:10px 0 14px}.stars label{cursor:pointer;font-size:2.5rem;line-height:1;color:#33406a;transition:color .15s,transform .15s,text-shadow .2s;position:relative}.stars input{position:absolute;opacity:0;inset:0}
.stars label:has(~ label input:checked),.stars label:has(input:checked){color:#f0bb5c;text-shadow:0 0 18px rgba(240,187,92,.6)}
.stars:hover label{color:#33406a;text-shadow:none}.stars label:hover,.stars label:has(~ label:hover){color:#ffd27e!important;transform:translateY(-3px);text-shadow:0 0 22px rgba(240,187,92,.8)!important}.stars label:has(input:focus-visible){outline:2px solid #fff;border-radius:8px}
.rbox textarea{width:100%;min-height:120px;resize:vertical;border-radius:14px;border:1px solid var(--line2);background:#0a1024;color:#fff;padding:14px;font:inherit}.rbox select{min-height:48px;border-radius:12px;border:1px solid var(--line2);background:#0a1024;color:#fff;padding:0 14px;font:inherit;width:100%;margin:4px 0}
.rbox .ck{display:flex;gap:10px;align-items:center;margin:12px 0 18px;color:#dbe4f7}.rbox .ck input{width:20px;height:20px;accent-color:#f0bb5c}
.rmsg{min-height:1.6em;color:var(--gold);margin:12px 0 0}.rlist{display:grid;gap:26px;margin:26px 0 50px;max-width:760px}.rlist article b{color:#f0bb5c;font-size:1.3rem;letter-spacing:3px}.rlist article p{margin:.3em 0;color:#eaf0fb;white-space:pre-wrap;overflow-wrap:anywhere}.rlist article small{color:var(--mute)}.rlist .rep2{border-left:3px solid var(--gold);padding-left:16px;margin:12px 0 0}
.who{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:0 0 26px}.who button{background:none;border:0;color:#c9d6f0;font:inherit;cursor:pointer;text-decoration:underline;min-height:44px}.who button:hover{color:#fff}
.adm{background:#0f1730;border-radius:18px;padding:22px;margin:16px 0}.adm textarea{min-height:70px}.adm .cta{margin:10px 0 0}
[hidden]{display:none!important}
</style>'''
JS = r'''<script>(function(){var $=function(i){return document.getElementById(i)},H={'content-type':'application/json','x-ronin':'1'},ME={},SP=JSON.parse($('specs').textContent);
var post=function(u,b){return fetch(u,{method:'POST',headers:H,body:JSON.stringify(b||{})}).then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error(j.error||'Please try again.');return j})})};
var name=function(t){return t==='ronin'?'Ronin':SP[t]||t},star=function(n){return '★★★★★'.slice(0,n)+'☆☆☆☆☆'.slice(0,5-n)};
var MSG={'login-again':'The login did not finish. Please try again.','login-stopped':'Login stopped. Nothing was saved.','login-not-ready':'The login is not ready yet.','soon':'Reviews open soon. Nothing was saved.'};var m=MSG[location.hash.slice(1)];if(m){$('note').textContent=m;history.replaceState(null,'',location.pathname)}
function fill(f){var t=f.dataset.t||f.spec.value,r=(ME.mine||[]).filter(function(x){return x.target===t})[0],s=f.querySelector('.rmsg');f.reset2=1;[].forEach.call(f.star,function(i){i.checked=!!r&&+i.value===r.stars});f.text.value=r&&r.text||'';f.show.checked=!!(r&&r.shown);s.textContent=r?(r.status==='ok'?'Your review is online.':r.status==='no'?'This one is not online. You can change it and send it again.':'Thank you! Ron1n reads it before it appears.'):''}
function admin(){fetch('/api/admin/reviews').then(function(r){return r.json()}).then(function(j){var A=$('adm');A.hidden=false;var L=$('admlist');L.innerHTML='';(j.reviews||[]).forEach(function(r){var d=document.createElement('div');d.className='adm';d.innerHTML='<b></b> <small></small><p style="white-space:pre-wrap"></p><textarea aria-label="Your answer" placeholder="Your answer (optional)"></textarea><div class="cta"></div>';d.querySelector('b').textContent=star(r.stars)+' '+name(r.target);d.querySelector('small').textContent=r.name+', '+r.updated+', '+({ok:'online','new':'waiting',no:'not online'})[r.status];d.querySelector('p').textContent=r.text||'(no text)';var t=d.querySelector('textarea');t.value=r.reply||'';[['ok','Put online'],['no','Keep offline']].forEach(function(z){var b=document.createElement('button');b.className='btn';b.type='button';b.textContent=z[1];b.onclick=function(){post('/api/admin/review',{id:r.id,status:z[0],reply:t.value}).then(admin,function(e){alert(e.message)})};d.querySelector('.cta').appendChild(b)});L.appendChild(d)});if(!(j.reviews||[]).length)L.textContent='No reviews yet.'})}
function me(){return fetch('/api/me',{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){ME=j;$('out').hidden=j.in;$('inn').hidden=!j.in;if(!j.live&&!j.in)$('soon').hidden=false;if(j.in){$('uname').textContent=j.name;[].forEach.call(document.querySelectorAll('form.rbox'),fill);if(j.admin)admin()}},function(){$('note').textContent='The reviews could not load. Please try again in a minute.'})}
[].forEach.call(document.querySelectorAll('form.rbox'),function(f){if(f.spec)f.spec.onchange=function(){fill(f)};f.onsubmit=function(e){e.preventDefault();var s=[].filter.call(f.star,function(i){return i.checked})[0],o=f.querySelector('.rmsg');if(!s){o.textContent='Pick your stars first.';return}var b=f.querySelector('button');b.disabled=true;post('/api/review',{target:f.dataset.t||f.spec.value,stars:+s.value,text:f.text.value,showName:f.show.checked}).then(function(){return me()},function(e){o.textContent=e.message}).then(function(){b.disabled=false})}});
$('lo').onclick=function(){post('/api/logout').then(function(){location.reload()})};var sure=0;$('del').onclick=function(){if(!sure){sure=1;this.textContent='Yes, delete my account and all my reviews';return}post('/api/delete-me').then(function(){location.reload()},function(e){$('note').textContent=e.message})};
me();fetch('/api/reviews').then(function(r){return r.json()}).then(function(j){var L=$('rlist');(j.reviews||[]).forEach(function(r){var a=document.createElement('article');a.innerHTML='<b></b><p></p><small></small>';a.querySelector('b').textContent=star(r.stars);a.querySelector('b').setAttribute('aria-label',r.stars+' of 5 stars');a.querySelector('p').textContent=r.text||'';a.querySelector('small').textContent=name(r.target)+', '+(r.shown||'a player')+', '+r.updated.slice(0,10);if(r.reply){var d=document.createElement('div');d.className='rep2';d.innerHTML='<small>Ron1n</small><p></p>';d.querySelector('p').textContent=r.reply;a.appendChild(d)}L.appendChild(a)});if(L.children.length)$('all').hidden=false;var g=j.score&&j.score.ronin;if(g&&g.a)$('avg').textContent=g.a+' of 5 stars, from '+g.n+' players'})
})();</script>'''

def specs(G):
    out = {}
    for c in G['CLASSES']:
        for g in CP.groups(G, c[1]):
            if 'any tree' in g['name']: continue
            n = CP.short(g['name'], c[1]); out[f'{g["world"]}:{c[0]}:{CP.slug(n)}'] = f'{n} {c[1]}, {"Retail" if g["world"] == "retail" else "WoW: Forever"}'
    return out

def form(title, sub, extra, target):
    st = ''.join(f'<label aria-label="{i} star{"s" if i > 1 else ""}"><input type="radio" name="star" value="{i}">★</label>' for i in range(1, 6))
    return f'''<form class="rbox"{f' data-t="{target}"' if target else ''}><h2>{title}</h2><p class="mute" style="margin:0">{sub}</p>{extra}<fieldset class="stars">{st}</fieldset>
<label><span class="mute">What can we do better?</span><textarea name="text" maxlength="800"></textarea></label><label class="ck"><input type="checkbox" name="show">Show my Discord name</label><button class="btn primary" type="submit">Send review</button><p class="rmsg" aria-live="polite"></p></form>'''

def review(G):
    S = specs(G); cur = None; opt = ''
    for k, v in sorted(S.items(), key=lambda x: (x[0].split(':')[1], x[0].split(':')[0] != 'retail', x[1])):
        cl = k.split(':')[1]
        if cl != cur: opt += ('</optgroup>' if cur else '') + f'<optgroup label="{next(c[1] for c in G["CLASSES"] if c[0] == cl)}">'; cur = cl
        opt += f'<option value="{k}">{v}</option>'
    body = f'''<main class="wrap"><header class="phead"><h1 class="big1" style="font-size:clamp(2.6rem,6vw,4rem)">Tell us how it plays</h1><p class="lede">Good or bad, both help. Ron1n reads every review before it appears, and bad ones appear too. Only insults and spam stay out.</p><p id="avg" class="gold"></p></header>
<p id="note" class="gold" role="status"></p>
<div id="out" hidden><div class="rbox" style="max-width:520px"><h2>Login to write</h2><p class="mute">One account, so every review comes from a real player.</p><a class="dsc" href="/api/auth/login"><img src="/assets/discord-white.png" alt="">Login with Discord</a>
<p class="mute" style="margin:18px 0 0">We see your Discord name and a code that belongs to you. We never see your password, email, messages or servers. <a href="/privacy.html">Privacy</a></p><p id="soon" class="gold" hidden style="margin:14px 0 0">Reviews open soon.</p></div></div>
<div id="inn" hidden><div class="who"><b id="uname"></b><button type="button" id="lo">Log out</button><button type="button" id="del">Delete my account</button></div>
<div class="rv">{form('Ronin', 'The add-on, the site, everything.', '', 'ronin')}{form('One specialization', 'How does your macro play?', f'<label><span class="mute" style="display:block;margin-top:14px">Your specialization</span><select name="spec">{opt}</optgroup></select></label>', None)}</div></div>
<section id="adm" hidden><h2>Reviews to read</h2><p class="mute">Only you see this part.</p><div id="admlist"></div></section>
<section id="all" hidden><h2>What players say</h2><div class="rlist" id="rlist"></div></section>
<script type="application/json" id="specs">{json.dumps(S)}</script></main>{JS}'''
    return G['page']('review.html', 'Reviews · Ronin GSE macros', 'What players say about Ronin, the free GSE macros for Retail and WoW: Forever.', body, 'Review', CP.CSS + CSS)

def privacy(G, contact):
    body = f'''<main class="wrap"><header class="phead"><h1 class="big1" style="font-size:clamp(2.6rem,6vw,4rem)">Privacy</h1><p class="lede">Short and plain: what this site knows, and what it never knows.</p></header>
<section style="max-width:760px;padding-top:10px"><h2>When you only read</h2><p>No cookies, no tracking, no advertising. The site runs on Cloudflare, which handles your IP address to deliver the pages and to stop attacks.</p>
<h2>When you send a report or a combat log</h2><p>The text or the packed log, without names: your browser replaces every player name before it sends the log. We read it to fix the macros. Logs and the text of reports are deleted after 30 days at the latest. To stop floods we count how much one sender sends in a day: with a scrambled code made from the IP address, deleted the next day. The address itself is not stored.</p>
<h2>When you log in with Discord</h2><p>You do it yourself, only to write a review. We keep a scrambled code made from your Discord ID (never the ID itself), your display name and your reviews. One cookie keeps you logged in for 30 days. We never get your password, email, messages or servers.</p>
<p>Your name appears next to a review only when you tick the box.</p>
<h2>Delete everything</h2><p>Log in, press Delete my account: your code, your name, your login and all your reviews are gone at once.</p>
<h2>Your rights</h2><p>You can ask what we keep about you, correct it, get a copy, or have it deleted. You can also complain to a data protection authority. The legal reason is your own consent, and you can take it back at any time.</p>
<h2>Spell icons</h2><p>Where a talent tree shows spell icons, your browser loads them from Blizzard Entertainment, which sees your IP address like any website you open.</p>
<h2>Who is responsible</h2><p>{contact}</p></section></main>'''
    return G['page']('privacy.html', 'Privacy · Ronin GSE macros', 'What ron1n.cc keeps, and what it never keeps.', body, '', CP.CSS)
