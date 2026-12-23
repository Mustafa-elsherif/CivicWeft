import {classify,normalize} from './router.mjs';
import {retrieve} from './retrieve.mjs';
export function ask(db,question){
 const no={status:'abstain',evidence:[]};
 if(!question.trim()||question.length>300)return no;
 const text=normalize(question),words=text.split(' '),hits=[];
 for(const [name,code] of Object.entries(db.policy.aliases)){
  const aliases=/[ء-ي]/.test(name)?[name,'و'+name]:[name];
  for(const alias of aliases){
   const pos=(' '+text+' ').indexOf(' '+alias+' ');
   if(pos>=0)hits.push([pos,code]);
  }
 }
 const places=[...new Set(hits.sort((a,b)=>a[0]-b[0]).map(h=>h[1]))];
 const years=[...new Set(words.filter(w=>/^\d{4}$/.test(w)).map(Number))].sort((a,b)=>a-b);
 if(!places.length||places.length>2||years.some(y=>y<2010||y>2024)||years.length>2)return no;
 if(!years.length&&!words.some(w=>['latest','recent','احدث','اخر'].includes(w)))return no;
 if(words.some(w=>db.policy.unsupported.includes(w)||db.policy.unsupported.includes(w.replace(/^ال/,''))))return no;
 if(places.length===1&&/(?:^| )(and|versus|vs|with|against|بين|مقابل|مع) (?![0-9])\S+/.test(text))return no;
 if(words.some(w=>['city','cities','province','district','rural','urban','villages','محافظه','مدينه','ريف','حضر','قري'].includes(w)))return no;
 const anchors=Object.keys(db.policy.anchors).filter(k=>db.policy.anchors[k].some(w=>words.includes(w)||words.includes('و'+w)));
 const {topic,score}=classify(text,db.router);
 if(score<.47||topic==='other'||anchors.length>1||(anchors.length&&anchors[0]!==topic))return no;
 return {...retrieve(db,places,topic,years),score};
}
