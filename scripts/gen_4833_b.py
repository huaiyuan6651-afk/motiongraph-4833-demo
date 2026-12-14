# -*- coding: utf-8 -*-
"""4833 第32批 30秒组 ×3：环面纽结 / 李萨如 / 球体堆积。号段 sample_006205-006207。"""
from mg_engine import build

# ===== 006205 TORUSKNOT 环面纽结 · 30s =====
body205 = r'''
const D=30, P=3, Q=7;
function knot(s,u){
  const a=TAU*s, r=200+60*Math.cos(Q*a);
  let X=r*Math.cos(P*a),Y=r*Math.sin(P*a),Z=60*Math.sin(Q*a);
  const ry=u*TAU*0.6, rx=0.65+0.2*Math.sin(u*TAU*0.3);
  let X2=X*Math.cos(ry)+Z*Math.sin(ry),Z2=-X*Math.sin(ry)+Z*Math.cos(ry);
  let Y2=Y*Math.cos(rx)-Z2*Math.sin(rx),Z3=Y*Math.sin(rx)+Z2*Math.cos(rx);
  const k=560/(560-Z3);
  return [W/2+X2*k*1.62,H/2+Y2*k*1.62,Z3];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#080611');
  glow(W/2,H/2,660,'#3b1d5e',0.5*seg(u,0,0.25));
  const ap=seg(u,0,0.1);
  for(let r=180;r<=500;r+=106) ring(W/2,H/2,r,'#2e2450',1,0.28*ap);
  const N=560, pts=[];
  for(let i=0;i<=N;i++) pts.push(knot(i/N,u));
  for(let i=1;i<pts.length;i++){
    const dep=(pts[i][2]+100)/200;
    line(pts[i-1][0],pts[i-1][1],pts[i][0],pts[i][1],
      mixCol('#a78bfa','#f0abfc',dep),2.2+dep*1.6,ap*(0.45+dep*0.5));
  }
  // 沿结线行进的高光点
  for(let h=0;h<6;h++){
    const s=((u*0.28+h/6)%1+1)%1, p=knot(s,u);
    glow(p[0],p[1],30,'#fde68a',0.5*ap);
    disc(p[0],p[1],6,'#fff7d6',ap);
  }
  const names=['P3 Q7 / PROJECTION','ROTATION / Y AXIS','TILT / OSCILLATE','TRACER / SIX'];
  const st=Math.min(3,Math.floor(u*4));
  label('TORUSKNOT · '+names[st],ap);
  txt('TORUS KNOT  /  (3,7) PARAMETRIC SPACE CURVE',104,168,22,'#bba4e8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#a78bfa':'#345',i<=st?0.95:0.4);
}
'''
build('sample_006205','TORUSKNOT — Parametric Space Curve','#080611','A (3,7) torus knot rotating in 3D with six travelling highlight tracers',body205)

# ===== 006206 LISSAJOUS 李萨如谐振 · 30s =====
body206 = r'''
const D=30;
const SETS=[[3,2],[4,3],[5,4],[7,5]];
const COL=['#22d3ee','#f472b6','#fbbf24','#a78bfa'];
function pos(p,s,u){
  const ph=u*TAU*0.12;
  const X=Math.sin(p[0]*s+ph)*640;
  const Y=Math.sin(p[1]*s+ph*0.6+Math.PI/4)*430;
  return [W/2+X,H/2+Y];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#060810');
  glow(W/2,H/2,640,'#182038',0.45*seg(u,0,0.25));
  const ap=seg(u,0,0.1);
  x.save();x.globalAlpha=0.16*ap;x.strokeStyle='#28344e';x.lineWidth=1;
  for(let i=1;i<8;i++){x.beginPath();x.moveTo(W/2+i*120,120);x.lineTo(W/2+i*120,H-120);x.stroke();
    x.beginPath();x.moveTo(120,H/2+i*70);x.lineTo(W-120,H/2+i*70);x.stroke();}
  x.restore();
  const st=Math.min(3,Math.floor(u*4)), su=(u*4)%1;
  const fade=0.55+0.45*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  for(let g=0;g<4;g++){
    const col=COL[g], P=SETS[g], N=900;
    const pts=[];
    for(let i=0;i<=N;i++) pts.push(pos(P,i/N*TAU*2,u));
    trail(pts,col,2.6,ap*fade*(g===st?0.85:0.22));
    if(g===st){
      for(let h=0;h<3;h++){
        const s=((u*0.32+h/3)%1+1)%1, p=pos(P,s*TAU*2,u);
        glow(p[0],p[1],28,col,0.5*ap);disc(p[0],p[1],6,'#ffffff',ap);
      }
    }
  }
  const names=['RATIO 3:2','RATIO 4:3','RATIO 5:4','RATIO 7:5'];
  label('LISSAJOUS · '+names[st],ap);
  txt('LISSAJOUS  /  HARMONIC FREQUENCY RATIO SWEEP',104,168,22,'#9fc4e0',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?COL[i]:'#345',i<=st?0.95:0.4);
}
'''
build('sample_006206','LISSAJOUS — Harmonic Ratio Sweep','#060810','Four Lissajous frequency ratios overlaid, active pair highlighted with travelling tracers',body206)

# ===== 006207 SPHEREPACK 球体密堆积 · 30s =====
body207 = r'''
const D=30, R=62, GX=16, GY=11;
const BALLS=[];
for(let row=0;row<GY;row++)for(let col=0;col<GX;col++){
  const px=(col-(GX-1)/2)*R*2+(row%2?R:0);
  const py=(row-(GY-1)/2)*R*1.74;
  BALLS.push([px,py,rnd(row*GX+col,7)*TAU]);
}
function draw(t){
  const u=clamp01(t/D);
  fill('#050a12');
  glow(W/2,H/2,700,'#12314a',0.5*seg(u,0,0.25));
  const ap=seg(u,0,0.1), rot=u*TAU*0.35, tilt=0.45+0.22*Math.sin(u*TAU*0.4);
  const arr=BALLS.map(b=>{
    let X=b[0]*Math.cos(rot)-b[1]*Math.sin(rot);
    let Y=b[0]*Math.sin(rot)+b[1]*Math.cos(rot);
    let Z=Y*Math.sin(tilt);
    Y=Y*Math.cos(tilt);
    const k=760/(760-Z);
    return [W/2+X*k,H/2+Y*k,Z];
  });
  arr.sort((a,b)=>a[2]-b[2]);
  for(const p of arr){
    const dep=(p[2]+420)/840, r=R*(0.78+dep*0.42);
    const col=mixCol('#1e5a8a','#7dd3fc',dep);
    glow(p[0]-r*0.2,p[1]-r*0.2,r*1.5,col,0.28*ap);
    disc(p[0],p[1],r,col,ap*0.92);
    disc(p[0]-r*0.28,p[1]-r*0.3,r*0.3,'#ffffff',ap*0.32*dep);
    ring(p[0],p[1],r,mixCol(col,'#ffffff',0.4),1.4,ap*0.5);
  }
  const names=['HEX PACK / TILT','ROTATE / Z','DEPTH / SCALE','SPECULAR / PASS'];
  const st=Math.min(3,Math.floor(u*4));
  label('SPHEREPACK · '+names[st],ap);
  txt('SPHEREPACK  /  HEXAGONAL CLOSE PACKING IN PERSPECTIVE',104,168,22,'#8fc2e0',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#7dd3fc':'#345',i<=st?0.95:0.4);
}
'''
build('sample_006207','SPHEREPACK — Close Packing','#050a12','Hexagonal close-packed spheres tilting and rotating with depth scaling and specular highlights',body207)
