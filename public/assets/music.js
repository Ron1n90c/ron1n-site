// (c) 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A
// Music (27 Dec 2026, composed for Ronin): off until you press it. Nothing is loaded before that; off = everything is let go again. In this tab only: the next page goes on where the piece is.
(function(){var b=document.getElementById('mu'),K='ron1n-music',L=57.6,P=.5,A=window.AudioContext||window.webkitAudioContext,c,g,wk,run=0;if(!b)return;if(!A){b.hidden=true;return}
function get(k){try{return sessionStorage.getItem(k)}catch(e){}}function put(v){try{v?sessionStorage.setItem(K,v):sessionStorage.removeItem(K)}catch(e){}}
function show(o){b.setAttribute('aria-pressed',o)}
function load(x,f){return fetch('/assets/banners.'+f+'?v=1',{cache:'force-cache'}).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(d){return new Promise(function(y,n){x.decodeAudioData(d,y,n)})})}
function off(){run++;wk=null;show(false);put('');if(!c)return;var x=c,v=g;c=g=null;v.gain.setTargetAtTime(0,x.currentTime,.12);setTimeout(function(){x.close()},600)}
function on(t0){var me=++run,x=c=new A({latencyHint:'playback'}),v=g=x.createGain();v.gain.value=0;v.connect(x.destination);show(true);t0=t0||Date.now();put(t0);
var ogg=document.createElement('audio').canPlayType('audio/ogg; codecs=opus');
(ogg?load(x,'ogg').catch(function(){return load(x,'mp3')}):load(x,'mp3')).then(function(d){if(me!==run)return;
function go(){if(me!==run)return;var s=x.createBufferSource();s.buffer=d;s.loop=true;s.loopStart=P;s.loopEnd=P+L;s.connect(v);s.start(0,P+(Date.now()-t0)/1000%L);v.gain.setTargetAtTime(.4,x.currentTime,.5);d=null}
if(document.hidden)x.suspend();if(x.state==='running'||document.hidden)return go();
var w=['pointerdown','keydown','touchend'];function wake(e){if(e&&b.contains(e.target))return;wk=null;x.resume().then(function(){w.forEach(function(q){removeEventListener(q,wake,true)});go()})}   // the browser wants one click on every new page first
var done=0,g0=go;go=function(){if(!done){done=1;g0()}};x.resume().then(function(){go()});wk=wake;w.forEach(function(q){addEventListener(q,wake,true)})}).catch(function(){if(me===run)off()})}
b.onclick=function(){wk?wk():c?off():on()};
document.addEventListener('visibilitychange',function(){if(c)document.hidden?c.suspend():c.resume()});   // another tab: silence and no work
var t=+get(K);if(t)addEventListener('load',function(){setTimeout(function(){if(!c)on(t)},300)})})();
