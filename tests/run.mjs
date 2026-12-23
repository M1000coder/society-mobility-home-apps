import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath} from 'node:url';
const root=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const manifest=JSON.parse(fs.readFileSync(path.join(root,'manifest.json'),'utf8'));
let pass=0,fail=0;const failures=[];
function check(cond,msg){if(cond)pass++;else{fail++;failures.push(msg)}}
check(manifest.count===40,'manifest count 40');
const ids=new Set();
for(const app of manifest.apps){
  check(!ids.has(app.id),'unique id '+app.id);ids.add(app.id);
  const html=fs.readFileSync(path.join(root,app.file),'utf8');
  check(html.length>4000,app.id+' size');
  check(html.includes('name="viewport"'),app.id+' viewport');
  check(html.includes('aria-live'),app.id+' aria-live');
  check(html.includes('Skip to main content'),app.id+' skip link');
  check(html.includes('localStorage'),app.id+' localStorage');
  check(html.includes('Export JSON')&&html.includes('Import JSON'),app.id+' import/export');
  check(!/src="https?:|href="https?:|fetch\(|XMLHttpRequest/.test(html),app.id+' fully offline, no external calls');
  check(!new RegExp(['osc'+'ar','m1000'+'coder'].join('|'),'i').test(html),app.id+' anonymised');
  const m=html.match(/\/\*ENGINE_START\*\/([\s\S]*?)\/\*ENGINE_END\*\//);
  check(!!m,app.id+' engine present'); if(!m)continue;
  const compute=new Function('clamp','r0','r1','r2',m[1]+';return compute;')(
    (v,a,b)=>Math.min(b,Math.max(a,v)),v=>Math.round(v),v=>Math.round(v*10)/10,v=>Math.round(v*100)/100);
  for(const t of app.tests){
    let got; try{got=compute(structuredClone(t.input))[t.key]}catch(e){got='ERR '+e.message}
    const ok=typeof t.expected==='number'?Math.abs(got-t.expected)<=0.02:got===t.expected;
    check(ok,`${app.id} engine ${t.key}: expected ${t.expected}, got ${got}`);
  }
  // default-input smoke: verdict present
  const sample=JSON.parse(html.match(/const SAMPLE=(\{.*?\});/)[1]);
  const r=compute(sample);
  check(typeof r.verdict==='string'&&r.verdict.length>10,app.id+' sample verdict');
  check(Object.values(r).some(v=>typeof v==='number'&&isFinite(v)),app.id+' sample numeric output');
}
const index=fs.readFileSync(path.join(root,'index.html'),'utf8');
check((index.match(/<article/g)||[]).length===40,'index lists 40 apps');
check(index.includes('type="search"'),'index searchable');
console.log(`Wave3 tests: ${pass} passed, ${fail} failed, ${manifest.apps.length} apps`);
if(failures.length){console.log(failures.join('\n'));process.exit(1)}
