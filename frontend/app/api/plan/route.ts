import {NextResponse} from 'next/server';
import {callFoodTool} from '../../../../backend/swiggy-mcp';
export const runtime='nodejs';
export async function POST(req:Request){
 try{
  const body=await req.json();
  const n=Math.max(1,Number(body?.diet?.total)||60),veg=Math.max(0,Number(body?.diet?.veg)||0),nonveg=Math.max(0,Number(body?.diet?.nonveg)||0),jain=Math.max(0,Number(body?.diet?.jain)||0),budget=Math.max(0,Number(body?.budget)||n*150);
  if(veg+nonveg+jain < n) return NextResponse.json({mode:'SIMULATED',bundles:[],warning:'Some attendees have missing or other dietary categories. Resolve before meal assignment.'});
  if(process.env.SWIGGY_ACCESS_TOKEN){
   try { const live=await callFoodTool('search_restaurants',{query:'thali'}); return NextResponse.json({mode:'LIVE MCP DATA',discovery:live.data,bundles:[],note:'Restaurant discovery only. No prices, capacity or suitable 60-meal bundles have been validated; sample recommendations are deliberately withheld.'}); }
   catch(e){ return NextResponse.json({mode:'SIMULATED',warning:e instanceof Error?e.message:'MCP request failed',bundles:[]}); }
  }
  const priceSets=[{restaurant:'Campus Tiffin Co. · illustrative',name:['Veg meal box','Chicken meal box','Jain meal box'],rates:[112,135,128],eta:45},{restaurant:'The Bento Project · illustrative',name:['Paneer rice bowl','Chicken rice bowl','Jain dal-rice bowl'],rates:[125,145,138],eta:50},{restaurant:'Green Leaf Kitchen · illustrative',name:['Veg thali','Egg curry meal','Jain mini thali'],rates:[118,142,140],eta:55}];
  const bundles=priceSets.map((p,i)=>{const items=[{name:p.name[0],quantity:veg,unitPrice:p.rates[0],diet:'Vegetarian'},{name:p.name[1],quantity:nonveg,unitPrice:p.rates[1],diet:'Non-vegetarian'},{name:p.name[2],quantity:jain,unitPrice:p.rates[2],diet:'Jain'}].filter(x=>x.quantity>0);const total=items.reduce((a,x)=>a+x.quantity*x.unitPrice,0);return{id:`demo-${i+1}`,restaurant:p.restaurant,items,total,eta:p.eta,capacity:n+20,coverage:`${veg+nonveg+jain} / ${n} preferences mapped`,remaining:budget-total,costPerHead:total/n,source:'SIMULATED DATA'};}).filter(x=>x.total<=budget);
  return NextResponse.json({mode:'SIMULATED',bundles,warning:bundles.length?'Prices, availability and capacity are illustrative.':'No demo bundle fits the stated budget.'});
 }catch(e){return NextResponse.json({error:e instanceof Error?e.message:'Invalid request'}, {status:400})}
}
