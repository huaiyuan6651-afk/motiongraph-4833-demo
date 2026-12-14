# -*- coding: utf-8 -*-
"""4833 第32批 60秒组 ×3：罗盘玫瑰 / 波包干涉 / 迷宫求解。号段 sample_006208-006210。四幕。"""
from mg_engine import build

# ===== 006208 COMPASS 罗盘玫瑰 · 60s =====
body208 = r'''
const D=60;
const PAL=[['#f59e0b','#b45309','#fde68a'],['#22d3ee','#0891b2','#a5f3fc'],
           ['#a78bfa','#6d28d9','#ddd6fe'],['#34d399','#047857','#a7f3d0']];
function draw(t){
  const u=clamp01(t/D);
  fill('#0a0b10');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1,pal=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const cx=W/2,cy=H/2, ap=seg(u,0,0.04)*fade;
  glow(cx,cy,560,pal[1],0.28*ap);
  const R=380, spin=u*TAU*0.4;
  for(const r of [R,R-26,R-96]) ring(cx,cy,r,pal[2],1.6,0.5*ap);
  // 刻度
  for(let i=0;i<72;i++){
    const a=i/72*TAU+spin, big=i%9===0;
    const r0=R-26, r1=R-(big?58:34);
    line(cx+Math.cos(a)*r0,cy+Math.sin(a)*r0,cx+Math.cos(a)*r1,cy+Math.sin(a)*r1,
      big?pal[2]:pal[0],big?3:1.4,ap*(big?0.9:0.5));
  }
  // 罗盘星芒：16 方位，交替长短
  for(let i=0;i<16;i++){
    const a=i/16*TAU-spin*0.6, len=i%4===0?R-110:(i%2===0?R-180:R-240);
    const tip=[cx+Math.cos(a)*len,cy+Math.sin(a)*len];
    const left=[cx+Math.cos(a+0.14)*54,cy+Math.sin(a+0.14)*54];
    const right=[cx+Math.cos(a-0.14)*54,cy+Math.sin(a-0.14)*54];
    polyFill([[cx,cy],left,tip],i%4===0?pal[0]:pal[1],ap*0.85);
    polyFill([[cx,cy],tip,right],i%4===0?pal[2]:pal[0],ap*0.55);
  }
  const NAMES=['N','NE','E','SE','S','SW','W','NW'];
  for(let i=0;i<8;i++){
    const a=i/8*TAU-spin*0.6-Math.PI/2;
    txt(NAMES[i],cx+Math.cos(a)*(R-150),cy+Math.sin(a)*(R-150),26,pal[2],ap*0.9,'center',800);
  }
  disc(cx,cy,16,pal[0],ap);disc(cx,cy,7,'#ffffff',ap);
  const names=['BRASS ROSE','CYAN ROSE','VIOLET ROSE','JADE ROSE'];
  label('COMPASS · '+names[st],ap);
  txt('COMPASS ROSE  /  SIXTEEN-POINT AZIMUTH DIAL',104,168,22,'#e8c98a',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?pal[0]:'#345',i<=st?0.95:0.4);
}
'''
build('sample_006208','COMPASS — Azimuth Rose','#0a0b10','Sixteen-point compass rose with tick dial, four acts switching palette and rotation',body208)

# ===== 006209 WAVEPACKET 波包干涉 · 60s =====
body209 = r'''
const D=60;
const PAL=[['#22d3ee','#f472b6','#facc15'],['#818cf8','#34d399','#fb7185'],
           ['#38bdf8','#c084fc','#4ade80'],['#f59e0b','#ec4899','#22d3ee']];
function draw(t){
  const u=clamp01(t/D);
  fill('#060b16');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1,pal=PAL[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const ap=seg(u,0,0.04)*fade, cy=H/2;
  glow(cy>0?W/2:0,cy,620,'#12304a',0.32*ap);
  x.save();x.globalAlpha=0.18*ap;x.strokeStyle='#29405a';x.lineWidth=1;
  for(let i=1;i<12;i++){const px=120+i*145;x.beginPath();x.moveTo(px,150);x.lineTo(px,H-150);x.stroke();}
  x.beginPath();x.moveTo(100,cy);x.lineTo(W-100,cy);x.stroke();x.restore();
  for(let g=0;g<3;g++){
    const col=pal[g], x0=((u*(0.16+g*0.025)+g/3)%1.3-0.15)*W;
    const env=150+g*18, k=0.008+g*0.0028, spd=2.2+g*0.7;
    const pts=[];
    for(let px=100;px<=W-100;px+=4){
      const d=px-x0;
      const amp=Math.exp(-(d*d)/(2*env*env));
      const y=cy-Math.sin(d*k-t*spd)*amp*330*(1-g*0.12);
      pts.push([px,y]);
    }
    trail(pts,col,10,ap*(0.2-g*0.04));
    trail(pts,col,4,ap*(0.9-g*0.12));
    trail(pts,'#ffffff',1.2,ap*0.4*(1-g*0.1));
    // 包络虚线
    x.save();x.globalAlpha=ap*0.28;x.strokeStyle=col;x.setLineDash([8,10]);x.lineWidth=1.2;
    x.beginPath();
    for(let px=100;px<=W-100;px+=6){const d=px-x0;const y=cy-Math.exp(-(d*d)/(2*env*env))*250*(1-g*0.12);px===100?x.moveTo(px,y):x.lineTo(px,y);}
    x.stroke();x.restore();
    disc(x0,cy,5,col,ap);
  }
  const names=['THREE PACKETS','COUNTER PROPAGATE','ENVELOPE / VIEW','RECOMPOSE / FIELD'];
  label('WAVEPACKET · '+names[st],ap);
  txt('WAVEPACKET  /  GAUSSIAN ENVELOPE INTERFERENCE',104,168,22,'#8fc8e8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?pal[i]:'#345',i<=st?0.95:0.4);
}
'''
build('sample_006209','WAVEPACKET — Gaussian Interference','#060b16','Three gaussian wave packets propagating and interfering with visible envelope curves, four acts',body209)

# ===== 006210 MAZE 迷宫求解 · 60s =====
body210 = r'''
const D=60, COLS=24, ROWS=13, CS=68;
const OX=(W-COLS*CS)/2, OY=(H-ROWS*CS)/2;
const WALLS=[]; // [x1,y1,x2,y2] in cell grid coords
const SEEN={};
function key(a,b){return a<b?a+'_'+b:b+'_'+a;}
function buildMaze(){
  const visited=new Set(), stack=[[0,0]]; visited.add('0,0');
  while(stack.length){
    const [c,r]=stack[stack.length-1];
    const nb=[];
    if(c>0&&!visited.has((c-1)+','+r)) nb.push([c-1,r]);
    if(c<COLS-1&&!visited.has((c+1)+','+r)) nb.push([c+1,r]);
    if(r>0&&!visited.has(c+','+(r-1))) nb.push([c,r-1]);
    if(r<ROWS-1&&!visited.has(c+','+(r+1))) nb.push([c,r+1]);
    if(!nb.length){stack.pop();continue;}
    const [nc,nr]=nb[Math.floor(rnd(stack.length*31+c*7+r*13,99)*nb.length)];
    WALLS.push([c+0.5,r+0.5,nc+0.5,nr+0.5]);
    SEEN[key(c+','+r,nc+','+nr)]=true;
    visited.add(nc+','+nr);stack.push([nc,nr]);
  }
}
buildMaze();
function path(){
  const prev={},q=[[0,0]],vis=new Set(['0,0']);
  while(q.length){
    const [c,r]=q.shift();
    if(c===COLS-1&&r===ROWS-1)break;
    for(const [dc,dr] of [[1,0],[-1,0],[0,1],[0,-1]]){
      const nc=c+dc,nr=r+dr,k=nc+','+nr;
      if(nc<0||nr<0||nc>=COLS||nr>=ROWS||vis.has(k))continue;
      if(!SEEN[key(c+','+r,k)])continue;
      vis.add(k);prev[k]=[c,r];q.push([nc,nr]);
    }
  }
  const p=[],k=(COLS-1)+','+(ROWS-1);
  if(!(k in prev)&&k!=='0,0')return p;
  let cur=[COLS-1,ROWS-1];
  while(cur){p.push([cur[0]+0.5,cur[1]+0.5]);cur=prev[cur[0]+','+cur[1]];}
  return p.reverse();
}
const PATH=path();
function draw(t){
  const u=clamp01(t/D);
  fill('#070a12');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const COLS4=['#22d3ee','#a78bfa','#34d399','#f472b6'],col=COLS4[st];
  const fade=0.6+0.4*Math.min(seg(su,0,0.05),seg(1-su,0,0.05));
  const ap=seg(u,0,0.04)*fade;
  glow(W/2,H/2,720,'#12243a',0.3*ap);
  rect(OX-10,OY-10,COLS*CS+20,ROWS*CS+20,'#0d1624',ap*0.95);
  // 迷宫墙：边
  for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){
    const px=OX+c*CS,py=OY+r*CS;
    const grow=seg(u,0,0.25+(c+r)/COLS*0.18);
    if(!SEEN[key(c+','+r,(c+1)+','+r)]&&c<COLS-1) line(px+CS,py,px+CS,py+CS,'#4b6390',2.4,ap*grow*0.8);
    if(!SEEN[key(c+','+r,c+','+(r+1))]&&r<ROWS-1) line(px,py+CS,px+CS,py+CS,'#4b6390',2.4,ap*grow*0.8);
  }
  line(OX,OY,OX+COLS*CS,OY,'#4b6390',2.4,ap);
  line(OX,OY+ROWS*CS,OX+COLS*CS,OY+ROWS*CS,'#4b6390',2.4,ap);
  line(OX,OY,OX,OY+ROWS*CS,'#4b6390',2.4,ap);
  line(OX+COLS*CS,OY,OX+COLS*CS,OY+ROWS*CS,'#4b6390',2.4,ap);
  // 生成阶段：沿雕刻顺序的移动光点
  if(u<0.46){
    const gi=Math.floor(seg(u,0.02,0.44)*WALLS.length);
    if(gi>0&&gi<WALLS.length){
      const w=WALLS[gi-1];
      const gx=OX+w[2]*CS, gy=OY+w[3]*CS;
      glow(gx,gy,60,'#22d3ee',0.6*ap);disc(gx,gy,7,'#a5f3fc',ap);
      const trailN=Math.min(24,gi), pts=[];
      for(let k=trailN;k>0;k--){const ww=WALLS[gi-k];pts.push([OX+ww[2]*CS,OY+ww[3]*CS]);}
      trail(pts,'#22d3ee',3,ap*0.5);
    }
  }
  // 求解路径：第三幕起逐步展开
  const pp=seg(u,0.46,0.86), n=Math.max(1,Math.floor(pp*PATH.length));
  if(n>1){
    const pts=PATH.slice(0,n).map(p=>[OX+p[0]*CS,OY+p[1]*CS]);
    trail(pts,col,5,ap*0.92);
    const head=pts[pts.length-1];
    glow(head[0],head[1],40,col,0.6*ap);disc(head[0],head[1],8,'#ffffff',ap);
  }
  disc(OX+CS/2,OY+CS/2,10,'#4ade80',ap);
  if(u>0.84)disc(OX+(COLS-0.5)*CS,OY+(ROWS-0.5)*CS,10,'#f87171',ap*seg(u,0.84,0.9));
  const names=['GENERATE','CARVE / PASSAGES','SOLVE / BFS','ROUTE / REVEAL'];
  label('MAZE · '+names[st],ap);
  txt('MAZE  /  RECURSIVE CARVE AND BREADTH-FIRST SOLVE',104,168,22,'#93b6d8',ap*0.9,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?col:'#345',i<=st?0.95:0.4);
}
'''
build('sample_006210','MAZE — Carve and Solve','#070a12','Recursively carved maze revealed then solved by breadth-first search with animated route, four acts',body210)
