const colors=['#03695f','#c04520'];
export function timeline(data,groupNames){
 const ticks=[0,25,50,75,100];
 const x=i=>58+i*49,y=v=>260-2.25*v;
 let svg=ticks.map(v=>`<path d="M58 ${y(v)}H744" stroke="#d1d9d4" stroke-dasharray="4 5"/><text x="5" y="${y(v)+5}">${v}%</text>`).join('');
 for(let i=0;i<15;i+=2)svg+=`<text x="${x(i)}" y="291" text-anchor="middle">${2010+i}</text>`;
 for(const [j,values] of data.entries()){
  let prev=null;
  for(const [i,v] of values.entries()){
   if(v===null){prev=null;continue}
   if(prev!==null)svg+=`<path d="M${x(i-1)} ${y(prev)} L${x(i)} ${y(v)}" stroke="${colors[j]}" stroke-width="3.5" fill="none"/>`;
   const tip=groupNames[j]+' · '+(2010+i)+' · '+v.toFixed(2)+'%';
   svg+=`<circle cx="${x(i)}" cy="${y(v)}" r="4.7" fill="${colors[j]}" stroke="white" stroke-width="1.5"><title>${tip}</title></circle>`;
   prev=v;
  }
 }
 return svg;
}
