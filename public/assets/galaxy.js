/* Ronin Galaxy. (c) 2026 Ron1n90c (Ron1n). All rights reserved. No copying, selling or republishing without written permission.
   Own WebGL drawing, no library. RoninGalaxy.macros(box, data): our macros as a galaxy. RoninGalaxy.fight(box, casts, seconds): one fight as a galaxy. */
(function () {
  'use strict';
  var VS = 'attribute vec3 p;attribute vec3 c;attribute vec4 s;uniform mat4 M;uniform float t,form,px,foc,play,mx,dm;varying vec4 v;varying float w;' +
    'void main(){float h=s.y*6.2831853,z=fract(s.y*37.7)*2.-1.,k=sqrt(1.-z*z),r=.55+.45*fract(s.y*91.3);' +
    'vec3 q=vec3(cos(h*5.)*k,z,sin(h*5.)*k)*r;float f=smoothstep(0.,1.,clamp(form*1.7-s.y*.7,0.,1.));vec3 b=mix(q,p,f);' +
    'float sw=(1.-f)*2.2;b.xz=mat2(cos(sw),sin(sw),-sin(sw),cos(sw))*b.xz;vec4 g=M*vec4(b,1.);gl_Position=g;' +
    'float age=play-s.w,on=step(0.,age),fl=s.w>0.?exp(-age*34.):0.,d=px*s.x*(1.+1.6*fl)/max(.2,g.w);gl_PointSize=clamp(d,1.5,mx);' +
    'float a=min(1.,d/1.5)*(.78+.22*sin(t*1.6+h*9.))*(1.+1.5*fl);if(foc>-.5)a*=abs(s.z-foc)<.5?1.5:s.z<-.5?.55:.16;v=vec4(c,a*on*(s.x>.15?dm*dm:mix(1.,dm,.72)));w=s.x;}';
  // rz: size of the canvas, z = 1: the edges fade in the shader (no CSS mask over a moving canvas, that costs a whole extra picture each time)
  var ED = 'uniform vec3 rz;float ed(){vec2 u=gl_FragCoord.xy/rz.xy;return mix(1.,smoothstep(0.,.13,u.y)*smoothstep(1.,.87,u.y)*smoothstep(0.,.06,u.x)*smoothstep(1.,.94,u.x),rz.z);}';
  var FS = 'precision mediump float;varying vec4 v;varying float w;' + ED + 'void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;' +
    'float soft=1.-d,g=w>.2?soft*soft*.085:exp(-d*d*7.)*.75+smoothstep(.32,.0,d)*.6;vec3 c=v.rgb+(w>.2?0.:smoothstep(.3,0.,d)*.45);gl_FragColor=vec4(c*g*v.a*ed(),0.);}';
  var LV = 'attribute vec3 p;attribute vec3 c;attribute vec4 s;uniform mat4 M;uniform float form,foc,play;varying vec4 v;void main(){gl_Position=M*vec4(p,1.);' +
    'float a=s.x*smoothstep(.75,1.,form)*step(0.,play-s.w);if(foc>-.5)a*=abs(s.z-foc)<.5?3.2:.12;v=vec4(c,a);}';
  var LF = 'precision mediump float;varying vec4 v;' + ED + 'void main(){gl_FragColor=vec4(v.rgb*v.a*ed(),0.);}';
  // the gas between the stars (30 Dec 2026): one flat disc, every arm in the colour of its class, dark lanes in it; and a flare across the core
  var NV = 'attribute vec3 p;uniform mat4 M;varying vec2 q;void main(){q=p.xz*1.42;gl_Position=M*vec4(q.x,0.,q.y,1.);}';
  var NF = 'precision highp float;varying vec2 q;uniform float t,form,foc,tw,ar;uniform sampler2D C;' + ED.replace('uniform vec3 rz', 'uniform vec3 rz') +
    'float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}' +
    'void main(){float r=length(q);if(r>1.4)discard;float s=-r*tw,c=cos(s),d=sin(s);vec2 u=mat2(c,d,-d,c)*q;float a=atan(q.y,q.x)-r*tw,k=a/6.2831853*ar,f=abs(fract(k+.5)-.5)*2.;' +
    'vec2 w=vec2(n(u*3.1+t*.012),n(u*3.1-7.-t*.010))-.5;float b=n(u*4.6+w*2.4)*.55+n(u*10.5+w*3.1+3.)*.29+n(u*23.+w*2.)*.16,g=1.-abs(n(u*6.4+w*2.8+19.)*2.-1.);' +
    'float den=exp(-f*f*2.3)*smoothstep(.22,.86,b)*smoothstep(1.36,.42,r)*smoothstep(.03,.2,r)*(1.-.8*smoothstep(.7,.97,g)*smoothstep(.12,.3,r));' +
    'vec3 col=mix(vec3(1.,.74,.40),texture2D(C,vec2((k+.5)/ar,.5)).rgb*1.12+vec3(.02,.05,.13),smoothstep(.10,.48,r));if(foc>-.5){float e=abs(mod(k-foc+ar*.5,ar)-ar*.5);den*=mix(1.5,.10,smoothstep(.35,.8,e));}' +
    'float core=exp(-r*r*60.)*.55+exp(-r*8.5)*.34;gl_FragColor=vec4((col*den*.95+vec3(1.,.80,.48)*core)*smoothstep(.25,1.,form)*ed(),0.);}';
  var CV = 'attribute vec3 p;void main(){gl_Position=vec4(p.xz,0.,1.);}', CF = 'precision mediump float;uniform vec3 rz;uniform sampler2D C;void main(){gl_FragColor=texture2D(C,gl_FragCoord.xy/rz.xy);}';
  var FV = 'attribute vec3 p;uniform vec4 o;varying vec2 q;void main(){q=p.xz;gl_Position=vec4(o.xy+q*o.zw,0.,1.);}';
  var FF = 'precision highp float;varying vec2 q;uniform float t;void main(){float a=exp(-abs(q.y)*30.)*exp(-abs(q.x)*3.6)*(1.-abs(q.x)),b=exp(-abs(q.y)*110.)*exp(-abs(q.x)*2.)*(1.-abs(q.x));gl_FragColor=vec4((vec3(.36,.56,1.)*a*.5+vec3(1.,.86,.62)*b*.8)*(.9+.1*sin(t*2.1)),0.);}';
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  function rnd(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  function hex(h) { h = parseInt(h.slice(1), 16); return [(h >> 16) / 255, (h >> 8 & 255) / 255, (h & 255) / 255]; }
  function mix(a, b, k) { return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]; }
  var GOLD = hex('#f0bb5c'), BLUE = hex('#2c6bff'), SKY = hex('#8cc8ff'), NAVY = hex('#1b3fae');
  var ATT = { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' }, WARM = null;
  function begin(gl, a, b) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); gl.attachShader(p, s); });
    ['p', 'c', 's'].forEach(function (n, i) { gl.bindAttribLocation(p, i, n); }); gl.linkProgram(p); return p;
  }
  // the driver builds the five programs beside the page, and only then the scene is made: nothing stands still
  function warm(done) {
    var cv = document.createElement('canvas'), gl = cv.getContext('webgl', ATT), k = gl && gl.getExtension('KHR_parallel_shader_compile'); if (!k) return done();
    var L = [[VS, FS], [LV, LF], [NV, NF], [FV, FF], [CV, CF]], m = L.map(function (x) { return begin(gl, x[0], x[1]); }), n = 0; WARM = { cv: cv, gl: gl, get: function (b) { for (var i = 0; i < 5; i++) if (L[i][1] === b) return m[i]; } };
    (function ask() { if (n++ > 120 || m.every(function (p) { return gl.getProgramParameter(p, k.COMPLETION_STATUS_KHR); })) return done(); setTimeout(ask, 40); })();
  }
  function prog(gl, a, b) {
    var p = WARM && WARM.gl === gl && WARM.get(b) || begin(gl, a, b);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p));
    var u = {}; ['M', 't', 'form', 'px', 'foc', 'play', 'mx', 'rz', 'C', 'tw', 'ar', 'o', 'dm'].forEach(function (n) { u[n] = gl.getUniformLocation(p, n); }); return { p: p, u: u };
  }
  // S: {pts:[...10 numbers a point], lines:[...], labels:[{p:[x,y,z],text,color,g}], sparks:fn or null, replay:seconds or 0, pitch, dist, pick:fn}
  function scene(box, S) {
    var calm = still;      // reduced motion, or a device too slow for it: one picture that still turns by hand
    var cv = WARM ? WARM.cv : document.createElement('canvas'), gl = WARM ? WARM.gl : cv.getContext('webgl', ATT);
    if (!gl) return null;
    var P, L; try { P = prog(gl, VS, FS); L = prog(gl, LV, LF); } catch (e) { return null; }
    var NB = null, FL = null, CP = null, gt = null, gf = null, gw = 0, gh = 0, nq = null, ntx = null, fe = S.fly && !still ? 0 : 1; if (S.gas) try { NB = prog(gl, NV, NF); FL = prog(gl, FV, FF); CP = prog(gl, CV, CF); gt = gl.createTexture(); gf = gl.createFramebuffer(); ntx = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, ntx); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, 128, 1, 0, gl.RGB, gl.UNSIGNED_BYTE, S.gas); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT); } catch (e) { NB = null; }
    WARM = null; cv.setAttribute('aria-hidden', 'true'); box.insertBefore(cv, box.firstChild);
    var lay = document.createElement('div'); lay.className = 'gx-l'; box.appendChild(lay);
    function buf(a, dyn) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, a, dyn ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW); return b; }
    var big = [], sml = []; if (NB) for (var z = 0; z < S.pts.length; z += 10) { var to = S.pts[z + 6] > .15 ? big : sml; for (var y = 0; y < 10; y++) to.push(S.pts[z + y]); } else sml = S.pts;
    var nb = big.length / 10, bb = nb ? buf(new Float32Array(big)) : null, np = sml.length / 10, nl = S.lines.length / 10, bp = buf(new Float32Array(sml)), bl = buf(new Float32Array(S.lines)), SP = new Float32Array(10 * 400), bs = buf(SP, 1);
    if (NB) nq = buf(new Float32Array([-1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0]));
    var mxp = Math.min(260, gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE)[1]), W = 1, H = 1, dpr = Math.min(1.5, window.devicePixelRatio || 1), Q = 1;
    var yaw = S.yaw || 0, pit = S.pitch || .6, goalP = pit, vy = 0, form = calm ? 1 : 0, T = 0, foc = -1, tgt = [0, 0, 0], tg = [0, 0, 0], dist = calm ? 1 : 1.45, dg = 1, play = S.replay && !calm ? 0 : 1, run = false, lean = false, raf = 0, last = 0, slow = 0, seen = 0, dead = false, pic = false, gap = 28, roll = -1e4, M = new Float32Array(16);
    var labs = S.labels.map(function (l) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = l.text; b.style.setProperty('--c', l.color); if (l.small) { var s = document.createElement('small'); s.textContent = l.small; b.appendChild(s); }
      b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', function () { focus(foc === l.g ? -1 : l.g); }); lay.appendChild(b); return b;
    });
    function focus(g) {
      foc = g; labs.forEach(function (b, i) { b.setAttribute('aria-pressed', S.labels[i].g === g); });
      var l = S.labels.filter(function (x) { return x.g === g; })[0]; tg = l ? [l.p[0] * S.zoomTo, 0, l.p[2] * S.zoomTo] : [0, 0, 0]; dg = l ? S.zoom : 1;
      if (S.pick) S.pick(g); if (calm || !run) { tgt = tg.slice(); dist = dg; draw(0); }
    }
    addEventListener('scroll', function () { roll = performance.now(); }, { passive: true });
    function size() { W = Math.max(1, box.offsetWidth); H = Math.max(1, box.offsetHeight); var z = dpr * Q * Math.min(1, Math.sqrt((few() ? .6e6 : 1e6) / (W * H * dpr * dpr))); cv.width = Math.round(W * z); cv.height = Math.round(H * z); }   // never more than about one million points: the gas is soft, nobody sees the difference
    function matrix() {
      var fq = fe * fe * (3 - 2 * fe), asp = W / H, D = S.dist * dist * Math.max(1, 1.06 / asp) * (.17 + .83 * fq), f = 1 / Math.tan(.42 + .16 * (1 - fq)), yw = yaw - 1.5 * (1 - fq), pt = .10 + (pit - .10) * fq, cy = Math.cos(yw), sy = Math.sin(yw), cp = Math.cos(pt), sp = Math.sin(pt), n = .05, z = 30;
      // view = translate(0,0,-D) * rotX(pit) * rotY(yaw) * translate(-tgt)
      var r = [cy, 0, sy, sp * sy, cp, -sp * cy, -cp * sy, sp, cp * cy], x = -tgt[0], y = -tgt[1], q = -tgt[2];
      var tx = r[0] * x + r[1] * y + r[2] * q, ty = r[3] * x + r[4] * y + r[5] * q, tz = r[6] * x + r[7] * y + r[8] * q - D, a = f / asp, c = (z + n) / (n - z), d = 2 * z * n / (n - z);
      M.set([a * r[0], f * r[3], c * r[6], -r[6], a * r[1], f * r[4], c * r[7], -r[7], a * r[2], f * r[5], c * r[8], -r[8], a * tx, f * ty, c * tz + d, -tz]); var o = S.shift && W > 1000 && W > H ? S.shift * (dist - .5) * 2 * fq : 0; if (o) for (var i = 0; i < 4; i++) M[i * 4] += o * M[i * 4 + 3];
    }
    function bind(b) { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 40, 0); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 40, 12); gl.vertexAttribPointer(2, 4, gl.FLOAT, false, 40, 24); }
    function stars(w, h, k) { gl.useProgram(P.p); gl.uniformMatrix4fv(P.u.M, false, M); gl.uniform1f(P.u.t, T); gl.uniform1f(P.u.form, form); gl.uniform1f(P.u.px, h * 1.1); gl.uniform1f(P.u.foc, foc); gl.uniform1f(P.u.play, play); gl.uniform1f(P.u.mx, mxp * k); gl.uniform1f(P.u.dm, .22 + .78 * fe * fe); gl.uniform3f(P.u.rz, w, h, S.edge && !pic ? 1 : 0); }
    function draw(dt) {
      if (dead) return; matrix(); gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
      gl.enableVertexAttribArray(0); gl.enableVertexAttribArray(1); gl.enableVertexAttribArray(2);
      if (NB && !lean) {   // the gas is soft: a quarter of the points, laid under the stars; every star keeps its full sharpness
        var hw = Math.ceil(cv.width / 2), hh = Math.ceil(cv.height / 2); if (gw !== hw || gh !== hh) { gw = hw; gh = hh; gl.bindTexture(gl.TEXTURE_2D, gt); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gw, gh, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.bindFramebuffer(gl.FRAMEBUFFER, gf); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, gt, 0); }
        gl.bindFramebuffer(gl.FRAMEBUFFER, gf); gl.viewport(0, 0, gw, gh); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(NB.p); gl.bindTexture(gl.TEXTURE_2D, ntx); gl.uniformMatrix4fv(NB.u.M, false, M); gl.uniform1f(NB.u.t, T); gl.uniform1f(NB.u.form, form); gl.uniform1f(NB.u.foc, foc); gl.uniform1f(NB.u.tw, 1.75); gl.uniform1f(NB.u.ar, S.arms); gl.uniform1i(NB.u.C, 0); gl.uniform3f(NB.u.rz, gw, gh, S.edge && !pic ? 1 : 0); bind(nq); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); stars(gw, gh, .5); bind(bb); gl.drawArrays(gl.POINTS, 0, nb);
        gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, cv.width, cv.height); gl.useProgram(CP.p); gl.bindTexture(gl.TEXTURE_2D, gt); gl.uniform1i(CP.u.C, 0); gl.uniform3f(CP.u.rz, cv.width, cv.height, 0); bind(nq); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.bindTexture(gl.TEXTURE_2D, ntx);
        if (M[15] > .05) { gl.useProgram(FL.p); var ff = .5 * smooth(form) * (.45 + .55 * fe) * (foc < 0 ? 1 : .4); gl.uniform1f(FL.u.t, T); gl.uniform4f(FL.u.o, M[12] / M[15], M[13] / M[15], (.35 + .9 / M[15]) * ff * 2, .30 * ff * 2); bind(nq); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } }
      if (nl) { gl.useProgram(L.p); gl.uniformMatrix4fv(L.u.M, false, M); gl.uniform1f(L.u.form, form); gl.uniform1f(L.u.foc, foc); gl.uniform1f(L.u.play, play); gl.uniform3f(L.u.rz, cv.width, cv.height, S.edge && !pic ? 1 : 0); bind(bl); gl.drawArrays(gl.LINES, 0, nl); }
      stars(cv.width, cv.height, 1); if (nb && lean) { bind(bb); gl.drawArrays(gl.POINTS, 0, nb); }
      bind(bp); gl.drawArrays(gl.POINTS, 0, np);
      if (S.sparks && form > .95 && !calm) { var n = S.sparks(SP, dt, foc); if (n) { gl.uniform1f(P.u.form, 9); gl.bindBuffer(gl.ARRAY_BUFFER, bs); gl.bufferSubData(gl.ARRAY_BUFFER, 0, SP.subarray(0, n * 10)); bind(bs); gl.drawArrays(gl.POINTS, 0, n); } }
      labels();
    }
    function smooth(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
    function labels() {
      var show = form > .9 && fe > .86 ? 1 : 0;
      labs.forEach(function (b, i) {
        var p = S.labels[i].p, w = M[3] * p[0] + M[7] * p[1] + M[11] * p[2] + M[15], x = (M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12]) / w, y = (M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13]) / w;
        var hw = b._w || (b._w = b.offsetWidth / 2 + 4), X = (x + 1) * W / 2, Y = (1 - y) * H / 2, off = w <= 0 || (foc >= 0 && S.labels[i].g !== foc && S.solo);
        X = Math.max(hw, Math.min(W - hw, X)); Y = Math.max(20, Math.min(H - 22, Y)); b.style.transform = 'translate(' + X.toFixed(1) + 'px,' + Y.toFixed(1) + 'px) translate(-50%,-50%)';
        var o = off ? 0 : show * (foc < 0 ? 1 : S.labels[i].g === foc ? 1 : .45), zi = Math.round(100 - w * 10); if (b._o !== o) { b._o = o; b.style.opacity = o; b.style.visibility = o ? 'visible' : 'hidden'; } if (b._z !== zi) { b._z = zi; b.style.zIndex = zi; }
      });
    }
    function step(now) {
      if (!run) return;
      var real = last ? (now - last) / 1000 : .016, dt = Math.min(.05, real); last = now; T += dt;
      form = Math.min(1, form + dt / 2.6); if (S.fly) fe += (S.fly() - fe) * Math.min(1, dt * 5); if (S.replay) play = Math.min(1, play + (form > .8 ? dt / S.replay : 0));
      yaw += (foc < 0 ? .055 : .025) * dt + vy; vy *= .93; pit += (goalP + Math.sin(T * .16) * .07 - pit) * Math.min(1, dt * 2);
      var k = Math.min(1, dt * 2.2); for (var i = 0; i < 3; i++) tgt[i] += (tg[i] - tgt[i]) * k; dist += (dg - dist) * k; draw(dt);
      if (++seen > 20 && real < .5 && !window.RONIN_FULL) { if (now - roll > 400) slow += real > .026 && gap < 20 || real > .06 ? 1 : -1; if (slow < 0) slow = 0; if (slow > 40) { slow = 0; if (NB && !lean && Q <= .75) { lean = true; draw(0); } else if (Q > .5) { Q -= .25; size(); draw(0); } else if (gap < 20 && real < .09) gap = 28;   // a weak graphics card: a steady 30 pictures a second
        else if (real > .09) { calm = true; api.stop(); play = form = fe = 1; tgt = tg.slice(); dist = dg; draw(0); } } }
    }
    var api = {
      start: function () { if (run || dead || calm) return; run = true; last = 0; RoninTick.add(step); }, stop: function () { run = false; RoninTick.del(step); }, focus: focus,
      again: function () { if (calm) return; play = 0; form = 1; api.start(); }, frame: function (o) { api.stop(); T = o.t || 0; form = o.form == null ? 1 : o.form; play = o.play == null ? 1 : o.play; if (o.yaw != null) yaw = o.yaw; if (o.pitch != null) pit = o.pitch; dist = dg; tgt = tg.slice(); size(); var n = o.sparks || 0; while (n--) S.sparks && S.sparks(SP, .03, foc); draw(.016); return cv; }
    };
    // the galaxy as a picture (w x h), names of the spells drawn on it: for "Make a picture to share"
    api.picture = function (w, h) {
      var was = run, k = [form, play, foc]; pic = true; api.stop(); form = play = 1; foc = -1; var ofe = fe; fe = 1; W = w; H = h; cv.width = w; cv.height = h; var od = dist, ot = tgt, oy = pit; dist = 1; pit = 1.02; tgt = [0, 0, 0]; draw(0);
      var B = [], o = document.createElement('canvas'); o.width = w; o.height = h; var c = o.getContext('2d'); c.globalCompositeOperation = 'lighter'; c.drawImage(cv, 0, 0); c.globalAlpha = .75; c.drawImage(cv, 0, 0); c.filter = 'blur(7px)'; c.drawImage(cv, 0, 0); c.filter = 'none'; c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.textAlign = 'left'; c.textBaseline = 'middle';
      S.labels.forEach(function (l) {
        var p = l.p, q = M[3] * p[0] + M[7] * p[1] + M[11] * p[2] + M[15], x = (M[0] * p[0] + M[4] * p[1] + M[8] * p[2] + M[12]) / q, y = (M[1] * p[0] + M[5] * p[1] + M[9] * p[2] + M[13]) / q, f = Math.round(w / 34);
        c.font = '600 ' + f + 'px Poppins,sans-serif'; var a = c.measureText(l.text + ' ').width, z = a + (l.small ? c.measureText(l.small).width : 0), X = Math.max(18, Math.min(w - z - 18, (x + 1) * w / 2 - z / 2)), Y = Math.max(f, Math.min(h - f, (1 - y) * h / 2 - f * .9));
        for (var n = 0; n < 9 && B.some(function (q) { return X < q[0] + q[1] + 12 && q[0] < X + z + 12 && Math.abs(Y - q[2]) < f * 1.25; }); n++) Y = Math.max(f, Y - f * 1.3); B.push([X, z, Y]);
        c.shadowColor = '#050915'; c.shadowBlur = 12; c.fillStyle = '#fff'; c.fillText(l.text, X, Y); c.fillText(l.text, X, Y); if (l.small) { c.fillStyle = l.color; c.fillText(l.small, X + a, Y); c.fillText(l.small, X + a, Y); }
      });
      form = k[0]; play = k[1]; foc = k[2]; dist = od; tgt = ot; pit = oy; fe = ofe; pic = false; size(); if (was) api.start(); else draw(0); return o;
    };
    var dx = 0, dy = 0, down = false, moved = 0;
    cv.addEventListener('pointerdown', function (e) { down = true; moved = 0; dx = e.clientX; dy = e.clientY; });
    addEventListener('pointermove', function (e) { if (!down) return; var a = e.clientX - dx, b = e.clientY - dy; dx = e.clientX; dy = e.clientY; moved += Math.abs(a) + Math.abs(b); yaw += a * .005; vy = a * .0012; goalP = Math.max(.12, Math.min(1.45, goalP + b * .004)); if (!run) { pit = goalP; draw(0); } else if (performance.now() - last > 11) step(performance.now()); });      // your hand on it: as many pictures as the screen shows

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
    var SK = [], wait = 0, TAIL = 9, fall = 3, FS_ = null;
    function sparks(o, dt, foc) {
      wait -= dt; if (wait <= 0 && SK.length < (F ? 20 : 34)) { var L = foc >= 0 ? node.filter(function (q) { return q.k === foc; }) : node; SK.push({ n: L[Math.floor(Math.random() * L.length)], u: 0, v: .55 + Math.random() * .35 }); wait = foc >= 0 ? .16 : .07; }
      var m = 0; fall -= dt; if (fall < 0) { fall = 5 + Math.random() * 6; var q0 = Math.random() * 6.283; FS_ = { a: [Math.cos(q0) * 1.9, .5 + Math.random() * .5, Math.sin(q0) * 1.9], u: 0, d: [(Math.random() - .5) * 2.2, -.55, (Math.random() - .5) * 2.2] }; }
      if (FS_) { FS_.u += dt * 1.15; for (var z = 0; z < 26; z++) { var e = FS_.u - z * .011, k = Math.max(0, 1 - Math.abs(FS_.u - .5) * 2) * (1 - z / 26); if (k > 0) o.set([FS_.a[0] + FS_.d[0] * e, FS_.a[1] + FS_.d[1] * e, FS_.a[2] + FS_.d[2] * e, .8 * k, .9 * k, k, .012 + .03 * (1 - z / 26), .5, -1, 0], 10 * m++); } if (FS_.u > 1.1) FS_ = null; }
      SK = SK.filter(function (q) { q.u += dt * q.v; return q.u < 1.25; });
      SK.forEach(function (q) {
        var C = mix(hex(D[q.n.k].c), [1, 1, 1], .4), end = q.u > 1 ? 1 - (q.u - 1) / .25 : 0;
        if (end) { o.set([q.n.p[0], q.n.p[1], q.n.p[2], C[0] * end, C[1] * end, C[2] * end, .1, .5, q.n.k, 0], 10 * m++); return; }
        for (var j = 0; j < TAIL && m < 398; j++) { var u = q.u - j * .014; if (u < .02) break; var r = .1 + (q.n.r - .1) * u, a = arm(q.n.k, r) + q.n.da * u, f = 1 - j / TAIL; o.set([Math.cos(a) * r, q.n.p[1] * u + .05 * Math.sin(u * 3.14), Math.sin(a) * r, C[0] * f, C[1] * f, C[2] * f, .034 * f + .006, .5, q.n.k, 0], 10 * m++); }
      }); return m;
    }
    var G = new Uint8Array(384); for (i = 0; i < 128; i++) { var u8 = (i + .5) / 128 * n - .5, i0 = Math.floor(u8), fr = u8 - i0, c0 = hex(D[(i0 + n) % n].c), c1 = hex(D[(i0 + 1) % n].c); fr = Math.max(0, Math.min(1, (fr - .3) / .4)); for (var ch = 0; ch < 3; ch++) G[i * 3 + ch] = 255 * (c0[ch] + (c1[ch] - c0[ch]) * fr); }
    var st = box.closest && box.closest('.star'), fly = st && !F0() ? function () { return Math.max(0, Math.min(1, (parseFloat(st.style.getPropertyValue('--p')) || 0) / .72)); } : null; function F0() { return still; }
    return scene(box, { gas: G, arms: n, fly: fly, pts: A, lines: B, labels: lab, sparks: sparks, pitch: F ? .95 : .62, dist: fly ? (F ? 2.75 : 3.0) : 2.6, zoom: F ? .62 : .5, zoomTo: F ? .42 : .62, shift: .27, solo: 1, edge: 1, pick: pick, yaw: .4 });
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
  window.RoninGalaxy = { macros: macros, fight: fight, warm: warm };
})();
