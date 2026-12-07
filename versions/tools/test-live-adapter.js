// Test de live-adapter tegen een nagebootste Supabase (PostgREST) gevuld met de demodata.
const { chromium } = require('playwright'); const http=require('http'), fs=require('fs');
const v=process.argv[2], file=require('path').join(__dirname,'..',v,'index.html');
(async()=>{
  const srv=http.createServer((q,r)=>{ if(q.url.startsWith('/index.html')){r.setHeader('content-type','text/html');r.end(fs.readFileSync(file));} else {r.statusCode=404;r.end();} }).listen(8765);
  const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1440,height:900}}); const p=await ctx.newPage();
  await p.goto('http://localhost:8765/index.html'); await p.waitForSelector('#acties article');
  const demo=await p.evaluate(async()=>{const o={retailers:D.retailers,weekly_stats:D.weekly_stats,scrape_runs:D.scrape_runs.map((r,i)=>({id:i,...r})),art:{},ev:{}};for(const w of D.weeks){o.art[w]=await D.artikelen(w);o.ev[w]=(await D.events(w)).map((e,i)=>({id:i,...e}));}o.weeks=D.weeks;return o;});
  const demoTxt=await p.evaluate(()=>document.getElementById('exec').innerText+document.getElementById('sig-tbl').innerText);
  const errs=[]; p.on('console',m=>{if(['error','warning'].includes(m.type()))errs.push(m.text());}); p.on('pageerror',e=>errs.push(e.message));
  await ctx.route('**/config.js',r=>r.fulfill({contentType:'application/javascript',body:'window.MONITOR_CONFIG={url:"https://test.supabase.co",anonKey:"anon"};'}));
  p.on('requestfailed',r=>console.log('FAILED',r.url(),r.failure()?.errorText)); 
  let calls=0;
  await ctx.route('https://test.supabase.co/**',r=>{calls++;const u=new URL(r.request().url());const t=u.pathname.split('/').pop();const off=+(u.searchParams.get('offset')||0),lim=+(u.searchParams.get('limit')||1000),range=[off,off+lim-1];
    const eq=k=>(u.searchParams.get(k)||'').replace('eq.','');let rows=[];
    if(t==='retailers')rows=demo.retailers.map(x=>x.id==='terstal'?{...x,name:'terStal familiemode'}:x);
    else if(t==='v_weeks')rows=[...demo.weeks].reverse().map(week=>({week}));
    else if(t==='weekly_stats')rows=demo.weekly_stats.map(x=>({...x,price_median:x.price_median==null?null:String(x.price_median)}));
    else if(t==='scrape_runs')rows=demo.scrape_runs;
    else if(t==='v_artikelen_week')rows=demo.art[eq('week')]||[];
    else if(t==='price_events')rows=demo.ev[eq('week')]||[];
    r.fulfill({contentType:'application/json',body:JSON.stringify(rows.slice(range[0],range[1]+1))});});
  await p.evaluate(()=>localStorage.setItem('sb-test-auth-token',JSON.stringify({access_token:'x.y.z',refresh_token:'r',token_type:'bearer',expires_in:36000,expires_at:Math.floor(Date.now()/1000)+36000,user:{id:'u',aud:'authenticated',email:'t@t'}})));
  await p.goto('http://localhost:8765/index.html?data=live'); await p.waitForSelector('#acties article',{timeout:12000}).catch(e=>console.log('TIMEOUT',errs));
  const mode=await p.evaluate(()=>document.getElementById('mode').textContent+' banner-hidden='+document.getElementById('banner').hidden+' bannertxt='+document.getElementById('banner').innerText.slice(0,120));
  const liveTxt=await p.evaluate(()=>document.getElementById('exec').innerText+document.getElementById('sig-tbl').innerText);
  const norm=t=>t.replace(/ · demodata/gi,'');
  console.log(mode,'| rest-calls',calls,'| errors',errs,'| zelfde inhoud als demo:',norm(demoTxt)===norm(liveTxt));
  if(norm(demoTxt)!==norm(liveTxt)){const a=norm(demoTxt),c=norm(liveTxt);let i=0;while(a[i]===c[i])i++;console.log('DIFF@',i,JSON.stringify(a.slice(i-60,i+80)),JSON.stringify(c.slice(i-60,i+80)));}
  // zonder sessie: terugval op demo met melding
  await p.evaluate(()=>localStorage.removeItem('sb-test-auth-token'));
  await p.goto('http://localhost:8765/index.html?data=live'); await p.waitForSelector('#acties article');
  console.log('zonder login:',await p.evaluate(()=>document.getElementById('mode').textContent+' | '+document.getElementById('banner').innerText.slice(0,140)));
  await b.close(); srv.close();
})();
