/* © 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A Fights as lines: many are played, the best one is gold. */
(function(){
var box=document.querySelector('.hero')||document.querySelector('.phead'),home=box&&box.classList.contains('hero');
var now=new Date(),end=new Date(2027,0,7),holiday=now<end,h=document.getElementById('hol');
if(h&&holiday)h.hidden=false;
// light that follows the mouse (or the finger) on cards and buttons
var SEL='.panel,.stat,.btn,.card,.cls,details.faq,details.tcls,.dl',cur=null,ev=null;
document.addEventListener('pointermove',function(p){if(ev){ev=p;return}ev=p;requestAnimationFrame(function(){var e=ev;ev=null;var g=e.target.closest&&e.target.closest(SEL);if(g!==cur){if(cur)cur.classList.remove('lit');cur=g;if(g)g.classList.add('lit')}
if(g){var b=g.getBoundingClientRect();g.style.setProperty('--mx',(e.clientX-b.left)+'px');g.style.setProperty('--my',(e.clientY-b.top)+'px')}})},{passive:true});
document.addEventListener('pointerdown',function(e){var g=e.target.closest&&e.target.closest(SEL);if(g){var b=g.getBoundingClientRect();g.style.setProperty('--mx',(e.clientX-b.left)+'px');g.style.setProperty('--my',(e.clientY-b.top)+'px');g.classList.add('lit');if(e.pointerType!='mouse')setTimeout(function(){g.classList.remove('lit')},900)}},{passive:true});
if(!box||!window.requestAnimationFrame)return;
var c=document.createElement('canvas'),x=c.getContext('2d');if(!x)return;c.className='fx';c.setAttribute('aria-hidden','true');box.insertBefore(c,box.firstChild);if(getComputedStyle(c).display=='none'){c.remove();return}
var still=matchMedia('(prefers-reduced-motion:reduce)').matches,W,H,D,ox,oy,L=[],S=[],seed=4,vis=true,t0=performance.now(),last=0;
function r(){seed=(seed*9301+49297)%233280;return seed/233280}
function g(){return (r()+r()+r()+r()-2)*.9}
function size(){var b=box.getBoundingClientRect(),i=box.querySelector('.hero-art img');W=b.width;H=b.height;D=Math.min(2,window.devicePixelRatio||1);c.width=W*D;c.height=H*D;
if(i){var q=i.getBoundingClientRect();ox=q.left-b.left+q.width/2;oy=q.top-b.top+q.height/2}else{ox=-30;oy=H*.62}
seed=4;L=[];var n=W<700?34:home?84:46;for(var k=0;k<n;k++)L.push([oy+H*g()*.62,H*g()*.2,.06+r()*.2,r()*6.28,.12+r()*.22]);
S=[];if(holiday&&home)for(k=0;k<(W<700?26:60);k++)S.push([r()*W,r()*H,.6+r()*1.9,.12+r()*.3,r()*6.28,.2+r()*.5])}
function gold(p){var l=W-ox,a=[ox,home?oy:H*.13],b=[ox+l*.1,H*.03],d=[ox+l*.45,H*.05],e=[W+20,H*(home?.09:.12)],u=1-p;return [u*u*u*a[0]+3*u*u*p*b[0]+3*u*p*p*d[0]+p*p*p*e[0],u*u*u*a[1]+3*u*u*p*b[1]+3*u*p*p*d[1]+p*p*p*e[1]]}
function draw(t){x.setTransform(D,0,0,D,0,0);x.clearRect(0,0,W,H);var l=W-ox+20,k,q,s=Math.min(1,t/1400),e=1-Math.pow(1-s,3);
x.save();x.beginPath();x.rect(0,0,ox+l*e,H);x.clip();x.lineWidth=1;for(k=0;k<L.length;k++){q=L[k];var w=still?0:Math.sin(t/1000*q[4]+q[3])*H*.035;x.strokeStyle='rgba(69,177,255,'+q[2]+')';x.beginPath();x.moveTo(ox,oy);x.bezierCurveTo(ox+l*.35,oy+q[1]+w,ox+l*.65,q[0]-q[1]*.4-w,W+20,q[0]+w*.6);x.stroke()}x.restore();
var m=still?1:Math.max(0,Math.min(1,(t-700)/1700)),n=Math.ceil(70*m);if(n>1){x.lineCap='round';for(var z=0;z<2;z++){x.strokeStyle=z?'rgba(255,217,138,.95)':'rgba(240,187,92,.2)';x.lineWidth=z?1.8:7;x.beginPath();for(k=0;k<=n;k++){q=gold(k/70);k?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1])}x.stroke()}
if(!still&&m==1){var f=((t-2400)%5200)/1500;if(f<1){q=gold(f);var a=x.createRadialGradient(q[0],q[1],0,q[0],q[1],26);a.addColorStop(0,'rgba(255,240,205,.95)');a.addColorStop(.25,'rgba(255,217,138,.5)');a.addColorStop(1,'rgba(240,187,92,0)');x.fillStyle=a;x.fillRect(q[0]-26,q[1]-26,52,52)}}}
for(k=0;k<S.length;k++){q=S[k];var y=still?q[1]:(q[1]+t/1000*q[3]*60)%(H+8)-4;x.fillStyle='rgba(255,255,255,'+q[5]+')';x.beginPath();x.arc(q[0]+(still?0:Math.sin(t/1500+q[4])*9),y,q[2],0,6.29);x.fill()}}
function loop(n){if(!vis||document.hidden)return;requestAnimationFrame(loop);if(n-last<32)return;last=n;draw(n-t0)}
size();draw(still?9999:0);
var img=box.querySelector('.hero-art img');if(img&&!img.complete)img.addEventListener('load',function(){size();if(still)draw(9999)});
var tm;addEventListener('resize',function(){clearTimeout(tm);tm=setTimeout(function(){size();draw(still?9999:performance.now()-t0)},150)});
if(!still){if(window.IntersectionObserver)new IntersectionObserver(function(e){var v=e[0].isIntersecting;if(v&&!vis){vis=v;requestAnimationFrame(loop)}vis=v}).observe(box);
document.addEventListener('visibilitychange',function(){if(!document.hidden&&vis)requestAnimationFrame(loop)});requestAnimationFrame(loop)}
})();
