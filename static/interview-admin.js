(() => {
  "use strict";
  const $=id=>document.getElementById(id), api=document.body.dataset.api.replace(/\/$/,"");
  let token="", offset=0, total=0, generation=0, busy=false, expiry;
  const status=s=>{$("status").textContent=s;};
  const add=(p,tag,t,cls)=>{const el=document.createElement(tag);el.textContent=t;if(cls)el.className=cls;p.append(el);return el;};
  function clear(){
    token="";generation++;clearTimeout(expiry);offset=0;total=0;
    $("dashboard").hidden=true;$("login-panel").hidden=false;$("logout").hidden=true;
    for(const id of ["metrics","ratings","daily","companies","domains","durations","feedback"])$(id).replaceChildren();
    $("password").value="";
  }
  async function call(path,opts={}){
    const headers={...opts.headers};
    if(token)headers.Authorization="Bearer "+token;
    const r=await fetch(api+path,{...opts,headers,cache:"no-store",credentials:"omit"});
    if(!r.ok){const j=await r.json().catch(()=>({}));if(r.status===401&&token)clear();throw Error(typeof j.detail==="string"?j.detail:"Admin request failed.");}
    return r;
  }
  function params(){return new URLSearchParams({days:$("days").value,rating:$("rating").value,duration:$("duration").value,offset:String(offset)});}
  function bars(id,rows){
    const el=$(id);el.replaceChildren();if(!rows.length){add(el,"p","No activity recorded in this period.");return;}
    const max=Math.max(1,...rows.map(x=>x.count));
    for(const item of rows){const row=add(el,"div","","bar-row");add(row,"span",item.name);const p=add(row,"progress","");p.max=max;p.value=item.count;p.setAttribute("aria-label",item.name);add(row,"b",String(item.count));}
  }
  function render(data){
    const s=data.stats, metrics=$("metrics");metrics.replaceChildren();
    const values=[["Interviews started",s.started],["Reports completed",s.completed],["Interviews today (UTC)",s.today],["Interview users today",s.active_users_today],["Unique interview users",s.unique_users],["Active sessions",s.active],["Discarded / expired",s.discarded+s.expired],["Interrupted by restart",s.interrupted],["Average feedback rating",s.average_rating===null?"—":s.average_rating.toFixed(2)+" / 5"],["Feedback received",s.feedback_count],["Email accounts registered",s.email_accounts],["AI requests today (all features)",s.ai_calls_today]];
    for(const [label,value] of values){const box=add(metrics,"div","","metric");add(box,"small",label);add(box,"strong",String(value));}
    $("coverage").textContent="Interview activity tracking began "+new Date(s.tracking_since*1000).toLocaleString()+". Earlier submitted feedback is included if retained. Email registrations exclude Google accounts; AI requests are counts, not billing amounts. Periods use UTC.";
    bars("ratings",data.ratings.map(x=>({name:x.rating+" stars",count:x.count})));
    bars("daily",data.daily.slice(-30).map(x=>({name:x.day,count:x.started})));
    bars("companies",data.companies.map(x=>({name:x.name==="all"?"All companies":x.name,count:x.count})));
    bars("domains",data.domains.map(x=>({name:String(x.name).replaceAll("-"," "),count:x.count})));
    bars("durations",data.durations.map(x=>({name:x.name+" min",count:x.count})));
    const body=$("feedback");body.replaceChildren();total=data.total;
    if(!data.items.length){const tr=add(body,"tr","");const td=add(tr,"td","No submitted feedback matches the filters.");td.colSpan=4;}
    for(const item of data.items){const tr=add(body,"tr","");add(tr,"td",new Date(item.submitted*1000).toLocaleString());add(tr,"td",item.duration+" min");add(tr,"td",item.rating+" / 5");add(tr,"td",item.comment||"—");}
    $("page").textContent=total? (offset+1)+"–"+Math.min(offset+50,total)+" of "+total:"0 feedback entries";
    $("prev").disabled=offset===0;$("next").disabled=offset+50>=total;
  }
  async function load(){
    if(!token)return;const current=++generation;
    status("Loading private analytics…");
    try{const data=await(await call("/admin/dashboard?"+params())).json();if(current!==generation||!token)return;render(data);status("Updated "+new Date().toLocaleTimeString());}
    catch(e){if(current===generation||!token)status(e.message);}
  }
  $("login-form").addEventListener("submit",async e=>{
    e.preventDefault();if(busy)return;busy=true;
    const password=$("password").value;$("password").value="";status("Signing in…");
    try{
      if(!api.startsWith("https://"))throw Error("Admin API is not configured.");
      const r=await call("/admin/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({password})});
      const data=await r.json();token=data.token;clearTimeout(expiry);expiry=setTimeout(()=>{clear();status("Session expired. Sign in again.");},data.expires_in*1000);
      $("login-panel").hidden=true;$("dashboard").hidden=false;$("logout").hidden=false;await load();
    }catch(e){status(e.message);}finally{busy=false;}
  });
  $("logout").addEventListener("click",async()=>{try{await call("/admin/logout",{method:"POST"});}catch{}finally{clear();status("Signed out.");}});
  $("refresh").onclick=load;
  for(const id of ["days","rating","duration"])$(id).onchange=()=>{offset=0;load();};
  $("prev").onclick=()=>{offset=Math.max(0,offset-50);load();};
  $("next").onclick=()=>{if(offset+50<total){offset+=50;load();}};
  $("export").onclick=async()=>{try{const blob=await(await call("/admin/feedback.csv?"+params())).blob();const url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="interview-feedback.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}catch(e){status(e.message);}};
  window.addEventListener("pagehide",()=>clear());
})();