(() => {
  "use strict";
  const $=id=>document.getElementById(id), api=document.body.dataset.api.replace(/\/$/,"");
  let token="", offset=0, total=0, generation=0, busy=false, expiry;
  const status=s=>{$("status").textContent=s;};
  const add=(p,tag,t,cls)=>{const el=document.createElement(tag);el.textContent=t;if(cls)el.className=cls;p.append(el);return el;};
  let users=[],start=0,dirVersion=0;
  const directoryStatus=t=>{$("directory-status").textContent=t;};
  function hideUsers(){
    dirVersion++;users=[];start=0;
    $("directory-view").hidden=true;$("directory-rows").replaceChildren();
    $("directory-query").value=$("directory-filter").value="";
    directoryStatus("");
  }
  function showUsers(){
    const q=$("directory-query").value.trim().toLowerCase(), filter=$("directory-filter").value;
    const rows=users.filter(r=>(!filter||r.status===filter)&&(!q||(r.email+" "+r.name).toLowerCase().includes(q)));
    const body=$("directory-rows");body.replaceChildren();
    for(const user of rows.slice(start,start+50)){
      const tr=add(body,"tr","");
      for(const k of ["name","email","account","registered","last_active","coding","theory","status","requested","confirmed"]){
        const v=user[k];
        add(tr,"td",typeof v==="string"&&["registered","last_active","requested","confirmed"].includes(k)?v.slice(0,16).replace("T"," ")||"—":String(v===""?"—":v));
      }
      const td=add(tr,"td",user.link?"":user.source||"—");
      if(user.link){
        const copy=add(td,"button","Copy confirmation link");
        copy.onclick=async()=>{try{await navigator.clipboard.writeText(user.link);copy.textContent="Copied";}catch{td.textContent=user.link;}};
      }
    }
    $("directory-page").textContent=(rows.length?start+1:0)+"–"+Math.min(start+50,rows.length)+" of "+rows.length;
    $("directory-prev").disabled=!start;$("directory-next").disabled=start+50>=rows.length;
  }
  $("directory-load").onclick=async()=>{
    if(!token)return;
    hideUsers();const version=dirVersion;
    directoryStatus("Loading accounts…");
    try{
      const data=await(await call("/admin/directory")).json();
      if(!token||version!==dirVersion)return;
      users=data.users;$("directory-view").hidden=false;showUsers();
      directoryStatus(users.length+" accounts · "+users.filter(u=>u.status==="Subscribed").length+" confirmed subscribers");
    }catch(e){if(version===dirVersion)directoryStatus(e.message);else if(!token)status(e.message);}
  };
  $("directory-query").oninput=$("directory-filter").onchange=()=>{start=0;showUsers();};
  $("directory-prev").onclick=()=>{start=Math.max(0,start-50);showUsers();};
  $("directory-next").onclick=()=>{start+=50;showUsers();};
  $("directory-hide").onclick=hideUsers;
  $("directory-csv").onclick=async()=>{
    if(!token)return;
    const current=token;
    try{
      const blob=await(await call("/admin/reminders.csv")).blob();
      if(token!==current)return;
      const url=URL.createObjectURL(blob),a=document.createElement("a");
      a.href=url;a.download="confirmed-subscribers.csv";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
    }catch(e){if(token)directoryStatus(e.message);else status(e.message);}
  };
  function clear(){
    hideUsers();
    token="";generation++;clearTimeout(expiry);offset=0;total=0;
    $("dashboard").hidden=true;$("login-panel").hidden=false;$("logout").hidden=true;
    for(const id of ["metrics","ratings","daily","companies","domains","durations","feedback","website-metrics","website-daily","website-sections","website-pages"])$(id).replaceChildren();
    $("password").value="";$("website-coverage").textContent="Loading website statistics…";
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
  function renderWebsite(data){
    const metrics=$("website-metrics");metrics.replaceChildren();
    const values=[["Unique visitors (browsers)",data.visitors],["Returning visitors",data.returning],["First seen in period",data.first_seen],["Repeated visits in period",data.repeat_period],["Visits / sessions",data.visits],["Total page views",data.views],["Unique visitors today",data.today_visitors],["Page views today",data.today_views],["Pages per visit",data.visits?(data.views/data.visits).toFixed(1):"—"]];
    for(const [label,value] of values){const box=add(metrics,"div","","metric");add(box,"small",label);add(box,"strong",String(value));}
    $("website-coverage").textContent="Tracking since "+new Date(data.tracking_since*1000).toLocaleString()+". Consenting browsers only, retained for 90 days. A new visit begins after 30 minutes without a page view. Returning means more than one recorded visit in retained history; first seen means first recorded in the selected period (these can overlap). Not exact people counts. Dates use UTC.";
    bars("website-daily",data.daily.slice(-30).map(x=>({name:x.day,count:x.visitors})));
    bars("website-sections",data.sections.map(x=>({name:x.name,count:x.views})));
    const body=$("website-pages");body.replaceChildren();
    if(!data.pages.length){const tr=add(body,"tr","");const td=add(tr,"td","No consented page views recorded for this period.");td.colSpan=3;}
    for(const p of data.pages){const tr=add(body,"tr","");const cell=add(tr,"td","");const link=add(cell,"a",p.path);link.href=new URL(p.path,location.origin).href;link.target="_blank";link.rel="noopener noreferrer";add(tr,"td",String(p.views));add(tr,"td",String(p.visitors));}
  }
  async function load(){
    if(!token)return;const current=++generation;
    status("Loading private analytics…");
    try{
      const data=await(await call("/admin/dashboard?"+params())).json();if(current!==generation||!token)return;render(data);
      try{const site=await(await call("/admin/website?days="+encodeURIComponent($("days").value))).json();if(current!==generation||!token)return;renderWebsite(site);}
      catch(e){if(current!==generation||!token)return;for(const id of ["website-metrics","website-daily","website-sections","website-pages"])$(id).replaceChildren();$("website-coverage").textContent="Website analytics unavailable: "+e.message;}
      status("Updated "+new Date().toLocaleTimeString());
    }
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