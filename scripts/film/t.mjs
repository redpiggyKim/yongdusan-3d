import {chromium} from 'playwright-core';import http from 'http';import fs from 'fs';
const W=process.env.SITE||'./www',NM='./node_modules/';const srv=http.createServer((q,r)=>{const p=W+decodeURI(q.url.split(/[?#]/)[0]).replace(/\/$/,'/index.html');if(!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':p.endsWith('html')?'text/html':p.endsWith('webp')?'image/webp':p.endsWith('json')?'application/json':p.endsWith('js')?'text/javascript':'text/plain'});fs.createReadStream(p).pipe(r)}).listen(0);
await new Promise(r=>srv.on('listening',r));const port=srv.address().port;
export async function open(opt={},path='#render'){const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=6000']});
 const c=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1,...opt});const p=await c.newPage();await p.addInitScript(()=>{let s=7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647});const errs=[];p.on('pageerror',e=>errs.push('E '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,300))});
 await p.route('**/cdn.jsdelivr.net/npm/**',r=>{const m=r.request().url().match(/three@0\.(188|170)\.0\/(.*)$/);r.fulfill({path:NM+`${m[1]==='188'?'three':'three170'}/${m[2]}`,contentType:'text/javascript'})});
 await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
 await p.goto(`http://127.0.0.1:${port}/${path}`);await p.waitForFunction('window.__ready',null,{timeout:400000});return{b,p,errs}}
export const done=()=>srv.close();
