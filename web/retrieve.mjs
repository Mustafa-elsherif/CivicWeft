export function lookup(db,country,metric,year){
 const {catalog:c,facts}=db;
 if(!Object.hasOwn(c.countries,country)||!Object.hasOwn(c.indicators,metric)||
    !Number.isInteger(year)||year<c.years[0]||year>c.years[1])throw Error('Invalid key');
 return {country,metric,year,value:facts[metric].series[country][year-c.years[0]],
   id:[country,metric,year].join(':'),
   url:'https://data.worldbank.org/indicator/'+c.indicators[metric].id+'?locations='+c.iso2[country]};
}
export function retrieve(db,countries,metric,years){
 if(countries.length*years.length>2||!countries.length||countries.length>2)return {status:'abstain'};
 if(!years.length){
  for(let y=db.catalog.years[1];y>=db.catalog.years[0];y--){
   if(countries.every(c=>lookup(db,c,metric,y).value!==null)){years=[y];break}
  }
  if(!years.length)return {status:'abstain'};
 }
 const evidence=countries.flatMap(c=>years.map(y=>lookup(db,c,metric,y)));
 const missing=evidence.some(r=>r.value===null);
 const delta=!missing&&evidence.length===2?evidence[1].value-evidence[0].value:null;
 return {status:missing?'missing':'observed',evidence,delta};
}
