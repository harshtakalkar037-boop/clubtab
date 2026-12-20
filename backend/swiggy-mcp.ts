/** Server-only Swiggy Food MCP JSON-RPC adapter.
 * Verified tool names/arguments against Swiggy Builders Food reference docs (20 Dec 2026).
 * OAuth 2.1 + PKCE is required in the official documentation; this prototype does NOT
 * implement credential issuance, refresh persistence, ordering or payment.
 */
const allowed=new Set(['search_restaurants','search_menu','get_restaurant_menu','fetch_food_coupons','get_food_cart']);
export type MCPResult={mode:'LIVE MCP DATA',tool:string,data:unknown};
function parseResult(body:any){
 if(body?.result?.structuredContent)return body.result.structuredContent;
 const contents=body?.result?.content||body?.content||[];
 for(const c of contents){if(c?.text){try{return JSON.parse(c.text)}catch{return {text:c.text}}}}
 return body?.result||body;
}
export async function callFoodTool(tool:string,args:Record<string,unknown>):Promise<MCPResult>{
 if(!allowed.has(tool))throw new Error(`Tool is not enabled in the prototype adapter: ${tool}`);
 const token=process.env.SWIGGY_ACCESS_TOKEN;
 if(!token)throw new Error('SWIGGY_ACCESS_TOKEN is not configured; demo mode is active.');
 const endpoint=process.env.SWIGGY_MCP_URL||'https://mcp.swiggy.com/food';
 const response=await fetch(endpoint,{method:'POST',headers:{Authorization:`Bearer ${token}`,'Content-Type':'application/json',Accept:'application/json, text/event-stream'},body:JSON.stringify({jsonrpc:'2.0',method:'tools/call',params:{name:tool,arguments:args},id:Date.now()}),cache:'no-store'});
 const text=await response.text();if(!response.ok)throw new Error(`Swiggy MCP HTTP ${response.status}: ${text.slice(0,300)}`);
 let parsed:any;try{parsed=JSON.parse(text)}catch{const dataLine=text.split('\n').find(x=>x.startsWith('data:'));if(!dataLine)throw new Error('MCP response was not recognized JSON/SSE.');try{parsed=JSON.parse(dataLine.slice(5).trim())}catch{throw new Error('MCP response data was not valid JSON.')}}
 if(parsed?.error||parsed?.result?.isError)throw new Error(parsed?.error?.message||'Food MCP returned a tool error.');
 return {mode:'LIVE MCP DATA',tool,data:parseResult(parsed)};
}
