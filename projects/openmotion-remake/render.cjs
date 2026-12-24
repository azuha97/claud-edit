// node render.cjs            -> semua frame ke .work/f
// node render.cjs 1.2 5 ...  -> gambar semakan pada saat itu ke .work/chk
const{chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'application/octet-stream'});r.end(b)})}).listen(0);
const url=`http://127.0.0.1:${srv.address().port}/index.html`,b=await chromium.launch(),a=process.argv.slice(2).map(Number),N=await(async()=>{global.window={};eval(fs.readFileSync(__dirname+'/.work/data.js','utf8'));return Math.floor(window.D.dur*30)})();
const list=a.length?a.map(x=>Math.round(x*30)):[...Array(N).keys()],dir=__dirname+(a.length?'/.work/chk':'/.work/f');fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});let k=0;
await Promise.all([...Array(a.length?1:4)].map(async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(url);await p.evaluate(()=>init());while(k<list.length){const n=k++,f=list[n];const s=await p.evaluate(async f=>{await frame(f);return C.canvas.toDataURL('image/jpeg',.94)},f);fs.writeFileSync(`${dir}/${String(a.length?n:f).padStart(5,'0')}.jpg`,Buffer.from(s.split(',')[1],'base64'))}}));
await b.close();srv.close()})();
