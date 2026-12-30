// (c) 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A
// "Welcome home", composed for Ronin (film/trailer/home_music.py): off until you press it. Nothing is loaded before that; off = everything is let go again.
// While it plays, this page keeps the music and the next pages open in a frame over it, so nothing is cut off (Ron1n, 27 Dec 2026). Without music every page opens as always.
(function(){var b=document.getElementById('mu'),K='ron1n-music',L=64,P=.5,A=window.AudioContext||window.webkitAudioContext,M=null,c,g,wk,f,ui,run=0;if(!b)return;if(!A){b.hidden=true;return}
try{M=parent!==self&&parent.RoninMusic}catch(e){}
function link(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target&&a.target!=='_self'||a.hasAttribute('download'))return;var u=new URL(a.href,location.href);if(u.pathname===location.pathname&&u.search===location.search&&u.origin===location.origin&&u.hash||!/^http/.test(u.protocol)||/^\/(downloads|assets)\//.test(u.pathname)&&u.origin===location.origin)return;return u}
function ours(u){return u.origin===location.origin&&!/^\/api\//.test(u.pathname)}
function mark(o){b.setAttribute('aria-pressed',!!o)}
if(M){M.here(location.href,document.title,mark);b.onclick=function(){M.press()};addEventListener('hashchange',function(){M.here(location.href,document.title,mark)});
document.addEventListener('click',function(e){var u=link(e);if(u&&(!M.on()||!ours(u))){e.preventDefault();parent.location.href=u.href}});return}
ui=mark;function get(k){try{return sessionStorage.getItem(k)}catch(e){}}function put(v){try{v?sessionStorage.setItem(K,v):sessionStorage.removeItem(K)}catch(e){}}
function load(x,t){return fetch('/assets/ronin-home.'+t+'?v=1',{cache:'force-cache'}).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(d){return new Promise(function(y,n){x.decodeAudioData(d,y,n)})})}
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
window.RoninMusic={on:function(){return !!c},press:press,hush:function(o){if(g)g.gain.setTargetAtTime(o?0:.4,c.currentTime,o?.2:.8)},here:function(u,t,m){if(!f)return;ui=m;m(!!c);document.title=t;if(location.href!==u)history.replaceState(null,'',u);strip()}};
document.addEventListener('click',function(e){var u=c&&!wk&&c.state==='running'&&link(e);if(u&&ours(u)){e.preventDefault();open(u.href)}});
addEventListener('popstate',function(){if(f)f.contentWindow.location.replace(location.href)});
document.addEventListener('visibilitychange',function(){if(c)document.hidden?c.suspend():c.resume()});   // another tab: silence and no work
var t=+get(K);if(t)addEventListener('load',function(){setTimeout(function(){if(!c)on(t)},300)})})();
