// Dark crayon-filled backdrop, drawn on a canvas in headless Chrome. usage: node crayon.mjs <out.png> <w> <h> [seed]
import { launch } from './cdp.mjs';
import { writeFileSync } from 'node:fs';
const [OUT, W, H, SEED] = [process.argv[2], +process.argv[3], +process.argv[4], +(process.argv[5] || 7)];
const c = await launch({ width: 800, height: 600, port: 9391 });
await c.send('Page.enable'); await c.send('Runtime.enable');
const data = await c.ev(`(()=>{let s=${SEED};const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
 const cv=document.createElement('canvas');cv.width=${W};cv.height=${H};const g=cv.getContext('2d');
 g.fillStyle='#1d1a17';g.fillRect(0,0,${W},${H});
 // crayon strokes: long slightly curved diagonal passes, several tones, low alpha, like a filled-in area
 const tones=['#302b26','#26221e','#151210','#3a332c','#221e1b'];
 for(let pass=0;pass<4;pass++){const ang=(pass%2?-1:1)*(0.55+R()*0.25);
  for(let i=0;i<${Math.round(W * H / 260)};i++){const x=R()*${W}*1.2-${W}*0.1,y=R()*${H}*1.2-${H}*0.1,l=18+R()*60;
   g.strokeStyle=tones[(R()*tones.length)|0];g.globalAlpha=0.14+R()*0.30;g.lineWidth=0.8+R()*2.2;g.lineCap='round';
   g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(ang)*l*0.5+(R()-0.5)*4,y+Math.sin(ang)*l*0.5+(R()-0.5)*4,x+Math.cos(ang)*l,y+Math.sin(ang)*l);g.stroke();}}
 // waxy grain: tiny specks lighter and darker
 const im=g.getImageData(0,0,${W},${H}),d=im.data;
 for(let i=0;i<d.length;i+=4){const n=(R()-0.5)*14+(R()<0.012?18:0);d[i]=Math.max(0,Math.min(255,d[i]+n));d[i+1]=Math.max(0,Math.min(255,d[i+1]+n*0.95));d[i+2]=Math.max(0,Math.min(255,d[i+2]+n*0.9))}
 g.putImageData(im,0,0);g.globalAlpha=1;return cv.toDataURL('image/png').split(',')[1]})()`);
writeFileSync(OUT, Buffer.from(data, 'base64')); console.log(OUT); c.close();
