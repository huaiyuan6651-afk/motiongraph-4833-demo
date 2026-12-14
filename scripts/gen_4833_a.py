# -*- coding: utf-8 -*-
"""4833 第32批 12秒组 ×4：超立方体 / 泰森多边形 / 相位摆 / 蜂巢脉冲。
   号段 sample_006201-006204。本组题材为十种独立视觉机制之一。"""
from mg_engine import build

# ===== 006201 TESSERACT 四维超立方体 · 12s =====
body201 = r'''
const D=12;
const VER=[];
for(let i=0;i<16;i++) VER.push([(i&1)?1:-1,(i&2)?1:-1,(i&4)?1:-1,(i&8)?1:-1]);
const EDG=[];
for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){
  let d=0,v=i^j; while(v){d+=v&1;v>>=1;}
  if(d===1) EDG.push([i,j]);
}
function proj(v,u){
  const aw=u*0.85,bw=u*0.55,cw=u*0.3;
  let x1=v[0]*Math.cos(aw)-v[3]*Math.sin(aw);
  let w1=v[0]*Math.sin(aw)+v[3]*Math.cos(aw);
  let y1=v[1]*Math.cos(bw)-v[2]*Math.sin(bw);
  let z1=v[1]*Math.sin(bw)+v[2]*Math.cos(bw);
  const k=2.8/(2.8-w1);
  let X=x1*k,Y=y1*k,Z=z1*k;
  const ry=u*0.7,rx=0.42;
  let X2=X*Math.cos(ry)+Z*Math.sin(ry);
  let Z2=-X*Math.sin(ry)+Z*Math.cos(ry);
  let Y2=Y*Math.cos(rx)-Z2*Math.sin(rx);
  Z2=Y*Math.sin(rx)+Z2*Math.cos(rx);
  const k2=4.6/(4.6-Z2);
  return [W/2+X2*k2*230,H/2+Y2*k2*230,Z2,w1];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#05070f');
  glow(W/2,H/2,620,'#16224a',0.62*seg(u,0,0.3));
  const ap=seg(u,0,0.14);
  for(let r=140;r<=520;r+=95) ring(W/2,H/2,r,'#23315e',1,0.3*ap);
  const P=VER.map(v=>proj(v,u));
  for(const [a,b] of EDG){
    const A=P[a],B=P[b];
    const dep=(A[2]+B[2]+6)/12;
    const col=mixCol('#3b82f6','#a78bfa',dep);
    line(A[0],A[1],B[0],B[1],col,1.5+dep*1.8,ap*(0.4+dep*0.5));
  }
  for(let i=0;i<P.length;i++){
    const p=P[i], dep=(p[2]+3)/6, r=4+dep*6;
    glow(p[0],p[1],r*3,'#60a5fa',0.4*ap);
    disc(p[0],p[1],r,mixCol('#93c5fd','#ffffff',dep),ap*0.95);
  }
  const names=['HYPERCUBE / 4D','PROJECTION / ROTATE','EDGES / 32','DEPTH / SHIFT'];
  const st=Math.min(3,Math.floor(u*4));
  label('TESSERACT · '+names[st],ap);
  txt('TESSERACT  /  FOUR-DIMENSIONAL HYPERCUBE PROJECTION',104,168,22,'#8fa8e8',ap*0.9,'left',500);
  chapterLabel('GEOMETRIC / CONSTRUCT',0,1);
}
'''
build('sample_006201','TESSERACT — Hypercube Projection','#05070f','Sixteen 4D vertices rotating through two rotation planes, 32 edges projected to 2D',body201)

# ===== 006202 VORONOI 泰森多边形 · 12s =====
body202 = r'''
const D=12, N=26;
const BASE=[];
for(let i=0;i<N;i++) BASE.push([90+rnd(i,1)*1740,120+rnd(i,2)*840,rnd(i,3)*TAU,0.7+rnd(i,4)*0.9]);
const PAL=['#22d3ee','#818cf8','#34d399','#f472b6','#fbbf24','#a78bfa'];
function clip(poly,nx,ny,c){
  const out=[];
  for(let i=0;i<poly.length;i++){
    const A=poly[i],B=poly[(i+1)%poly.length];
    const da=nx*A[0]+ny*A[1]-c, db=nx*B[0]+ny*B[1]-c;
    if(da<=0) out.push(A);
    if((da<0&&db>0)||(da>0&&db<0)){
      const t=da/(da-db);
      out.push([A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t]);
    }
  }
  return out;
}
function draw(t){
  const u=clamp01(t/D);
  fill('#07101a');
  const ap=seg(u,0,0.12);
  const S=BASE.map((b,i)=>[b[0]+Math.sin(u*TAU*b[3]+b[2])*70, b[1]+Math.cos(u*TAU*b[3]*0.8+b[2])*54]);
  for(let i=0;i<N;i++){
    let poly=[[-100,-100],[W+100,-100],[W+100,H+100],[-100,H+100]];
    for(let j=0;j<N&&poly.length;j++){
      if(i===j) continue;
      const nx=S[j][0]-S[i][0], ny=S[j][1]-S[i][1];
      const c=(S[j][0]*S[j][0]+S[j][1]*S[j][1]-S[i][0]*S[i][0]-S[i][1]*S[i][1])/2;
      poly=clip(poly,nx,ny,c);
    }
    if(poly.length<3) continue;
    const col=PAL[i%PAL.length];
    const grow=seg(u,0.04,0.4+ (i%5)*0.04);
    const cx=poly.reduce((s,p)=>s+p[0],0)/poly.length;
    const cy=poly.reduce((s,p)=>s+p[1],0)/poly.length;
    const sp=poly.map(p=>[cx+(p[0]-cx)*grow,cy+(p[1]-cy)*grow]);
    polyFill(sp,col,0.20*ap);
    polyStroke(sp,mixCol(col,'#ffffff',0.35),2,0.75*ap);
    disc(S[i][0],S[i][1],4.5,mixCol(col,'#ffffff',0.5),ap*0.95);
  }
  label('VORONOI',ap);
  txt('VORONOI  /  MOVING SITE CELLULAR TESSELLATION',104,168,22,'#8fd9d0',ap*0.9,'left',500);
  chapterLabel('GEOMETRIC / CONSTRUCT',0,1);
}
'''
build('sample_006202','VORONOI — Cellular Tessellation','#07101a','Twenty-six drifting seed sites, each half-plane clipped into an animated Voronoi cell',body202)

# ===== 006203 PENDULUM 相位摆 · 12s =====
body203 = r'''
const D=12, N=22;
const COL=['#22d3ee','#818cf8','#f472b6','#fbbf24','#34d399','#a78bfa'];
function bob(i,t){
  const Nn=51;
  const cyc=Nn+(i%6);
  const om=TAU*cyc/24;
  const L=200+i*7.5;
  const th=0.95*Math.sin(om*t-i*0.06);
  const hx=170+i*77;
  return [hx+Math.sin(th)*L, 150+Math.cos(th)*L, hx];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#060a14');
  glow(W/2,620,700,'#13213c',0.5*seg(u,0,0.3));
  const ap=seg(u,0,0.12);
  rect(90,132,1740,4,'#334466',3*ap);
  for(let i=0;i<N;i++){
    const b=bob(i,t), col=COL[i%COL.length];
    line(b[2],134,b[0],b[1],'#64748b',1.4,0.45*ap);
    // 末端拖尾
    for(let k=1;k<12;k++){
      const p=bob(i,t-k*0.075);
      disc(p[0],p[1],4.2-k*0.22,col,ap*(1-k/13)*0.5);
    }
    glow(b[0],b[1],22,col,0.35*ap);
    disc(b[0],b[1],7,col,ap*0.95);
    disc(b[0],b[1],2.6,'#ffffff',ap);
  }
  // 底部波形带：把末端 y 连成曲线
  const pts=[];
  for(let i=0;i<N;i++){const b=bob(i,t);pts.push([b[0],Math.min(H-90,b[1]+180)]);}
  trail(pts,'#7dd3fc',2,ap*0.55);
  label('PHASE PENDULUM',ap);
  txt('PHASE PENDULUM  /  TWENTY-TWO DETUNED OSCILLATORS',104,168,22,'#8fb8e8',ap*0.9,'left',500);
  chapterLabel('GEOMETRIC / CONSTRUCT',0,1);
}
'''
build('sample_006203','PHASE PENDULUM — Detuned Oscillators','#060a14','Twenty-two pendulums with detuned periods forming a travelling phase wave',body203)

# ===== 006204 HEXHIVE 蜂巢脉冲 · 12s =====
body204 = r'''
const D=12, R=46, DX=R*1.732, DY=R*1.5;
const CELLS=[];
for(let row=-1;row<15;row++)for(let col=-1;col<24;col++){
  const px=col*DX+(row%2?DX/2:0)+40;
  const py=row*DY+40;
  if(px>-60&&px<W+60&&py>-60&&py<H+60) CELLS.push([px,py,Math.hypot(px-W/2,py-H/2)]);
}
function draw(t){
  const u=clamp01(t/D);
  fill('#050c10');
  glow(W/2,H/2,680,'#0d3a36',0.55*seg(u,0,0.3));
  const ap=seg(u,0,0.12), pulse=u*TAU*2.2;
  for(const c of CELLS){
    const wave=Math.sin(c[2]*0.011-pulse);
    const k=(wave+1)/2;
    const grow=seg(u,0,0.28+c[2]/1900);
    const rr=(R-5)*grow*(0.72+0.28*k);
    const col=mixCol('#0f766e','#5eead4',k);
    polyFill(ngon(c[0],c[1],rr,6,Math.PI/6),col,ap*(0.16+0.44*k));
    polyStroke(ngon(c[0],c[1],rr,6,Math.PI/6),mixCol(col,'#ffffff',0.3),1.6,ap*(0.4+0.5*k));
    if(k>0.82) disc(c[0],c[1],2.6+5*(k-0.82),'#ccfbf1',ap*(k-0.82)*4);
  }
  label('HEXHIVE',ap);
  txt('HEXHIVE  /  CONCENTRIC HEXAGONAL PULSE FIELD',104,168,22,'#7ed8cc',ap*0.9,'left',500);
  chapterLabel('GEOMETRIC / CONSTRUCT',0,1);
}
'''
build('sample_006204','HEXHIVE — Hexagonal Pulse Field','#050c10','Hexagonal honeycomb grid with an outward travelling concentric pulse and bright cell cores',body204)
