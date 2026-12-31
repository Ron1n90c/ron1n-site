/* Copyright (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
   One night, one light, still water (30 Dec 2026). The water mirrors what really stands above it: logo, title and buttons are drawn once, the shader bends them.
   The canvas is only as high as the water; the light above it is one small still picture. It wakes up after the page has arrived. */
(() => {
const D = document, $ = (q, e = D) => e.querySelector(q), $$ = (q, e = D) => [...e.querySelectorAll(q)], still = matchMedia('(prefers-reduced-motion:reduce)').matches, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const HD = `precision highp float;uniform vec2 R;uniform float T,hz,K,fl,vis;uniform vec3 O;uniform sampler2D S;uniform vec4 rp[8];
uniform float cnt;float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
`, SKY = HD + `void main(){vec2 p=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);float d=p.y-hz;vec3 G=vec3(1.,.8,.47),B=vec3(.32,.56,1.);
d=min(d,0.);vec2 q=p-O.xy;float r=length(q)/R.y;if(r>1.05&&d<-R.y*.3){gl_FragColor=vec4(0.);return;}vec2 e=q/max(length(q),1.);float ray=n(e*3.4+vec2(T*.05,9.))*n(e*8.5+vec2(4.,T*.07));ray=pow(ray,1.7)*exp(-r*3.4)*smoothstep(.1,.26,r);
 float mist=exp(d/(R.y*.045))*(.10+.10*n(vec2(p.x/R.y*3.+T*.04,T*.05)));vec3 c=mix(B*.9,G,smoothstep(.62,.12,r))*ray*(1.25+fl*3.)+mix(B,G,exp(-abs(p.x-O.x)/R.y*2.6))*mist*(1.+fl*4.);gl_FragColor=vec4(c,min(1.,max(c.r,max(c.g,c.b))));}`, WAT = HD + `void main(){vec2 p=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);float d=p.y-hz;vec3 G=vec3(1.,.8,.47),B=vec3(.32,.56,1.);
if(d<0.)discard;
float W=R.y-hz,u=d/W,z=1./(u+.09);vec2 w=vec2((p.x-O.x)/R.y*z,z);
float a1=n(vec2(w.x*2.2+T*.16,w.y*3.6-T*.42)),a2=n(vec2(w.x*5.3-T*.21,w.y*8.2-T*.8)),a3=n(vec2(w.x*13.,w.y*17.-T*1.5));vec2 g=vec2(a1-.5+(a2-.5)*.6,(a1-.5)*.8+(a2-.5)*.7+(a3-.5)*.35);
float ring=0.;for(int i=0;i<8;i++){if(float(i)>=cnt)break;vec4 k=rp[i];float t=T-k.z;vec2 c=vec2((k.x-O.x)/R.y,0.);float kz=1./((k.y-hz)/W+.09);vec2 e=vec2(w.x-c.x*kz,(w.y-kz)*.34);float l=length(e),q=l-t*.62;float s=sin(q*26.)*exp(-q*q*26.)*exp(-t*1.05)*k.w;g+=normalize(e+1e-4)*s*vec2(.9,1.1);ring+=max(0.,s);}
float far=smoothstep(0.,.35,u);vec2 o=vec2(g.x*(12.+52.*u),g.y*(16.+70.*u))*(R.y/900.);vec2 q=vec2(p.x+o.x,hz-d*K+o.y);
vec4 c=vec4(0.);for(int i=0;i<5;i++){float f=float(i)-2.;vec2 s=q+vec2(f*.6*u,f*(1.5+15.*u)*(R.y/900.));c+=texture2D(S,vec2(s.x/R.x,s.y/hz))*(.2)*step(0.,s.y);}
float fr=mix(.92,.34,pow(u,.7));vec3 m=c.rgb*fr*vis;
float dx=(p.x-O.x)/(O.z*(.55+1.5*u));float gp=exp(-dx*dx),sp=smoothstep(.60,.93,n(vec2(w.x*17.+g.x*3.,w.y*24.-T*1.3)))*smoothstep(.35,.75,a2);m+=G*gp*(sp*1.15+.055)*(.45+.55*far)*(1.+fl*2.5)*vis;
m+=mix(B,G,gp)*ring*.55*vis;m+=B*.05*smoothstep(.58,.9,a1)*(1.-u)*vis;m+=mix(B,G,exp(-abs(p.x-O.x)/R.y*2.))*exp(-d/2.2)*.5*vis;
vec3 deep=mix(vec3(.02,.035,.085),vec3(.012,.018,.04),u);float al=smoothstep(1.,.76,u);gl_FragColor=vec4((deep+m)*al,al*.94);}`;
function Water(sec, orb, open) {
  const pin = $('.pin', sec); if (!pin || !orb) return; const cv = D.createElement('canvas'), li = D.createElement('canvas'); cv.className = 'wt'; li.className = 'wt wl'; [cv, li].forEach(e => e.setAttribute('aria-hidden', 'true'));
  const g = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' }); if (!g) return;
  const KP = g.getExtension('KHR_parallel_shader_compile'), sh = (t, s) => { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); return x }, mk = f => { const p = g.createProgram(); g.attachShader(p, sh(g.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}')); g.attachShader(p, sh(g.FRAGMENT_SHADER, f)); g.bindAttribLocation(p, 0, 'a'); g.linkProgram(p); return { p, u: null } }, uni = o => { if (!g.getProgramParameter(o.p, g.LINK_STATUS)) throw Error(g.getProgramInfoLog(o.p)); o.u = {}; ['R', 'T', 'hz', 'K', 'fl', 'vis', 'O', 'S', 'cnt', 'rp[0]'].forEach(k => o.u[k] = g.getUniformLocation(o.p, k)) };
  const A = mk(SKY), C = mk(WAT); let up = 0;      // 0 the driver works on it, 1 ready, -1 not possible here
  const arrived = () => { if (up) return up > 0; if (KP && !(g.getProgramParameter(A.p, KP.COMPLETION_STATUS_KHR) && g.getProgramParameter(C.p, KP.COMPLETION_STATUS_KHR))) return false; try { uni(A); uni(C); up = 1 } catch (e) { console.warn(e); up = -1; RoninTick.del(loop) } return up > 0 };
  pin.prepend(li, cv); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
  const tx = g.createTexture(); g.bindTexture(g.TEXTURE_2D, tx); [g.TEXTURE_WRAP_S, g.TEXTURE_WRAP_T].forEach(k => g.texParameteri(g.TEXTURE_2D, k, g.CLAMP_TO_EDGE)); g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, g.LINEAR);
  let w = 0, h = 0, q = 1, hz = 0, FH = 1, O = [0, 0, 1], dirty = true, see = false, fl = 0, last = 0, ov = -1; const rp = new Float32Array(32), rq = new Float32Array(32), t0 = performance.now(), now = () => (performance.now() - t0) / 1000; let ri = 0;
  const P = () => parseFloat(sec.style.getPropertyValue('--p')) || 0, ready = () => arrived() && (open ? P() < .02 : P() > .8);
  function scene() {      // what stands above the water, once
    const b = pin.getBoundingClientRect(), v = $('.two,.up', pin) || pin, bt = $$('.btn', pin); let low = 0; bt.forEach(x => low = Math.max(low, x.getBoundingClientRect().bottom - b.top)); w = b.width; h = b.height; q = Math.min(1.25, devicePixelRatio || 1, Math.sqrt(9e5 / (w * h))); hz = Math.round(clamp(low + h * .05, h * .68, h * .86)); FH = Math.round(h * q); cv.width = w * q; cv.height = FH - Math.round(hz * q); cv.style.height = (h - hz) + 'px'; cv.style.top = hz + 'px'; li.style.height = hz + 'px';
    const c = D.createElement('canvas'), z = Math.min(.5, 640 / w); c.width = w * z; c.height = hz * z; const x = c.getContext('2d', { willReadFrequently: true }); x.scale(z, z); const r = orb.getBoundingClientRect(), ox = r.left - b.left + r.width / 2, oy = r.top - b.top + r.height / 2; O = [ox, oy, r.width / 2];
    const gd = x.createRadialGradient(ox, oy, r.width * .3, ox, oy, r.width * 1.05); gd.addColorStop(0, 'rgba(240,187,92,.55)'); gd.addColorStop(.5, 'rgba(90,120,220,.18)'); gd.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gd; x.fillRect(0, 0, w, hz); const im = $('img', orb.parentNode.querySelector('img') ? orb.parentNode : orb) || $('img', orb); if (im && im.complete) x.drawImage(im, ox - r.width / 2, oy - r.height / 2, r.width, r.height);
    $$('h1 .ltr,h2 .ltr', pin).forEach(e => { const s = getComputedStyle(e), k = e.getBoundingClientRect(); x.font = `${s.fontWeight} ${s.fontSize} Poppins`; if ('letterSpacing' in x) x.letterSpacing = s.letterSpacing == 'normal' ? '0px' : s.letterSpacing; x.fillStyle = s.color; x.textBaseline = 'middle'; x.fillText(e.textContent, k.left - b.left, k.top - b.top + k.height / 2) });
    bt.forEach(e => { const k = e.getBoundingClientRect(), y = k.top - b.top, l = k.left - b.left; x.beginPath(); x.roundRect ? x.roundRect(l, y, k.width, k.height, k.height / 2) : x.rect(l, y, k.width, k.height); if (e.classList.contains('gold')) { x.fillStyle = 'rgba(240,187,92,.72)'; x.fill() } else { x.strokeStyle = 'rgba(240,187,92,.7)'; x.lineWidth = 2; x.stroke() } });
    g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, c); // the light of the sky: worked out once at a quarter of the size, in the water's own canvas, and kept as a picture
    const kw = cv.width, kh = cv.height, k = 1 / 4, sw = Math.ceil(w * k), sh = Math.ceil(hz * k); cv.width = sw; cv.height = sh; g.viewport(0, 0, sw, sh); g.useProgram(A.p); const u = A.u; g.uniform2f(u.R, sw, sh); g.uniform1f(u.T, 7); g.uniform1f(u.hz, sh); g.uniform1f(u.fl, 0); g.uniform3f(u.O, O[0] * k, O[1] * k, O[2] * k); g.drawArrays(g.TRIANGLES, 0, 3); li.width = sw; li.height = sh; li.getContext('2d').drawImage(cv, 0, 0); cv.width = kw; cv.height = kh; dirty = false; cv.classList.add('on'); li.classList.add('on')
  }
  function draw() {
    if (dirty) { if (!ready()) return; scene() } const p = P(), T = still ? 7 : now(), W = cv.width, H = cv.height, v = open ? 1 : clamp(p * 3 - 1.6), y = hz * q; if (!open && v != ov) { ov = v; li.style.opacity = v } if (open ? p > .12 : v <= 0) return;      // you are leaving: the water stands still while it fades
    fl *= .93;
    let m = 0; for (let i = 0; i < 8; i++) { const a = T - rp[i * 4 + 2]; if (rp[i * 4 + 3] > 0 && a >= 0 && a < 4.5) { for (let j = 0; j < 4; j++) rq[m * 4 + j] = rp[i * 4 + j]; m++ } }
    const u = C.u; g.viewport(0, 0, W, H); g.useProgram(C.p); g.uniform2f(u.R, W, FH); g.uniform1f(u.T, T); g.uniform1f(u.hz, y); g.uniform1f(u.fl, fl); g.uniform1f(u.vis, v); g.uniform3f(u.O, O[0] * q, O[1] * q, O[2] * q); g.uniform1i(u.S, 0); g.uniform1f(u.K, clamp((hz - O[1] + O[2] * .7) / (h - hz) * 1.12, 1.6, 3.6)); g.uniform1f(u.cnt, m); if (m) g.uniform4fv(u['rp[0]'], rq); g.drawArrays(g.TRIANGLES, 0, 3)
  }
  function loop() { if (D.documentElement.classList.contains('lite') && ++last % 3) return; draw() }
  const go = () => { if (still) { draw(); return } see ? RoninTick.add(loop) : RoninTick.del(loop) };
  const drop = (x, y, a = .5) => { rp.set([x * q, y * q, now(), a], ri * 4); ri = (ri + 1) % 8 };
  new IntersectionObserver(l => { see = l[l.length - 1].isIntersecting; go() }, { threshold: .02 }).observe(sec); let rt; addEventListener('resize', () => { if (Math.abs(innerWidth - w) < 2 && Math.abs(pin.clientHeight - h) < 90) return; clearTimeout(rt); rt = setTimeout(() => { dirty = true; go() }, 160) }); const im = $('img', orb); if (im && !im.complete) im.addEventListener('load', () => dirty = true); if (D.fonts) D.fonts.ready.then(() => { dirty = true; go() }); if (still) addEventListener('scroll', () => see && draw(), { passive: true });
  let lm = 0; const at = (e, a) => { const b = pin.getBoundingClientRect(), y = e.clientY - b.top; if (y > hz + 4 && y < h) drop(e.clientX - b.left, y, a) }; sec.addEventListener('pointermove', e => { const t = performance.now(); if (t - lm > 130) { lm = t; at(e, .22) } }, { passive: true }); sec.addEventListener('pointerdown', e => at(e, .75), { passive: true });
  return { drop, flash: v => { fl = v; if (li.animate) li.animate([{ opacity: 1, transform: 'scale(1.06)' }, { opacity: .8, transform: 'none' }], { duration: 1100, easing: 'cubic-bezier(.16,1,.3,1)' }) }, w: () => w, hz: () => hz, h: () => h, pin, see: () => see && !dirty && P() < .3 }
}
const hero = $('.hero'), end = $('.last'), calm = (f, t) => setTimeout(() => window.requestIdleCallback ? requestIdleCallback(f, { timeout: 700 }) : f(), t);
if (hero && !still) { const c = D.createElement('div'); c.className = 'cut'; c.setAttribute('aria-hidden', 'true'); $('.pin', hero).append(c); c.addEventListener('animationend', () => c.remove()) }
if (hero) calm(() => {
  const W = Water(hero, $('#orb'), true);
  if (W && !still) {
    setTimeout(() => { W.flash(1); for (let i = 0; i < 5; i++) setTimeout(() => W.see() && W.drop(W.w() * (.12 + i * .19), W.hz() + (W.h() - W.hz()) * (.16 + .1 * (i % 2)), .5), i * 55) }, 420);
    $('#orb').addEventListener('pointerdown', () => { W.flash(.9); W.drop(W.w() / 2, W.hz() + (W.h() - W.hz()) * .2, .9) }, { passive: true });
    const d = D.createElement('i'); d.className = 'rdrop'; W.pin.append(d); setInterval(() => { if (!W.see() || D.hidden || !d.animate) return; const b = W.hz(), y = b + (W.h() - b) * .24; d.animate([{ transform: `translateY(${b * .86}px)`, opacity: 0 }, { opacity: 1, offset: .25 }, { transform: `translateY(${y - 14}px)`, opacity: 1 }], { duration: 620, easing: 'cubic-bezier(.5,0,.9,.6)' }).onfinish = () => W.drop(W.w() / 2, y, .8) }, 5200)
  }
}, still ? 0 : 1500);
// the water at the end wakes up when you come near it
if (end) { const io = new IntersectionObserver(l => { if (l.some(e => e.isIntersecting)) { io.disconnect(); calm(() => Water(end, $('.ring', end), false), 0) } }, { rootMargin: '60% 0px' }); io.observe(end) }
// the row of classes bends around you
const rail = $('#rail');
if (rail && !still) { const C = [...rail.children]; let k = 0; const f = () => { k = 0; const m = rail.scrollLeft + rail.clientWidth / 2; C.forEach(c => { const x = clamp((c.offsetLeft - rail.offsetLeft + c.offsetWidth / 2 - m) / (rail.clientWidth / 2 + 60), -1.3, 1.3); c.style.setProperty('--cf', (-x * 24).toFixed(1)); c.style.setProperty('--cz', (-Math.abs(x) * 60).toFixed(0)) }) }, q = () => { if (!k) k = requestAnimationFrame(f) }; rail.addEventListener('scroll', q, { passive: true }); addEventListener('resize', q); f() }
// one key, every class
const key = $('.kc');
if (key) {
  const box = key.closest('.keyw'), nm = $('.kn', box), N = [['Death Knight', '#e0405c'], ['Demon Hunter', '#b85be0'], ['Druid', '#FF7C0A'], ['Hunter', '#AAD372'], ['Mage', '#3FC7EB'], ['Monk', '#00FF98'], ['Paladin', '#F48CBA'], ['Priest', '#e6e6f2'], ['Rogue', '#FFF468'], ['Shaman', '#3d95f0'], ['Warlock', '#9a9bf2'], ['Warrior', '#d0a878']]; let i = -1, see = false, tm;
  const hit = () => { i = (i + 1) % 12; const [n, c] = N[i]; box.style.setProperty('--c', c); box.style.setProperty('--h', 1); nm.textContent = n; key.classList.add('dn'); clearTimeout(tm); tm = setTimeout(() => { key.classList.remove('dn'); box.style.setProperty('--h', 0) }, 110);
    if (still) return; const r = D.createElement('i'); r.className = 'kring'; r.style.setProperty('--k', c); key.append(r); r.onanimationend = () => r.remove(); for (let j = 0; j < 9; j++) { const s = D.createElement('i'), a = -Math.PI * (.08 + .84 * Math.random()), l = 70 + Math.random() * 120; s.className = 'kspark'; s.style.cssText = `--k:${c};--x:${Math.cos(a) * l}px;--y:${Math.sin(a) * l}px`; key.append(s); s.onanimationend = () => s.remove() } };
  key.addEventListener('pointerdown', e => { e.preventDefault(); hit() }); key.addEventListener('keydown', e => { if ((e.key == ' ' || e.key == 'Enter') && !e.repeat) { e.preventDefault(); hit() } }); new IntersectionObserver(l => see = l[0].isIntersecting, { threshold: .6 }).observe(key);
  addEventListener('keydown', e => { if (see && !e.repeat && !e.ctrlKey && !e.metaKey && !e.altKey && /^[a-z0-9]$/i.test(e.key) && !/input|textarea|select/i.test(D.activeElement.tagName)) hit() })
}
// a film with sound plays: the music waits, and comes back after it
const say = x => window.RoninT ? RoninT(x) : x, L0 = D.documentElement.lang || 'en';
// subtitles: the words stand in the page, the film gets them when it starts; shown by themselves in every language but English, whose words are in the picture
const words = (v, n) => { const W = (window.RONIN_SUB || {})[n]; if (!W || v.textTracks.length || !window.VTTCue) return; const t = v.addTextTrack('subtitles', L0, L0); W.forEach(c => t.addCue(new VTTCue(...c))); t.mode = L0 == 'en' ? 'disabled' : 'showing' };
const quiet = o => { try { const M = window.RoninMusic || (parent !== self && parent.RoninMusic); if (M && M.hush) M.hush(o) } catch (e) {} };
D.addEventListener('play', e => { if (e.target.dataset && e.target.dataset.sub) words(e.target, e.target.dataset.sub); if (e.target.tagName == 'VIDEO' && !e.target.muted) quiet(1) }, true); ['pause', 'ended'].forEach(k => D.addEventListener(k, e => { if (e.target.tagName == 'VIDEO') quiet(0) }, true));
// the film: the page goes dark, the film is loaded only when you ask for it
$$('[data-film]').forEach(b => b.addEventListener('click', () => { const d = D.createElement('dialog'); d.className = 'cine'; d.setAttribute('aria-label', say('The film of Ronin Ultimate')); d.innerHTML = '<video controls autoplay playsinline poster="/assets/ronin-trailer.jpg" src="/assets/ronin-trailer.mp4" width="1920" height="1080"></video><button type="button" aria-label="' + say('Close the film') + '">\u00d7</button>'; D.body.append(d); const v = $('video', d); words(v, 'trailer'); const z = () => d.close(); d.addEventListener('close', () => { v.pause(); quiet(0); d.remove(); b.focus() }); $('button', d).onclick = z; d.addEventListener('click', e => { if (e.target == d) z() }); v.addEventListener('ended', () => setTimeout(z, 600)); d.showModal(); const p = v.play(); if (p) p.catch(() => {}) }));
// edges catch the light: it follows the mouse; on a phone it walks as you scroll
if (!still) {
  const L = new Set, io = new IntersectionObserver(l => { l.forEach(e => e.isIntersecting ? L.add(e.target) : L.delete(e.target)); q() }); $$('.gw,.gn>div,.gs li,.flip .f,.flip .r,.tool,.bench,.tk button').forEach(e => { if (getComputedStyle(e).position == 'static') e.style.position = 'relative'; e.classList.add('lx'); io.observe(e) });
  let x = innerWidth / 2, y = innerHeight * .4, k = 0, mouse = matchMedia('(hover:hover)').matches; const f = () => { k = 0; if (!mouse) { x = innerWidth * (.5 + .45 * Math.sin(scrollY / 260)); y = innerHeight * .42 } const B = [...L].map(e => e.getBoundingClientRect()); let i = 0; L.forEach(e => { const b = B[i++]; e.style.setProperty('--lx', (x - b.left).toFixed(0) + 'px'); e.style.setProperty('--ly', (y - b.top).toFixed(0) + 'px') }) }, q = () => { if (!k) k = requestAnimationFrame(f) };
  addEventListener('pointermove', e => { if (e.pointerType == 'mouse') { x = e.clientX; y = e.clientY; q() } }, { passive: true }); addEventListener('scroll', q, { passive: true })
}
})();
