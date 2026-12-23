import {copy,samples} from './copy.mjs';
import {ask} from './query.mjs';
import {retrieve} from './retrieve.mjs';
import {timeline} from './chart.mjs';
const $=id=>document.getElementById(id);
const keys=['catalog','facts','router','policy','runs'];
const db=Object.fromEntries(await Promise.all(keys.map(async key=>[key,await fetch(key+'.json').then(r=>r.json())])));
let ar=true,last;
const tr=(a,b)=>ar?a:b;
const country=code=>db.catalog.countries[code][ar?1:0];
const indicator=m=>db.catalog.indicators[m][ar?'ar':'en'];
const percent=x=>x===null?'—':x.toFixed(2)+'%';
function add(el,tag,text){
 const node=document.createElement(tag);node.textContent=text;el.append(node);return node;
}
function show(r){
 last=r;
 for(const id of ['stats','citations','legend','grid'])$(id).replaceChildren();
 $('plot').hidden=r.status==='abstain';
 if(r.status==='abstain'){
  $('topic').textContent=tr('لا توجد إجابة موثوقة','No supported answer');
  add($('stats'),'p',tr('اختر مؤشرًا واحدًا ودولة وسنة بين 2010 و2024.','Choose a single indicator, country and year between 2010 and 2024.'));
  return;
 }
 const m=r.evidence[0].metric,meta=db.catalog.indicators[m];
 $('topic').textContent=indicator(m);
 function stat(name,val){
  const card=add($('stats'),'div','');add(card,'small',name);add(card,'b',val);
 }
 for(const item of r.evidence){
  stat(country(item.country)+' · '+item.year,item.value===null?tr('غير متاح','Missing'):percent(item.value));
  const a=add($('citations'),'a',item.id);a.href=item.url;a.dir='ltr';a.target='_blank';a.rel='noopener noreferrer';
  add($('citations'),'small',meta.provider+' · '+db.facts[m].provenance.updated);
 }
 if(r.delta!=null)stat(tr('الفرق بالنقاط المئوية','Percentage points'),(r.delta>0?'+':'')+r.delta.toFixed(2));
 const places=[...new Set(r.evidence.map(d=>d.country))];
 const series=places.map(c=>db.facts[m].series[c]);
 $('chart').innerHTML=timeline(series,places);
 $('chart').setAttribute('aria-label',indicator(m)+' · '+places.map(country).join(', '));
 places.forEach(c=>add($('legend'),'span','● '+country(c)));
 const header=add($('grid'),'tr','');
 for(const title of [tr('السنة','Year'),...places.map(country)])add(header,'th',title);
 for(let i=0;i<15;i++){
  const row=add($('grid'),'tr','');
  add(row,'th',2010+i);
  series.forEach(s=>add(row,'td',percent(s[i])));
 }
}
function search(){show(ask(db,$('q').value))}
$('q').value=samples[1][0];
document.querySelector('form').onsubmit=e=>{e.preventDefault();search()};
function localize(){
 document.documentElement.lang=ar?'ar':'en';document.documentElement.dir=ar?'rtl':'ltr';
 for(const [id,pair] of Object.entries(copy))$(id).textContent=tr(...pair);
 $('q').setAttribute('aria-label',tr('السؤال','Question'));
 $('suggestions').replaceChildren();
 for(const pair of samples){
  const q=tr(...pair);
  add($('suggestions'),'button',q).onclick=()=>{$('q').value=q;search()};
 }
 if(last)show(last);else search();
}
$('lang').onclick=()=>{ar=!ar;localize();setupFilters();setupRuns()};
localize();

function setupFilters(){
 const values={metric:'internet',first:'EGY',second:'JOR',year:'2024'};
 for(const id of Object.keys(values))if($(id))values[id]=$(id).value;
 $('controls').replaceChildren();
 function field(id,label,options){
  const group=add($('controls'),'label',label);
  const select=add(group,'select','');select.id=id;
  options.forEach(([key,text])=>select.add(new Option(text,key)));
  select.value=values[id];
 }
 const options=Object.keys(db.catalog.countries).map(code=>[code,country(code)]);
 field('metric',tr('المؤشر','Indicator'),Object.keys(db.catalog.indicators).map(k=>[k,indicator(k)]));
 field('first',tr('الدولة الأولى','First country'),options);
 field('second',tr('الدولة الثانية','Second country'),[['',tr('بدون مقارنة','Single country')],...options]);
 field('year',tr('السنة','Year'),[['latest',tr('آخر سنة مشتركة','Latest common year')],...Array.from({length:15},(_,i)=>[2024-i,2024-i])]);
}
$('compare').onclick=()=>{
 const countries=[...new Set([$('first').value,$('second').value].filter(Boolean))];
 const yr=$('year').value;
 const m=$('metric').value;
 $('q').value=[indicator(m),...countries.map(country),yr==='latest'?tr('أحدث','latest'):yr].join(' ');
 show(retrieve(db,countries,m,yr==='latest'?[]:[+yr]));
 $('topic').scrollIntoView({block:'center'});
};
setupFilters();

function displayRun(){
 const c=db.runs.cases[+$('cases').value];
 $('text').textContent=c.result.text||tr('امتنع النظام عن توليد ملخص.','Generation skipped.');
 $('latency').textContent=c.result.mode+' · '+c.ms+' ms · '+db.runs.model;
 const trace=$('trace');trace.replaceChildren();
 c.report.evidence.forEach((e,i)=>{
  const a=add(trace,'a','['+(i+1)+'] '+e.id);a.href=e.url;a.dir='ltr';a.target='_blank';a.rel='noopener noreferrer';
 });
}
function setupRuns(){
 $('cases').replaceChildren();
 db.runs.cases.forEach((c,i)=>$('cases').add(new Option(c.question,i)));
 $('cases').value=ar?'1':'0';
 $('cases').setAttribute('aria-label',tr('تشغيل مسجّل','Recorded example'));
 displayRun();
}
$('cases').onchange=displayRun;
setupRuns();
