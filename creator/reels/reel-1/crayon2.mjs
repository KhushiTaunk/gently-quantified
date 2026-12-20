// Flat dark backdrop, filled like a crayon block: solid in the middle, streaky only at the edges. usage: node crayon2.mjs <out.png> <w> <h> [seed]
import { launch } from './cdp.mjs';
import { writeFileSync } from 'node:fs';
const [OUT, W, H, SEED] = [process.argv[2], +process.argv[3], +process.argv[4], +(process.argv[5] || 11)];
const c = await launch({ width: 800, height: 600, port: 9392 });
await c.send('Page.enable'); await c.send('Runtime.enable');
const data = await c.ev(`(()=>{let s=${SEED};const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
 const W=${W},H=${H},cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
 g.fillStyle='#2e2a26';g.fillRect(0,0,W,H);                 // the paper under the crayon, only seen at the edges
 g.lineCap='round';
 // horizontal crayon passes; ends are ragged, the middle is covered solidly
 for(let y=-4;y<H+4;y+=2.2){ const edgeY=Math.min(y,H-y), fadeY=Math.max(0,Math.min(1,(edgeY-4)/26));
  const x0=4+R()*34+(1-fadeY)*R()*60, x1=W-4-R()*34-(1-fadeY)*R()*60;
  g.strokeStyle='#1c1916';g.globalAlpha=(0.55+0.45*fadeY)*(R()<0.12*(1-fadeY)?0.3:1);g.lineWidth=3.4+R()*2;
  g.beginPath();g.moveTo(x0,y+(R()-.5));g.lineTo(x1,y+(R()-.5));g.stroke();
  if(fadeY>0.6){g.globalAlpha=1;g.lineWidth=4;g.beginPath();g.moveTo(x0+30,y);g.lineTo(x1-30,y);g.stroke();} }
 // a few streak gaps near the left and right ends, like wax skipping over paper grain
 for(let i=0;i<${Math.round(H / 3)};i++){const y=R()*H,left=R()<.5,len=10+R()*50,x=left?6+R()*40:W-6-R()*40-len;
  g.strokeStyle='#2e2a26';g.globalAlpha=0.35+R()*0.4;g.lineWidth=0.8+R()*1.3;g.beginPath();g.moveTo(x,y);g.lineTo(x+len,y+(R()-.5)*2);g.stroke();}
 g.globalAlpha=1;g.filter='blur(16px)';g.fillStyle='#1c1916';g.fillRect(64,46,W-128,H-92);g.filter='none';
 const im=g.getImageData(0,0,W,H),d=im.data; for(let i=0;i<d.length;i+=4){const n=(R()-0.5)*3;d[i]+=n;d[i+1]+=n;d[i+2]+=n}
 g.putImageData(im,0,0);return cv.toDataURL('image/png').split(',')[1]})()`);
writeFileSync(OUT, Buffer.from(data, 'base64')); console.log(OUT); c.close();
