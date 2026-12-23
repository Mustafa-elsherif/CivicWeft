const map=Object.fromEntries([...('إأآٱىة٠١٢٣٤٥٦٧٨٩')].map((ch,i)=>[ch,'اااايه0123456789'[i]]));
export function normalize(s){
 return (s.normalize('NFKC').toLowerCase().replace(/[إأآٱىة٠-٩]/gu,c=>map[c])
   .replace(/[\u064b-\u065f\u0670ـ]/gu,'').match(/[a-z0-9\u0621-\u064a]+/gu)||[]).join(' ');
}
export function classify(text,model){
 const counts=new Map();
 for(const w of normalize(text).split(' ')){
  for(const n of [3,4,5])for(let i=0;i<=w.length-n;i++){
   const g=w.slice(i,i+n);
   counts.set(g,(counts.get(g)||0)+1);
  }
 }
 let norm=0;
 const dot=model.bias.map(()=>0);
 for(const [g,count] of counts){
  if(!Object.hasOwn(model.features,g))continue;
  const [idf,...weights]=model.features[g], x=idf*(1+Math.log(count));
  norm+=x*x;
  weights.forEach((w,i)=>dot[i]+=w*x);
 }
 const e=dot.map((x,i)=>Math.exp(x/(Math.sqrt(norm)||1)+model.bias[i]));
 const k=e.indexOf(Math.max(...e));
 return {topic:model.classes[k],score:e[k]/e.reduce((a,b)=>a+b,0)};
}
