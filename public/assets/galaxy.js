/* Ronin Galaxy. (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
   Own WebGL drawing, no library. RoninGalaxy.macros(box, data): our macros as a galaxy. RoninGalaxy.fight(box, casts, seconds): one fight as a galaxy. */
(function () {
  'use strict';
  var VS = 'attribute vec3 p;attribute vec3 c;attribute vec4 s;uniform mat4 M;uniform float t,form,px,foc,play,mx;varying vec4 v;varying float w;' +
    'void main(){float h=s.y*6.2831853,z=fract(s.y*37.7)*2.-1.,k=sqrt(1.-z*z),r=.55+.45*fract(s.y*91.3);' +
    'vec3 q=vec3(cos(h*5.)*k,z,sin(h*5.)*k)*r;float f=smoothstep(0.,1.,clamp(form*1.7-s.y*.7,0.,1.));vec3 b=mix(q,p,f);' +
    'float sw=(1.-f)*2.2;b.xz=mat2(cos(sw),sin(sw),-sin(sw),cos(sw))*b.xz;vec4 g=M*vec4(b,1.);gl_Position=g;' +
    'float age=play-s.w,on=step(0.,age),fl=s.w>0.?exp(-age*34.):0.,d=px*s.x*(1.+1.6*fl)/max(.2,g.w);gl_PointSize=clamp(d,1.5,mx);' +
    'float a=min(1.,d/1.5)*(.78+.22*sin(t*1.6+h*9.))*(1.+1.5*fl);if(foc>-.5)a*=abs(s.z-foc)<.5?1.5:s.z<-.5?.55:.16;v=vec4(c,a*on);w=s.x;}';
  // rz: size of the canvas, z = 1: the edges fade in the shader (no CSS mask over a moving canvas, that costs a whole extra picture each time)
  var ED = 'uniform vec3 rz;float ed(){vec2 u=gl_FragCoord.xy/rz.xy;return mix(1.,smoothstep(0.,.13,u.y)*smoothstep(1.,.87,u.y)*smoothstep(0.,.1,u.x)*smoothstep(1.,.9,u.x),rz.z);}';
  var FS = 'precision mediump float;varying vec4 v;varying float w;' + ED + 'void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;' +
    'float soft=1.-d,g=w>.2?soft*soft*.085:exp(-d*d*7.)*.75+smoothstep(.32,.0,d)*.6;vec3 c=v.rgb+(w>.2?0.:smoothstep(.3,0.,d)*.45);gl_FragColor=vec4(c*g*v.a*ed(),0.);}';
  var LV = 'attribute vec3 p;attribute vec3 c;attribute vec4 s;uniform mat4 M;uniform float form,foc,play;varying vec4 v;void main(){gl_Position=M*vec4(p,1.);' +
    'float a=s.x*smoothstep(.75,1.,form)*step(0.,play-s.w);if(foc>-.5)a*=abs(s.z-foc)<.5?3.2:.12;v=vec4(c,a);}';
  var LF = 'precision mediump float;varying vec4 v;' + ED + 'void main(){gl_FragColor=vec4(v.rgb*v.a*ed(),0.);}';
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  function rnd(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  function hex(h) { h = parseInt(h.slice(1), 16); return [(h >> 16) / 255, (h >> 8 & 255) / 255, (h & 255) / 255]; }
  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  var GOLD = hex('#f0bb5c'), BLUE = hex('#2c6bff'), SKY = hex('#8cc8ff'), NAVY = hex('#1b3fae');
  function prog(gl, a, b) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); gl.attachShader(p, s); });
    ['p', 'c', 's'].forEach(function (n, i) { gl.bindAttribLocation(p, i, n); }); gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p));
    var u = {}; ['M', 't', 'form', 'px', 'foc', 'play', 'mx', 'rz'].forEach(function (n) { u[n] = gl.getUniformLocation(p, n); }); return { p: p, u: u };
  }
  // S: {pts:[...10 numbers a point], lines:[...], labels:[{p:[x,y,z],text,color,g}], sparks:fn or null, replay:seconds or 0, pitch, dist, pick:fn}
  function scene(box, S) {
    var calm = still;      // reduced motion, or a device too slow for it: one picture that still turns by hand
    var cv = document.createElement('canvas'), gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' });
    if (!gl) return null;
    var P, L; try { P = prog(gl, VS, FS); L = prog(gl, LV, LF); } catch (e) { return null; }
    cv.setAttribute('aria-hidden', 'true'); box.insertBefore(cv, box.firstChild);
    var lay = document.createElement('div'); lay.className = 'gx-l'; box.appendChild(lay);
    function buf(a, dyn) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, a, dyn ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW); return b; }
    var np = S.pts.length / 10, nl = S.lines.length / 10, bp = buf(new Float32Array(S.pts)), bl = buf(new Float32Array(S.lines)), SP = new Float32Array(10 * 400), bs = buf(SP, 1);
    var mxp = Math.min(260, gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE)[1]), W = 1, H = 1, dpr = Math.min(1.5, window.devicePixelRatio || 1), Q = 1;
    var yaw = S.yaw || 0, pit = S.pitch || .6, goalP = pit, vy = 0, form = calm ? 1 : 0, T = 0, foc = -1, tgt = [0, 0, 0], tg = [0, 0, 0], dist = calm ? 1 : 1.45, dg = 1, play = S.replay && !calm ? 0 : 1, run = false, raf = 0, last = 0, slow = 0, seen = 0, dead = false, pic = false, gap = 12, roll = -1e4, M = new Float32Array(16);
    var labs = S.labels.map(function (l) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = l.text; b.style.setProperty('--c', l.color); if (l.small) { var s = document.createElement('small'); s.textContent = l.small; b.appendChild(s); }
      b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', function () { focus(foc === l.g ? -1 : l.g); }); lay.appendChild(b); return b;
    });
    function focus(g) {
      foc = g; labs.forEach(function (b, i) { b.setAttribute('aria-pressed', S.labels[i].g === g); });
      var l = S.labels.filter(function (x) { return x.g === g; })[0]; tg = l ? [l.p[0] * S.zoomTo, 0, l.p[2] * S.zoomTo] : [0, 0, 0]; dg = l ? S.zoom : 1;
      if (S.pick) S.pick(g); if (calm || !run) { tgt = tg.slice(); dist = dg; draw(0); }
    }
    addEventListener('scroll', function () { roll = performance.now(); }, { passive: true });   // while the page moves, 30 pictures a second: the scrolling comes first
    function size() { W = Math.max(1, box.offsetWidth); H = Math.max(1, box.offsetHeight); var z = dpr * Q * Math.min(1, Math.sqrt((few() ? 1.1e6 : 2.1e6) / (W * H * dpr * dpr))); cv.width = Math.round(W * z); cv.height = Math.round(H * z); }   // never more than about 2 million pixels
    function matrix() {
      var asp = W / H, D = S.dist * dist * Math.max(1, 1.06 / asp), f = 1 / Math.tan(.42), cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pit), sp = Math.sin(pit), n = .05, z = 30;
      // view = translate(0,0,-D) * rotX(pit) * rotY(yaw) * translate(-tgt)
      var r = [cy, 0, sy, sp * sy, cp, -sp * cy, -cp * sy, sp, cp * cy], x = -tgt[0], y = -tgt[1], q = -tgt[2];
      var tx = r[0] * x + r[1] * y + r[2] * q, ty = r[3] * x + r[4] * y + r[5] * q, tz = r[6] * x + r[7] * y + r[8] * q - D, a = f / asp, c = (z + n) / (n - z), d = 2 * z * n / (n - z);
      M.set([a * r[0], f * r[3], c * r[6], -r[6], a * r[1], f * r[4], c * r[7], -r[7], a * r[2], f * r[5], c * r[8], -r[8], a * tx, f * ty, c * tz + d, -tz]); var o = S.shift && W > 1000 && W > H ? S.shift * (dist - .5) * 2 : 0; if (o) for (var i = 0; i < 4; i++) M[i * 4] += o * M[i * 4 + 3];
    }
    function bind(b) { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 40, 0); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 40, 12); gl.vertexAttribPointer(2, 4, gl.FLOAT, false, 40, 24); }
    function draw(dt) {
      if (dead) return; matrix(); gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
      gl.enableVertexAttribArray(0); gl.enableVertexAttribArray(1); gl.enableVertexAttribArray(2);
      if (nl) { gl.useProgram(L.p); gl.uniformMatrix4fv(L.u.M, false, M); gl.uniform1f(L.u.form, form); gl.uniform1f(L.u.foc, foc); gl.uniform1f(L.u.play, play); gl.uniform3f(L.u.rz, cv.width, cv.height, S.edge && !pic ? 1 : 0); bind(bl); gl.drawArrays(gl.LINES, 0, nl); }
      gl.useProgram(P.p); gl.uniformMatrix4fv(P.u.M, false, M); gl.uniform1f(P.u.t, T); gl.uniform1f(P.u.form, form); gl.uniform1f(P.u.px, cv.height * 1.1); gl.uniform1f(P.u.foc, foc); gl.uniform1f(P.u.play, play); gl.uniform1f(P.u.mx, mxp); gl.uniform3f(P.u.rz, cv.width, cv.height, S.edge && !pic ? 1 : 0);
      bind(bp); gl.drawArrays(gl.POINTS, 0, np);
      if (S.sparks && form > .95 && !calm) { var n = S.sparks(SP, dt, foc); if (n) { gl.uniform1f(P.u.form, 9); gl.bindBuffer(gl.ARRAY_BUFFER, bs); gl.bufferSubData(gl.ARRAY_BUFFER, 0, SP.subarray(0, n * 10)); bind(bs); gl.drawArrays(gl.POINTS, 0, n); } }
      labels();
    }
    function labels() {
      var show = form > .9 ? 1 : 0;
      labs.forEach(function (b, i) {
        var p = S.labels[i].p, w = M[3] * p[0] + M[7] * p[1] + M[11] * p[2] + M[15], x = (M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12]) / w, y = (M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13]) / w;
        var hw = b._w || (b._w = b.offsetWidth / 2 + 4), X = (x + 1) * W / 2, Y = (1 - y) * H / 2, off = w <= 0 || (foc >= 0 && S.labels[i].g !== foc && S.solo);
        X = Math.max(hw, Math.min(W - hw, X)); Y = Math.max(20, Math.min(H - 22, Y)); b.style.transform = 'translate(' + X.toFixed(1) + 'px,' + Y.toFixed(1) + 'px) translate(-50%,-50%)';
        var o = off ? 0 : show * (foc < 0 ? 1 : S.labels[i].g === foc ? 1 : .45), zi = Math.round(100 - w * 10); if (b._o !== o) { b._o = o; b.style.opacity = o; b.style.visibility = o ? 'visible' : 'hidden'; } if (b._z !== zi) { b._z = zi; b.style.zIndex = zi; }
      });
    }
    function step(now) {
      if (!run) return; raf = requestAnimationFrame(step); if (last && now - last < (now - roll < 160 ? Math.max(gap, 28) : gap)) return;   // fast screens (144 Hz and more): about 70 pictures a second are enough
      var real = last ? (now - last) / 1000 : .016, dt = Math.min(.05, real); last = now; T += dt;
      form = Math.min(1, form + dt / 2.6); if (S.replay) play = Math.min(1, play + (form > .8 ? dt / S.replay : 0));
      yaw += (foc < 0 ? .055 : .025) * dt + vy; vy *= .93; pit += (goalP + Math.sin(T * .16) * .07 - pit) * Math.min(1, dt * 2);
      var k = Math.min(1, dt * 2.2); for (var i = 0; i < 3; i++) tgt[i] += (tg[i] - tgt[i]) * k; dist += (dg - dist) * k; draw(dt);
      if (++seen > 20 && real < .5) { if (now - roll > 400) slow += real > .026 && gap < 20 || real > .06 ? 1 : -1; if (slow < 0) slow = 0; if (slow > 40) { slow = 0; if (Q > .5) { Q -= .25; size(); draw(0); } else if (gap < 20 && real < .09) gap = 28;   // a weak graphics card: a steady 30 pictures a second
        else if (real > .09) { calm = true; api.stop(); play = form = 1; tgt = tg.slice(); dist = dg; draw(0); } } }
    }
    var api = {
      start: function () { if (run || dead || calm) return; run = true; last = 0; raf = requestAnimationFrame(step); }, stop: function () { run = false; cancelAnimationFrame(raf); }, focus: focus,
      again: function () { if (calm) return; play = 0; form = 1; api.start(); }, frame: function (o) { api.stop(); T = o.t || 0; form = o.form == null ? 1 : o.form; play = o.play == null ? 1 : o.play; if (o.yaw != null) yaw = o.yaw; if (o.pitch != null) pit = o.pitch; dist = dg; tgt = tg.slice(); size(); var n = o.sparks || 0; while (n--) S.sparks && S.sparks(SP, .03, foc); draw(.016); return cv; }
    };
    // the galaxy as a picture (w x h), names of the spells drawn on it: for "Make a picture to share"
    api.picture = function (w, h) {
      var was = run, k = [form, play, foc]; pic = true; api.stop(); form = play = 1; foc = -1; W = w; H = h; cv.width = w; cv.height = h; var od = dist, ot = tgt, oy = pit; dist = 1; pit = 1.02; tgt = [0, 0, 0]; draw(0);
      var B = [], o = document.createElement('canvas'); o.width = w; o.height = h; var c = o.getContext('2d'); c.globalCompositeOperation = 'lighter'; c.drawImage(cv, 0, 0); c.globalAlpha = .75; c.drawImage(cv, 0, 0); c.filter = 'blur(7px)'; c.drawImage(cv, 0, 0); c.filter = 'none'; c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.textAlign = 'left'; c.textBaseline = 'middle';
      S.labels.forEach(function (l) {
        var p = l.p, q = M[3] * p[0] + M[7] * p[1] + M[11] * p[2] + M[15], x = (M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12]) / q, y = (M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13]) / q, f = Math.round(w / 34);
        c.font = '600 ' + f + 'px Poppins,sans-serif'; var a = c.measureText(l.text + ' ').width, z = a + (l.small ? c.measureText(l.small).width : 0), X = Math.max(18, Math.min(w - z - 18, (x + 1) * w / 2 - z / 2)), Y = Math.max(f, Math.min(h - f, (1 - y) * h / 2 - f * .9));
        for (var n = 0; n < 9 && B.some(function (q) { return X < q[0] + q[1] + 12 && q[0] < X + z + 12 && Math.abs(Y - q[2]) < f * 1.25; }); n++) Y = Math.max(f, Y - f * 1.3); B.push([X, z, Y]);
        c.shadowColor = '#050915'; c.shadowBlur = 12; c.fillStyle = '#fff'; c.fillText(l.text, X, Y); c.fillText(l.text, X, Y); if (l.small) { c.fillStyle = l.color; c.fillText(l.small, X + a, Y); c.fillText(l.small, X + a, Y); }
      });
      form = k[0]; play = k[1]; foc = k[2]; dist = od; tgt = ot; pit = oy; pic = false; size(); if (was) api.start(); else draw(0); return o;
    };
    var dx = 0, dy = 0, down = false, moved = 0;
    cv.addEventListener('pointerdown', function (e) { down = true; moved = 0; dx = e.clientX; dy = e.clientY; });
    addEventListener('pointermove', function (e) { if (!down) return; var a = e.clientX - dx, b = e.clientY - dy; dx = e.clientX; dy = e.clientY; moved += Math.abs(a) + Math.abs(b); yaw += a * .005; vy = a * .0012; goalP = Math.max(.12, Math.min(1.45, goalP + b * .004)); if (!run) { pit = goalP; draw(0); } });
    function up() { if (down && moved < 6 && foc >= 0) focus(-1); down = false; } addEventListener('pointerup', up); addEventListener('pointercancel', function () { down = false; });
    cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); dead = true; api.stop(); box.classList.remove('live'); });
    if (window.ResizeObserver) new ResizeObserver(function () { labs.forEach(function (b) { b._w = 0; }); size(); if (!run) draw(0); }).observe(box);
    var vis = false; function go() { vis && !document.hidden ? api.start() : api.stop(); }
    new IntersectionObserver(function (e) { vis = e[e.length - 1].isIntersecting; go(); }, { threshold: .12 }).observe(box); document.addEventListener('visibilitychange', go);
    size(); draw(0); box.classList.add('live'); return api;
  }
  function few() { return innerWidth < 720 || (navigator.deviceMemory || 8) <= 3 || (navigator.hardwareConcurrency || 8) <= 3; }

  // our macros: every class an arm, every macro a star on it, its core spells around it, every spark one key press
  function macros(box, D, pick) {
    var R = rnd(1990), A = [], B = [], F = few(), n = D.length, node = [], lab = [], TW = 1.75;
    function pt(x, y, z, c, size, g, a) { a = a == null ? 1 : a; A.push(x, y, z, c[0] * a, c[1] * a, c[2] * a, size, R(), g, 0); }
    function ln(p, q, c, a, g) { B.push(p[0], p[1], p[2], c[0], c[1], c[2], a, 0, g, 0, q[0], q[1], q[2], c[0], c[1], c[2], a, 0, g, 0); }
    function arm(i, r) { return i * 2 * Math.PI / n + r * TW; }
    function gauss() { return (R() + R() + R() - 1.5) / 1.5; }
    var N = F ? 6500 : 15000, i, r, a, c;
    for (i = 0; i < N; i++) { var k = i % n, C = hex(D[k].c); r = .16 + Math.pow(R(), .72) * .98; a = arm(k, r) + gauss() * (.17 + .1 * r); var h = gauss() * .05 * (1.25 - r), m = R(); c = mix(mix(GOLD, SKY, Math.min(1, r * 2.1)), m < .62 ? C : BLUE, Math.min(1, Math.max(0, r * 1.25 - .15))); pt(Math.cos(a) * r, h, Math.sin(a) * r, c, .008 + R() * R() * .019, k, .65 + .6 * R()); }
    for (i = 0; i < N * .16; i++) { r = 1.1 + R() * 2.2; a = R() * 6.283; var u = R() * 2 - 1, s = Math.sqrt(1 - u * u); pt(Math.cos(a) * s * r, u * r, Math.sin(a) * s * r, R() < .15 ? GOLD : SKY, .007 + R() * .012, -1, .6); }
    for (i = 0; i < n * 9; i++) { k = i % n; r = .2 + .1 * Math.floor(i / n); a = arm(k, r); pt(Math.cos(a) * r, 0, Math.sin(a) * r, mix(BLUE, hex(D[k].c), .3 + .3 * R()), .38, k, 1.7 * (1.3 - r)); }
    // the Ronin core: a golden sphere, two rings and a beam of light
    for (i = 0; i < (F ? 700 : 1500); i++) { u = R() * 2 - 1; s = Math.sqrt(1 - u * u); a = R() * 6.283; r = .1 * (.82 + .18 * R()); pt(Math.cos(a) * s * r, u * r, Math.sin(a) * s * r, mix(GOLD, [1, .95, .8], R() * .6), .006 + R() * .006, -1, .8); }
    pt(0, 0, 0, GOLD, .19, -1, 1.1); for (i = 0; i < 4; i++) pt(0, 0, 0, mix(GOLD, BLUE, i / 4), .45 + i * .16, -1, 3.4 - i * .6);
    [[.155, .35, GOLD], [.2, -.28, SKY]].forEach(function (q) { for (i = 0; i < 240; i++) { a = i / 240 * 6.283; pt(Math.cos(a) * q[0], Math.sin(a) * q[0] * q[1], Math.sin(a) * q[0], q[2], .007, -1, .9); } });
    for (i = 0; i < 260; i++) { u = (R() * 2 - 1); u = u * Math.abs(u); pt(gauss() * .006, u * .62, gauss() * .006, mix([1, .96, .85], BLUE, Math.abs(u)), .012 * (1.1 - Math.abs(u)), -1, .8 * (1 - Math.abs(u))); }
    D.forEach(function (x, k) {
      var C = mix(hex(x.c), [1, 1, 1], .12), z = x.m.length, prev = null;
      x.m.forEach(function (sp, j) {
        var r = .36 + .7 * (j + .5) / z, a = arm(k, r) + ((j % 3) - 1) * .085, y = ((j * 7) % 5 - 2) * .013, p = [Math.cos(a) * r, y, Math.sin(a) * r]; node.push({ k: k, r: r, p: p, da: a - arm(k, r) });
        pt(p[0], p[1], p[2], C, .034, k, 1); for (var q = 0; q < sp; q++) { var w = q / sp * 6.283 + j, d = .022 + .012 * (q % 2), e = [p[0] + Math.cos(w) * d, p[1] + Math.sin(w * 2) * .012, p[2] + Math.sin(w) * d]; pt(e[0], e[1], e[2], mix(C, [1, 1, 1], .45), .009, k, 1); ln(p, e, C, .16, k); }
        if (prev) ln(prev, p, C, .15, k); prev = p;
      });
      var ra = 1.2, aa = arm(k, 1.08); lab.push({ p: [Math.cos(aa) * ra, 0, Math.sin(aa) * ra], text: x.n, color: x.c, g: k });
    });
    var SK = [], wait = 0, TAIL = 9;
    function sparks(o, dt, foc) {
      wait -= dt; if (wait <= 0 && SK.length < (F ? 20 : 34)) { var L = foc >= 0 ? node.filter(function (q) { return q.k === foc; }) : node; SK.push({ n: L[Math.floor(Math.random() * L.length)], u: 0, v: .55 + Math.random() * .35 }); wait = foc >= 0 ? .16 : .07; }
      var m = 0; SK = SK.filter(function (q) { q.u += dt * q.v; return q.u < 1.25; });
      SK.forEach(function (q) {
        var C = mix(hex(D[q.n.k].c), [1, 1, 1], .4), end = q.u > 1 ? 1 - (q.u - 1) / .25 : 0;
        if (end) { o.set([q.n.p[0], q.n.p[1], q.n.p[2], C[0] * end, C[1] * end, C[2] * end, .1, .5, q.n.k, 0], 10 * m++); return; }
        for (var j = 0; j < TAIL && m < 398; j++) { var u = q.u - j * .014; if (u < .02) break; var r = .1 + (q.n.r - .1) * u, a = arm(q.n.k, r) + q.n.da * u, f = 1 - j / TAIL; o.set([Math.cos(a) * r, q.n.p[1] * u + .05 * Math.sin(u * 3.14), Math.sin(a) * r, C[0] * f, C[1] * f, C[2] * f, .034 * f + .006, .5, q.n.k, 0], 10 * m++); }
      }); return m;
    }
    return scene(box, { pts: A, lines: B, labels: lab, sparks: sparks, pitch: F ? .95 : .62, dist: 2.6, zoom: F ? .62 : .5, zoomTo: F ? .42 : .62, shift: .27, solo: 1, edge: 1, pick: pick, yaw: .4 });
  }

  // one fight: it runs from the core to the edge, one turn a minute; every cast is a point of light at its second, every spell a star outside
  var HUE = ['#f0bb5c', '#45b1ff', '#7fe6a4', '#ff9a8c', '#b79bff', '#ffe27a', '#5de0e6', '#ff8fd0'];
  function fight(box, casts, len, pick) {
    var R = rnd(77), A = [], B = [], cnt = {}, F = few(), turns = Math.max(1.4, Math.min(9, len / 60)), i, lab = [];
    casts.forEach(function (c) { cnt[c[1]] = (cnt[c[1]] || 0) + 1; }); var ks = Object.keys(cnt).sort(function (a, b) { return cnt[b] - cnt[a]; }), top = ks.slice(0, 8), mx = cnt[top[0]] || 1;
    function pt(x, y, z, c, size, g, a, born) { A.push(x, y, z, c[0] * a, c[1] * a, c[2] * a, size, R(), g, born || 0); }
    function at(t) { var u = Math.max(0, Math.min(1, t / len)), r = .2 + .78 * Math.sqrt(u * u * .55 + u * .45), a = u * turns * 6.283; return [Math.cos(a) * r, 0, Math.sin(a) * r]; }
    for (i = 0; i < (F ? 1500 : 3000); i++) { var u = i / (F ? 1500 : 3000), p = at(u * len); pt(p[0] + (R() - .5) * .012, (R() - .5) * .02, p[2] + (R() - .5) * .012, mix(BLUE, SKY, R() * .6), .011, -1, .6); }
    for (i = 0; i < (F ? 700 : 1600); i++) { var r = 1.4 + R() * 2, a = R() * 6.283, y = R() * 2 - 1, s = Math.sqrt(1 - y * y); pt(Math.cos(a) * s * r, y * r, Math.sin(a) * s * r, SKY, .007 + R() * .012, -1, .55); }
    for (i = 0; i < 500; i++) { y = R() * 2 - 1; s = Math.sqrt(1 - y * y); a = R() * 6.283; pt(Math.cos(a) * s * .075, y * .075, Math.sin(a) * s * .075, GOLD, .008, -1, .8); } for (i = 0; i < 4; i++) pt(0, 0, 0, mix(GOLD, BLUE, i / 4), .4 + i * .2, -1, 2.8 - i * .5); for (i = 0; i < 60; i++) { p = at(len * i / 60); pt(p[0], 0, p[2], mix(NAVY, BLUE, i / 60), .4, -1, .8); }
    var star = {}; top.forEach(function (k, j) { var a = j / top.length * 6.283 + .3, q = [Math.cos(a) * 1.22, .16 * (j % 2 ? 1 : -1), Math.sin(a) * 1.22], C = hex(HUE[j]), z = .05 + .12 * Math.sqrt(cnt[k] / mx); star[k] = [q, j, C]; pt(q[0], q[1], q[2], C, Math.min(.19, z * 1.5), j, 1.3); pt(q[0], q[1], q[2], C, .35, j, 3.5); lab.push({ p: [q[0] * 1.02, q[1] + .16, q[2] * 1.02], text: k, small: cnt[k] + '×', color: HUE[j], g: j }); });
    var thin = Math.max(1, Math.ceil(casts.length / 420));
    casts.forEach(function (c, i) { var p = at(c[0]), s = star[c[1]], C = s ? s[2] : [.75, .82, 1], b = Math.max(.0001, Math.min(1, c[0] / len)); pt(p[0], .012, p[2], C, s ? .07 : .04, s ? s[1] : 8, .95, b); if (s && i % thin === 0) B.push(p[0], .012, p[2], C[0], C[1], C[2], .09, 0, s[1], b, s[0][0], s[0][1], s[0][2], C[0], C[1], C[2], .05, 0, s[1], b); });
    return scene(box, { pts: A, lines: B, labels: lab, sparks: null, replay: Math.max(8, Math.min(20, len / 12)), pitch: F ? 1.0 : .78, dist: 3.15, zoom: 1, zoomTo: 0, pick: pick, yaw: .2 });
  }
  window.RoninGalaxy = { macros: macros, fight: fight };
})();
