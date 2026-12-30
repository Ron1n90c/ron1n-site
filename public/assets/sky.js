// (c) 2026 Ron1n90c (Ron1n). All rights reserved. RONIN-AP1-2299356FE73A918DF5186BE8090E45069983149A  The sky of every page: gold threads and dust. Menu and top bar.
(function(){var $=function(q){return document.getElementById(q)},n=$('n1'),x=$('nx'),b=$('nm');function mo(o){x.classList.toggle('on',o);b.setAttribute('aria-expanded',o);if(o)x.querySelector('button').focus()}
b.onclick=function(){mo(true)};x.onclick=function(){mo(false)};addEventListener('keydown',function(e){if(e.key==='Escape'&&x.classList.contains('on')){mo(false);b.focus()}});
function s(){n.classList.toggle('solid',scrollY>30)}addEventListener('scroll',s,{passive:true});s();
var v=$('sky'),c=v.getContext('2d');if(!c)return;var still=matchMedia('(prefers-reduced-motion:reduce)').matches,W,H,R,S,w0;
function size(){W=w0=innerWidth;H=innerHeight;R=Math.min(1,devicePixelRatio||1,Math.sqrt(1.6e6/(W*H)));v.width=W*R;v.height=H*R;S=[];for(var i=0;i<(W<700?26:60);i++)S.push({x:Math.random()*W,y:Math.random()*H,r:Math.pow(Math.random(),3)*3.2+.5,v:.1+Math.random()*.35,a:.15+Math.random()*.5,h:Math.random()*6.28,b:i%7==0})}size();
addEventListener('resize',function(){if(innerWidth!==w0){size();if(still)draw(1e6)}});
var d=document.createElement('canvas');d.width=d.height=64;var k=d.getContext('2d'),g=k.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,232,180,1)');g.addColorStop(.25,'rgba(240,187,92,.55)');g.addColorStop(1,'rgba(240,187,92,0)');k.fillStyle=g;k.fillRect(0,0,64,64);
function draw(now){var t=now/1000,q=scrollY;c.setTransform(R,0,0,R,0,0);c.clearRect(0,0,W,H);
for(var k=0;k<3;k++){var y=H*(.5+.3*Math.sin(q/H*.9+k*2.1)),a=H*(.07+.035*k),f=.5+.5*Math.sin(q/H*1.6+k*2);c.beginPath();for(var i=0;i<=48;i++){var u=i/48,X=-20+(W+40)*u,Y=y+Math.sin(u*5+t*.35+k*1.7+q/900)*a+Math.sin(u*11-t*.22+k)*a*.3;i?c.lineTo(X,Y):c.moveTo(X,Y)}c.strokeStyle='rgba(240,187,92,'+(.03+.04*f)+')';c.lineWidth=7;c.stroke();c.strokeStyle=k==1?'rgba(110,170,255,'+(.1+.16*f)+')':'rgba(255,214,140,'+(.12+.24*f)+')';c.lineWidth=1.2;c.stroke()}
S.forEach(function(s){if(!still){s.y-=s.v;s.x+=Math.sin(t*.6+s.h)*.16;if(s.y<-12)s.y=H+10}var r=(s.b?5:2.4)*s.r;c.globalAlpha=s.a*(.5+.3*Math.sin(t*1.3+s.h));c.drawImage(d,s.x-r,s.y-r,r*2,r*2)});c.globalAlpha=1}
let av=33,n0=0,lv=0,gap=30,lp=0,sk=0;function pace(now){const d=now-lp;lp=now;if(d<400){av+=(d-av)*.05;if(++n0>90&&av>52){n0=0;av=33;lv++;document.documentElement.classList.add('lite')}}}
function loop(now){pace(now);if(lv>1){RoninTick.del(loop);return}if(lv&&(sk^=1))return;draw(now)}
if(still)draw(1e6);else RoninTick.add(loop)})();
