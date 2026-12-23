#!/usr/bin/env python3
import json, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from specs import APPS
ROOT = pathlib.Path(__file__).resolve().parent.parent
(ROOT/'apps').mkdir(exist_ok=True)

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--ink);line-height:1.5}
:root{--bg:#f6f7f9;--card:#fff;--ink:#17202b;--mut:#5a6a7a;--line:#d9e0e8;--acc:hsl(var(--h) 65% 38%);--acc2:hsl(calc(var(--h) + 45) 70% 45%)}
@media(prefers-color-scheme:dark){:root{--bg:#10151c;--card:#1a222d;--ink:#eef3f8;--mut:#a8b7c6;--line:#2c3947;--acc:hsl(var(--h) 70% 62%)}}
a{color:var(--acc)}:focus-visible{outline:3px solid var(--acc2);outline-offset:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--card);padding:.5rem;z-index:9}
header{background:linear-gradient(135deg,hsl(var(--h) 65% 34%),hsl(calc(var(--h) + 45) 65% 30%));color:#fff;padding:1.4rem 1rem}
.wrap{max-width:1060px;margin:auto;padding:0 1rem}header .wrap{display:flex;gap:1rem;align-items:center}
.badge{font-size:2rem;width:3.6rem;height:3.6rem;display:grid;place-items:center;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.45);border-radius:1rem;flex:none}
h1{margin:.1rem 0;font-size:clamp(1.5rem,4vw,2.3rem)}.tag{opacity:.93;margin:.2rem 0}.cat{text-transform:uppercase;letter-spacing:.12em;font-size:.75rem;font-weight:700;opacity:.85}
main{padding:1.2rem 0 2.5rem}.grid{display:grid;grid-template-columns:1fr 1fr;gap:1rem}@media(max-width:760px){.grid{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:1rem;padding:1rem;box-shadow:0 2px 10px rgba(0,0,0,.05)}
label{display:block;font-weight:600;margin:.7rem 0 .25rem}input,select,textarea{width:100%;padding:.6rem;border:1px solid var(--line);border-radius:.55rem;background:var(--bg);color:var(--ink);font:inherit}
.row{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1rem}button,.btn{background:var(--acc);color:#fff;border:0;border-radius:.6rem;padding:.6rem .95rem;font:inherit;font-weight:650;cursor:pointer;text-decoration:none;display:inline-block}
button.secondary{background:transparent;color:var(--acc);border:2px solid var(--acc)}button.danger{background:transparent;color:#c0392b;border:2px solid #c0392b}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:.6rem;margin:.8rem 0}
.metric{background:var(--bg);border:1px solid var(--line);border-radius:.8rem;padding:.7rem}.metric b{display:block;font-size:1.35rem;color:var(--acc)}.metric span{color:var(--mut);font-size:.82rem}
.verdict{border-left:5px solid var(--acc2);background:var(--bg);padding:.8rem;border-radius:.5rem}
.bar-row{display:grid;grid-template-columns:130px 1fr 70px;gap:.5rem;align-items:center;font-size:.85rem;margin:.3rem 0}
.bar{height:14px;background:var(--line);border-radius:7px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--acc),var(--acc2))}
ul.records{list-style:none;padding:0}ul.records li{border:1px solid var(--line);border-radius:.7rem;padding:.6rem;margin:.5rem 0;display:flex;justify-content:space-between;gap:.6rem;flex-wrap:wrap}
.note{color:var(--mut);font-size:.92rem}footer{color:var(--mut);padding:1.5rem 0;font-size:.9rem}
@media print{header{background:#fff;color:#000}.row,button{display:none}}
"""

JS_COMMON = """
const $=s=>document.querySelector(s);
function readInputs(){const x={};document.querySelectorAll('[data-field]').forEach(el=>{x[el.dataset.field]=el.type==='number'?parseFloat(el.value)||0:el.value});return x}
function setInputs(x){document.querySelectorAll('[data-field]').forEach(el=>{if(x[el.dataset.field]!==undefined)el.value=x[el.dataset.field]})}
let records=[];try{records=JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){records=[]}
function save(){try{localStorage.setItem(KEY,JSON.stringify(records))}catch(e){}}
function label(k){return k.replace(/([A-Z])/g,' $1').replace(/^./,c=>c.toUpperCase())}
function renderResult(r){const nums=Object.entries(r).filter(([,v])=>typeof v==='number');const max=Math.max(1,...nums.map(([,v])=>Math.abs(v)));
$('#metrics').innerHTML=Object.entries(r).filter(([k])=>k!=='verdict').map(([k,v])=>'<div class="metric"><b>'+v+'</b><span>'+label(k)+'</span></div>').join('');
$('#chart').innerHTML=nums.slice(0,6).map(([k,v])=>'<div class="bar-row"><span>'+label(k)+'</span><div class="bar"><i style="width:'+Math.min(100,100*Math.abs(v)/max)+'%"></i></div><span>'+v+'</span></div>').join('');
$('#verdict').textContent=r.verdict||''}
function renderRecords(){$('#count').textContent=records.length;$('#records').innerHTML=records.map((rec,i)=>'<li><span><strong>'+rec.date+'</strong> — '+(rec.result.verdict||'').slice(0,110)+'</span><button class="secondary" data-load="'+i+'">Load</button><button class="danger" data-del="'+i+'">Delete</button></li>').join('')||'<li>No saved records yet. Compute, then “Save record”.</li>';
document.querySelectorAll('[data-load]').forEach(b=>b.onclick=()=>{setInputs(records[+b.dataset.load].input);run()});
document.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{records.splice(+b.dataset.del,1);save();renderRecords()})}
function run(){const r=compute(readInputs());renderResult(r);return r}
$('#compute').onclick=run;
document.querySelectorAll('[data-field]').forEach(el=>el.addEventListener('input',run));
$('#save').onclick=()=>{const input=readInputs();records.unshift({date:new Date().toISOString().slice(0,10),input,result:compute(input)});save();renderRecords()};
$('#sample').onclick=()=>{setInputs(SAMPLE);run()};
$('#clear').onclick=()=>{if(confirm('Delete all saved records for this app?')){records=[];save();renderRecords()}};
$('#export').onclick=()=>{const blob=new Blob([JSON.stringify({app:KEY,records},null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=KEY+'.json';a.click();URL.revokeObjectURL(a.href)};
$('#importFile').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{try{const d=JSON.parse(t);const arr=Array.isArray(d)?d:d.records;if(!Array.isArray(arr))throw 0;records=arr.filter(r=>r&&r.input&&r.result);save();renderRecords();alert('Imported '+records.length+' records.')}catch(err){alert('Invalid import file.')}})});
run();renderRecords();
"""

def field_html(f):
    k,label,typ,default,extra=f
    if typ=='select':
        opts=''.join(f'<option value="{html.escape(o)}"{" selected" if o==default else ""}>{html.escape(o)}</option>' for o in extra)
        return f'<label for="f-{k}">{html.escape(label)}</label><select id="f-{k}" data-field="{k}">{opts}</select>'
    if typ=='text':
        return f'<label for="f-{k}">{html.escape(label)}</label><input id="f-{k}" data-field="{k}" type="text" value="{html.escape(str(default),quote=True)}">'
    return f'<label for="f-{k}">{html.escape(label)}</label><input id="f-{k}" data-field="{k}" type="number" step="{extra}" value="{default}">'

manifest=[]
for i,(slug,name,cat,icon,hue,tag,fields,engine,tests,note) in enumerate(APPS,1):
    fname=f"{i:02d}-{slug}.html"
    sample={f[0]:f[3] for f in fields}
    fields_html='\n'.join(field_html(f) for f in fields)
    doc=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(name)} — free offline app</title><meta name="description" content="{html.escape(tag)}">
<style>:root{{--h:{hue}}}{CSS}</style></head><body>
<a class="skip" href="#main">Skip to main content</a>
<header><div class="wrap"><div class="badge" aria-hidden="true">{html.escape(icon)}</div><div>
<div class="cat">{html.escape(cat)} · Wave 3 · Free · Offline · MIT</div><h1>{html.escape(name)}</h1><p class="tag">{html.escape(tag)}</p></div></div></header>
<main id="main" class="wrap"><div class="grid">
<section class="card" aria-labelledby="in-h"><h2 id="in-h">Your inputs</h2>{fields_html}
<div class="row"><button id="compute" type="button">Compute</button><button id="sample" class="secondary" type="button">Load sample</button><button id="save" class="secondary" type="button">Save record</button></div>
<p class="note">Everything runs locally in this file. Nothing is sent anywhere. Records live in your browser localStorage.</p></section>
<section class="card" aria-labelledby="out-h"><h2 id="out-h">Result</h2>
<div id="metrics" class="metrics" aria-live="polite"></div><div id="chart" aria-hidden="true"></div>
<p id="verdict" class="verdict" aria-live="polite"></p>
<h3>Method &amp; limits</h3><p class="note">{html.escape(note)}</p></section>
</div>
<section class="card" style="margin-top:1rem" aria-labelledby="rec-h"><h2 id="rec-h">Saved records (<span id="count">0</span>)</h2>
<ul id="records" class="records"></ul>
<div class="row"><button id="export" class="secondary" type="button">Export JSON</button>
<label class="btn secondary" for="importFile" style="margin:0">Import JSON</label><input id="importFile" type="file" accept="application/json" class="skip">
<button id="clear" class="danger" type="button">Delete all records</button>
<a class="btn secondary" href="../index.html">← All Wave 3 apps</a></div></section>
</main><footer class="wrap">Original free software under the MIT licence. No account, no ads, no tracking, works from file:// offline.</footer>
<script>
const KEY='wave3-{slug}';const SAMPLE={json.dumps(sample)};
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));const r0=v=>Math.round(v);const r1=v=>Math.round(v*10)/10;const r2=v=>Math.round(v*100)/100;
/*ENGINE_START*/
function compute(x){{{engine}}}
/*ENGINE_END*/
{JS_COMMON}
</script></body></html>"""
    (ROOT/'apps'/fname).write_text(doc,encoding='utf-8')
    manifest.append({"n":i,"id":slug,"name":name,"category":cat,"tagline":tag,"file":f"apps/{fname}",
      "icon":icon,"hue":hue,"bytes":len(doc.encode()),"tests":[{"input":t[0],"key":t[1],"expected":t[2]} for t in tests],
      "note":note,"storageKey":f"wave3-{slug}"})

(ROOT/'manifest.json').write_text(json.dumps({"family":"Wave 3 — Society, Mobility & Home","licence":"MIT","count":len(manifest),"offline":True,"apps":manifest},indent=2,ensure_ascii=False),encoding='utf-8')

cards='\n'.join(f'<article class="card" data-search="{html.escape((m["name"]+" "+m["category"]+" "+m["tagline"]).lower())}"><div class="badge" style="background:hsl({m["hue"]} 65% 38%);color:#fff" aria-hidden="true">{html.escape(m["icon"])}</div><p class="cat" style="color:var(--mut)">{html.escape(m["category"])}</p><h2><a href="{m["file"]}">{m["n"]:02d}. {html.escape(m["name"])}</a></h2><p>{html.escape(m["tagline"])}</p></article>' for m in manifest)
index=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wave 3 — Society, Mobility &amp; Home (40 free offline apps)</title><style>:root{{--h:190}}{CSS}
.grid{{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}}.badge{{width:3rem;height:3rem;font-size:1.5rem}}</style></head><body>
<a class="skip" href="#main">Skip to apps</a>
<header><div class="wrap"><div class="badge" aria-hidden="true">◍</div><div><div class="cat">Free · Offline · MIT · No account</div>
<h1>Wave 3 — Society, Mobility &amp; Home</h1><p class="tag">40 autonomous HTML apps: rights &amp; environment, mobility &amp; travel, home &amp; family. Open any file, even from file:// with no connection.</p></div></div></header>
<main id="main" class="wrap"><label for="q">Search the catalogue</label>
<input id="q" type="search" placeholder="Try: flood, train, warranty, solar, vote…" autocomplete="off">
<p id="shown" aria-live="polite"></p><div class="grid" id="cards">{cards}</div></main>
<footer class="wrap">MIT licence. Educational simulations where stated — not legal or medical advice. Data stays in your browser; every app exports/imports JSON.</footer>
<script>const q=document.querySelector('#q'),cards=[...document.querySelectorAll('#cards .card')],shown=document.querySelector('#shown');
function f(){{const s=q.value.toLowerCase().trim();let n=0;cards.forEach(c=>{{const ok=!s||c.dataset.search.includes(s);c.style.display=ok?'':'none';if(ok)n++}});shown.textContent=n+' of 40 apps shown'}}q.addEventListener('input',f);f();</script>
</body></html>"""
(ROOT/'index.html').write_text(index,encoding='utf-8')
print('built',len(manifest),'apps')
