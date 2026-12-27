# Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
"""5.7: one look for the whole site (Ron1n, 26 Dec 2026: "every page like the new start page"). Top bar, menu, sky, footer and colours live only here."""
CF = 'https://www.curseforge.com/wow/addons/ronin'
LINKS = [('Classes', '/classes.html'), ('Guide', '/guide.html'), ('Ronin Tools', '/tools.html'), ('Results', '/results.html'), ('Your reports', '/reports.html')]
MU_CSS = '''.mu{display:inline-flex;align-items:center;justify-content:center;gap:3px;flex:none;width:44px;height:44px;border-radius:50%;border:1px solid rgba(240,187,92,.32);background:rgba(8,12,26,.7);cursor:pointer;padding:0;color:#b9c6e2}.mu[aria-pressed=true] svg,.mu[aria-pressed=false] i{display:none}.mu:hover{border-color:#f0bb5c}
.mu i{width:3px;height:18px;border-radius:2px;background:#f0bb5c}.mu[aria-pressed=true]{border-color:#f0bb5c}.mu[aria-pressed=true] i:nth-of-type(1){transform:scaleY(.5)}.mu[aria-pressed=true] i:nth-of-type(2){transform:scaleY(1)}.mu[aria-pressed=true] i:nth-of-type(3){transform:scaleY(.65)}.mu[aria-pressed=true] i:nth-of-type(4){transform:scaleY(.85)}
@media(max-width:1320px){.nr .nb:not(.go),.top .rt .line{display:none}}@media(max-width:520px){body:has(.lgb) .mu{margin-right:88px}}@media(max-width:380px){.nl,.top .lg{gap:8px!important;letter-spacing:.03em!important}.n1,.top{gap:8px!important}}'''
MU = '<button class="mu" id="mu" type="button" aria-label="Music" title="Music" aria-pressed="false"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M9 4.5 20 2.6v13.1a3.1 2.6 0 1 1-2-2.4V7.2L11 8.4v10.1a3.1 2.6 0 1 1-2-2.4z"/></svg><i></i><i></i><i></i><i></i></button>'
MUSIC = r'''// (c) 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A
// Music, composed for Ronin: off until you press it. Nothing is loaded before that; off = everything is let go again.
// While it plays, this page keeps the music and the next pages open in a frame over it, so nothing is cut off (Ron1n, 27 Dec 2026). Without music every page opens as always.
(function(){var b=document.getElementById('mu'),K='ron1n-music',L=57.6,P=.5,A=window.AudioContext||window.webkitAudioContext,M=null,c,g,wk,f,ui,run=0;if(!b)return;if(!A){b.hidden=true;return}
try{M=parent!==self&&parent.RoninMusic}catch(e){}
function link(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target&&a.target!=='_self'||a.hasAttribute('download'))return;var u=new URL(a.href,location.href);if(u.pathname===location.pathname&&u.search===location.search&&u.origin===location.origin&&u.hash||!/^http/.test(u.protocol)||/^\/(downloads|assets)\//.test(u.pathname)&&u.origin===location.origin)return;return u}
function ours(u){return u.origin===location.origin&&!/^\/api\//.test(u.pathname)}
function mark(o){b.setAttribute('aria-pressed',!!o)}
if(M){M.here(location.href,document.title,mark);b.onclick=function(){M.press()};addEventListener('hashchange',function(){M.here(location.href,document.title,mark)});
document.addEventListener('click',function(e){var u=link(e);if(u&&(!M.on()||!ours(u))){e.preventDefault();top.location.href=u.href}});return}
ui=mark;function get(k){try{return sessionStorage.getItem(k)}catch(e){}}function put(v){try{v?sessionStorage.setItem(K,v):sessionStorage.removeItem(K)}catch(e){}}
function load(x,t){return fetch('/assets/banners.'+t+'?v=1',{cache:'force-cache'}).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(d){return new Promise(function(y,n){x.decodeAudioData(d,y,n)})})}
function off(){run++;wk=null;ui(false);put('');if(!c)return;var x=c,v=g;c=g=null;v.gain.setTargetAtTime(0,x.currentTime,.12);setTimeout(function(){x.close()},600)}
function on(t0){var me=++run,x=c=new A({latencyHint:'playback'}),v=g=x.createGain();v.gain.value=0;v.connect(x.destination);ui(true);t0=t0||Date.now();put(t0);
var ogg=document.createElement('audio').canPlayType('audio/ogg; codecs=opus');
(ogg?load(x,'ogg').catch(function(){return load(x,'mp3')}):load(x,'mp3')).then(function(d){if(me!==run)return;
function go(){if(me!==run)return;var s=x.createBufferSource();s.buffer=d;s.loop=true;s.loopStart=P;s.loopEnd=P+L;s.connect(v);s.start(0,P+(Date.now()-t0)/1000%L);v.gain.setTargetAtTime(.4,x.currentTime,.5);d=null}
if(document.hidden)x.suspend();if(x.state==='running'||document.hidden)return go();
var w=['pointerdown','keydown','touchend'];function wake(e){if(e&&b.contains(e.target))return;wk=null;x.resume().then(function(){w.forEach(function(q){removeEventListener(q,wake,true)});go()})}   // the browser wants one click on every new page first
var done=0,g0=go;go=function(){if(!done){done=1;g0()}};x.resume().then(function(){wk=null;go()});wk=wake;w.forEach(function(q){addEventListener(q,wake,true)})}).catch(function(){if(me===run)off()})}
function press(){wk?wk():c?off():on()}b.onclick=press;
// the next page, over this one
function strip(){if(!f||f.ok)return;f.ok=1;clearTimeout(f.t);f.style.visibility='visible';f.focus();window.requestAnimationFrame=function(){return 0};[].slice.call(document.body.children).forEach(function(e){if(e!==f)e.remove()});document.documentElement.style.overflow='hidden';scrollTo(0,0)}
function open(u){if(f)return;f=document.createElement('iframe');f.title='Ronin';f.allow='fullscreen; clipboard-write';f.style.cssText='position:fixed;inset:0;width:100%;height:100%;border:0;z-index:2147483000;background:#05070f;visibility:hidden';f.onload=strip;f.t=setTimeout(function(){if(!f.ok)location.reload()},7000);history.pushState(null,'',u);f.src=u;document.body.appendChild(f)}
window.RoninMusic={on:function(){return !!c},press:press,here:function(u,t,m){if(!f)return;ui=m;m(!!c);document.title=t;if(location.href!==u)history.replaceState(null,'',u);strip()}};
document.addEventListener('click',function(e){var u=c&&!wk&&c.state==='running'&&link(e);if(u&&ours(u)){e.preventDefault();open(u.href)}});
addEventListener('popstate',function(){if(f)f.contentWindow.location.replace(location.href)});
document.addEventListener('visibilitychange',function(){if(c)document.hidden?c.suspend():c.resume()});   // another tab: silence and no work
var t=+get(K);if(t)addEventListener('load',function(){setTimeout(function(){if(!c)on(t)},300)})})();
'''
CSS = MU_CSS + '''
/* ---------- 5.7 one look ---------- */
:root{--bg:#05070f;--fg:#edf2ff;--mute:#b0bedb;--panel:#0d1530;--panel2:#142046;--line:rgba(110,160,255,.17);--line2:#2a3c6c;--teal:#8fc4ff}
body{background:#05070f;font-weight:500;overflow-x:clip;-webkit-font-smoothing:antialiased}
#sky{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none}main,.nf{position:relative;z-index:1}.fx{display:none}
h1,h2,h3,.big1,.sec h2,.sec h3,.said .big1,.rbox h2,.cc strong{font-family:Poppins,system-ui,sans-serif!important;font-weight:700!important;letter-spacing:-.025em!important;text-wrap:balance}
.big1,.phead h1{font-size:clamp(2.5rem,6.4vw,4.4rem)!important;line-height:1.06!important}
.phead{padding:clamp(118px,16svh,160px) 0 14px}.phead .lede{font-size:1.13rem}
.btn{min-height:52px;padding:0 26px;border-radius:999px;justify-content:center;border-color:rgba(240,187,92,.32);background:rgba(8,12,26,.55);font-weight:700;transition:transform .25s,box-shadow .25s,border-color .25s}.btn:hover{border-color:var(--gold);transform:translateY(-2px)}
.btn.primary,.btn.dlg{background:linear-gradient(100deg,#ffd78a,#e2a33e);color:#120c02;border-color:transparent;box-shadow:0 14px 50px -14px rgba(240,187,92,.75);animation:none}.btn.primary:hover,.btn.dlg:hover{background:linear-gradient(100deg,#ffe0a3,#eab052)}
.panel,.mcard,.steps li,.quick li,details.faq,details.tcls,.stat,.rbox,.adm{background:linear-gradient(160deg,rgba(18,29,64,.86),rgba(9,14,32,.9));border-color:rgba(110,160,255,.17)}
.stabs{top:92px!important}.stabs button b,.stabs button{letter-spacing:-.01em}.tsay{top:84px!important}.steps+h2,.quick+h2,.howto+h2{margin-top:52px}
html{scroll-padding-top:96px}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.n1{position:fixed;z-index:20;inset:0 0 auto;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:14px clamp(16px,4vw,48px)}.n1::before{content:"";position:absolute;inset:0 0 -34px;z-index:-1;background:linear-gradient(#05070f 45%,rgba(5,7,15,0));opacity:0;transition:opacity .4s;pointer-events:none}.n1.solid::before{opacity:1}
.n1 a{text-decoration:none}.nl{display:inline-flex;align-items:center;gap:12px;font-weight:700;letter-spacing:.08em;color:#fff}.nl:hover{text-decoration:none}.nl img{width:40px;height:40px}.n1 nav{display:flex;gap:30px;font-size:.97rem}.n1 nav a{color:#b9c6e2;padding:10px 0;border-bottom:2px solid transparent}.n1 nav a:hover{color:#fff}.n1 nav a[aria-current]{color:#fff;border-color:var(--gold)}
.nr{display:flex;gap:10px;align-items:center}body:has(.lgb) .nr{padding-right:92px}.nb{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 20px;border-radius:999px;font-weight:700;font-size:.95rem;border:1px solid rgba(240,187,92,.32);background:rgba(8,12,26,.55);color:#fff;white-space:nowrap}.nb:hover{border-color:var(--gold);text-decoration:none}.nb.go{background:linear-gradient(100deg,#ffd78a,#e2a33e);color:#120c02;border-color:transparent;box-shadow:0 14px 50px -14px rgba(240,187,92,.75)}
.nm{display:none;width:46px;height:46px;border-radius:50%;border:1px solid rgba(240,187,92,.32);background:rgba(8,12,26,.7);color:#fff;font-size:1.2rem;cursor:pointer}
.nx{position:fixed;inset:0;z-index:40;background:rgba(5,7,15,.97);display:flex;flex-direction:column;justify-content:center;gap:4px;padding:70px 32px 30px;overflow-y:auto;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}.nx.on{opacity:1;visibility:visible}.nx a{color:#fff;font-weight:700;font-size:clamp(1.5rem,7vw,2.1rem);padding:9px 0;text-decoration:none}.nx a.g{color:var(--gold)}.nx .nm{display:block;position:absolute;top:14px;right:16px}
.lgb{top:15px!important;right:clamp(16px,4vw,48px)!important;z-index:21!important}.lgb>button{border-radius:999px!important;border-color:rgba(240,187,92,.32)!important;background:rgba(8,12,26,.7)!important}
@media(max-width:1240px){.n1 nav{gap:20px}}@media(max-width:1180px){.n1 nav,.nr .nb:not(.go){display:none}.nm{display:block}.nr,body:has(.lgb) .nr{padding-right:0}body:has(.lgb) .nr .nb.go{margin-right:88px}.lgb{right:calc(clamp(16px,4vw,48px) + 56px)!important;top:15px!important}}@media(max-width:520px){.nr .nb.go{display:none}.nr{padding-left:0}}
.nf{margin-top:60px;padding:64px 0 34px;background:#070b19;border-top:1px solid rgba(240,187,92,.2);color:#8f9fc2;font-size:1rem}.nf a{color:#b9c6e2;text-decoration:none;display:inline-block;padding:7px 0}.nf a:hover{color:var(--gold)}.nw{width:min(1160px,calc(100% - 40px));margin:auto}
.ng{display:grid;grid-template-columns:minmax(0,1.7fr) repeat(3,minmax(0,1fr));gap:36px 30px}.ng p{margin:14px 0 20px;max-width:19em;color:#b9c6e2}.ng nav{display:flex;flex-direction:column;align-items:flex-start}.ng nav b{color:#fff;margin-bottom:8px}.nf a.nl{color:#fff;display:inline-flex}.nf a.nb{display:inline-flex;padding:0 20px;color:#120c02}
.nt{margin:44px 0 0;padding:24px 0;border-top:1px solid #1b2747;font-size:.84rem}.nt p{margin:0 0 8px;max-width:74em}.nt a{display:inline;padding:0;text-decoration:underline;text-underline-offset:3px}.nz{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 30px;align-items:center;border-top:1px solid #1b2747;padding-top:20px;font-size:.88rem}.nz nav{display:flex;flex-wrap:wrap;gap:2px 22px}
@media(max-width:860px){.ng{grid-template-columns:1fr 1fr}.ng>div{grid-column:1/-1}.nz{flex-direction:column;align-items:flex-start}}
/* 27 Dec 2026: nothing moves for ever, nothing is blurred again and again */
.btn.rep,.btn.dlg,.btn.rep .dot{animation:none!important}.quick li,.pvpb,.pvpb *{animation-iteration-count:2!important}.caret{animation-iteration-count:12!important}.lite *,.lite *::before{backdrop-filter:none!important}
@media(prefers-reduced-motion:reduce){.btn,.nx,.n1::before{transition:none}}
'''
SKY = r'''// (c) 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A  The sky of every page: gold threads and dust. Menu and top bar.
(function(){var $=function(q){return document.getElementById(q)},n=$('n1'),x=$('nx'),b=$('nm');function mo(o){x.classList.toggle('on',o);b.setAttribute('aria-expanded',o);if(o)x.querySelector('button').focus()}
b.onclick=function(){mo(true)};x.onclick=function(){mo(false)};addEventListener('keydown',function(e){if(e.key==='Escape'&&x.classList.contains('on')){mo(false);b.focus()}});
function s(){n.classList.toggle('solid',scrollY>30)}addEventListener('scroll',s,{passive:true});s();
var v=$('sky'),c=v.getContext('2d');if(!c)return;var still=matchMedia('(prefers-reduced-motion:reduce)').matches,W,H,R,S,w0;
function size(){R=Math.min(1,devicePixelRatio||1);W=w0=innerWidth;H=innerHeight;v.width=W*R;v.height=H*R;S=[];for(var i=0;i<(W<700?26:60);i++)S.push({x:Math.random()*W,y:Math.random()*H,r:Math.pow(Math.random(),3)*3.2+.5,v:.1+Math.random()*.35,a:.15+Math.random()*.5,h:Math.random()*6.28,b:i%7==0})}size();
addEventListener('resize',function(){if(innerWidth!==w0){size();if(still)draw(1e6)}});
var d=document.createElement('canvas');d.width=d.height=64;var k=d.getContext('2d'),g=k.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,232,180,1)');g.addColorStop(.25,'rgba(240,187,92,.55)');g.addColorStop(1,'rgba(240,187,92,0)');k.fillStyle=g;k.fillRect(0,0,64,64);
function draw(now){var t=now/1000,q=scrollY;c.setTransform(R,0,0,R,0,0);c.clearRect(0,0,W,H);
for(var k=0;k<3;k++){var y=H*(.5+.3*Math.sin(q/H*.9+k*2.1)),a=H*(.07+.035*k),f=.5+.5*Math.sin(q/H*1.6+k*2);c.beginPath();for(var i=0;i<=48;i++){var u=i/48,X=-20+(W+40)*u,Y=y+Math.sin(u*5+t*.35+k*1.7+q/900)*a+Math.sin(u*11-t*.22+k)*a*.3;i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle='rgba(240,187,92,'+(.03+.04*f)+')';c.lineWidth=7;c.stroke();c.strokeStyle=k==1?'rgba(110,170,255,'+(.1+.16*f)+')':'rgba(255,214,140,'+(.12+.24*f)+')';c.lineWidth=1.2;c.stroke()}
S.forEach(function(s){if(!still){s.y-=s.v;s.x+=Math.sin(t*.6+s.h)*.16;if(s.y<-12)s.y=H+10}var r=(s.b?5:2.4)*s.r;c.globalAlpha=s.a*(.5+.3*Math.sin(t*1.3+s.h));c.drawImage(d,s.x-r,s.y-r,r*2,r*2)});c.globalAlpha=1}
var ls=0,av=16,n0=0,lv=0,gap=30;function pace(now){var d=now-ls;ls=now;if(d<250){av+=(d-av)*.05;if(++n0>100&&av>27){n0=0;av=16;lv++;gap=66;document.documentElement.classList.add('lite')}}}   // a slow device: fewer pictures, no mist; still slow: the sky stands still
var l=0;function loop(now){if(document.hidden||lv>1)return;requestAnimationFrame(loop);pace(now);if(now-l<gap)return;l=now;draw(now)}   // 30 pictures a second are enough here
if(still)draw(1e6);else{requestAnimationFrame(loop);document.addEventListener('visibilitychange',function(){if(!document.hidden)requestAnimationFrame(loop)})}})();
'''
def _l(path, menu=False): return ''.join(f'<a href="{h}"{" aria-current=page" if h == "/" + path or h == "/classes.html" and path.startswith("class/") else ""}>{n}</a>' for n, h in LINKS)
def top(path):
    client = '<a class="{}" href="/client.html">Ronin Client</a>'
    return (f'<canvas id="sky" aria-hidden="true"></canvas><header class="n1" id="n1"><a class="nl" href="/"><img src="/assets/logo-256.png" alt="" width="40" height="40">RONIN</a><nav aria-label="Ronin">{_l(path)}</nav>'
            f'<div class="nr">{MU}{client.format("nb")}<a class="nb go" href="{CF}" target="_blank" rel="noopener">Get Ronin</a><button class="nm" id="nm" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nx">☰</button></div></header>'
            f'<div class="nx" id="nx"><button class="nm" type="button" aria-label="Close menu">×</button>{_l(path)}{client.format("")}<a href="/review.html">Reviews</a><a class="g" href="{CF}">Get Ronin</a></div>')
def foot(kofi, patreon, gseu):
    o = 'target="_blank" rel="noopener"'
    return f'''<footer class="nf"><div class="nw"><div class="ng"><div><a class="nl" href="/"><img src="/assets/logo-256.png" alt="" width="44" height="44">RONIN</a><p>Free GSE macros for Retail and WoW: Forever.</p><a class="nb go" href="{CF}" {o}>Get Ronin</a></div>
<nav aria-label="Ronin"><b>Ronin</b><a href="/classes.html">Classes</a><a href="/guide.html">Guide</a><a href="/tools.html">Ronin Tools</a><a href="/results.html">Results</a><a href="/client.html">Ronin Client</a></nav>
<nav aria-label="Better together"><b>Better together</b><a href="/reports.html">Your reports</a><a href="/review.html">Reviews</a><a href="/learned.html">What we fixed</a><a href="/known-issues.html">Known issues</a><a href="/about.html">About Ron1n</a><a href="/about.html#support">Support Ronin</a></nav>
<nav aria-label="Links"><b>Links</b><a href="{CF}" {o}>CurseForge</a><a href="{kofi}" {o}>Ko-fi</a><a href="{patreon}" {o}>Patreon</a><a href="{gseu}" {o}>GSE United</a></nav></div>
<div class="nt"><p>World of Warcraft, Warcraft and Blizzard Entertainment are trademarks or registered trademarks of Blizzard Entertainment, Inc. Ronin is a fan project. It is not made, checked or supported by Blizzard Entertainment.</p><p>GSE is a separate add-on by its own authors. Ronin is made with the help of AI: <a href="/about.html#ai">how it is made</a>.</p></div>
<div class="nz"><span>© 2026 Ron1n90c (Ron1n). All rights reserved.</span><nav aria-label="Legal"><a href="/terms.html">Terms</a><a href="/privacy.html">Privacy</a><a href="/cookies.html">Cookies</a><a href="/copyright.html">Copyright</a></nav></div></div></footer><script src="/assets/sky.js?v=2" defer></script><script src="/assets/music.js?v=2" defer></script>'''
