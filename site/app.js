"use strict";
const datasets = ["descriptive_statistics","pearson_correlation","validity_diagnostics","vif","mediation_ols"];
const select = id => document.getElementById(id);
function node(tag,text,cls){
  const el=document.createElement(tag);
  if(text!==undefined) el.textContent=text;
  if(cls) el.className=cls;
  return el;
}
function table(id,rows){
  const wrap=node("div",undefined,"table-scroll"), t=node("table"), head=node("thead"), tr=node("tr");
  const keys=Object.keys(rows[0]);
  for(const k of keys){const th=node("th",k.replaceAll("_"," "));th.scope="col";tr.append(th);}
  head.append(tr);t.append(head);
  const body=node("tbody");
  for(const row of rows){const r=node("tr");for(const k of keys){r.append(node("td",row[k]));}body.append(r);}
  t.append(body);wrap.append(t);select(id).replaceChildren(wrap);
}
function bars(id,rows,label,key,max,warning=false){
  const target=select(id);target.replaceChildren();
  for(const r of rows){
    const value=Number(r[key]);if(!Number.isFinite(value)) throw Error("Invalid aggregate number");
    const line=node("div",undefined,"bar-row"+(warning?" warning":"")), track=node("div",undefined,"track"), fill=node("div",undefined,"bar");
    fill.style.width=Math.max(0,Math.min(100,value/max*100))+"%";track.append(fill);track.setAttribute("aria-hidden","true");
    line.append(node("span",r[label]),track,node("span",value.toFixed(3)));target.append(line);
  }
}
async function init(){
  const response=await fetch("aggregate.json");
  if(!response.ok) throw Error("Aggregate data could not be loaded");
  const data=await response.json();
  if (data.provenance !== "fictional-seeded-fixture; no empirical data") throw Error("Unexpected data source");
  for(const k of datasets){if(!Array.isArray(data[k])||!data[k].length)throw Error("Missing aggregate dataset");}
  const descriptive=data.descriptive_statistics;
  table("construct-table",descriptive);table("correlation-table",data.pearson_correlation);
  table("htmt-table",data.validity_diagnostics);table("vif-table",data.vif);table("mediation-table",data.mediation_ols);
  bars("htmt-chart",data.validity_diagnostics,"pair","htmt",1.1,true);
  bars("vif-chart",data.vif,"construct","vif",Math.max(2,...data.vif.map(row=>Number(row.vif))),true);
  const limits={mean:5,cronbach_alpha:1,sd:2};
  function choose(metric){
    bars("construct-chart",descriptive,"construct",metric,limits[metric]);
    document.querySelectorAll("[data-metric]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.metric===metric)));
    select("status").textContent="Fictional results loaded. Showing "+metric.replaceAll("_"," ")+".";
  }
  document.querySelectorAll("[data-metric]").forEach(b=>b.addEventListener("click",()=>choose(b.dataset.metric)));
  choose("mean");
}
init().catch(()=>{select("status").textContent="Unable to load fictional results. See the repository’s build instructions.";});
