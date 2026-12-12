(() => {
  "use strict";
  const api=document.getElementById("accountBtn")?.dataset.api;
  if(!api?.startsWith("https://")||document.body.dataset.preview==="1")return;
  const canonical=document.querySelector('link[rel="canonical"]');
  if(!canonical)return;
  const path=new URL(canonical.href).pathname;
  if(path==="/404.html"||path.startsWith("/admin/"))return;
  const pref="ei-analytics-choice", identity="ei-analytics-visitor", visitKey="ei-analytics-visit";
  const protectedPrivacy=navigator.globalPrivacyControl===true||navigator.doNotTrack==="1"||window.doNotTrack==="1";
  const get=k=>{try{return JSON.parse(localStorage.getItem(k));}catch{return null;}};
  const set=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true;}catch{return false;}};
  const remove=k=>{try{localStorage.removeItem(k);}catch{}};
  const id=()=>Array.from(crypto.getRandomValues(new Uint8Array(16)),v=>v.toString(16).padStart(2,"0")).join("");
  let sent=false;
  function track(){
    if(sent||protectedPrivacy||get(pref)!=="yes")return;
    try{
      const now=Date.now();
      let v=get(identity),s=get(visitKey);
      if(!v||now-v.created>=90*86400000){v={id:id(),created:now};s=null;}
      if(!s||s.visitor!==v.id||now-s.last>=30*60000||now<s.last)s={id:id(),visitor:v.id,last:now};
      s.last=now;
      if(!set(identity,v)||!set(visitKey,s))return;
      sent=true;
      fetch(api.replace(/\/$/,"")+"/analytics/view",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({visitor:v.id,visit:s.id,path}),credentials:"omit",keepalive:true,referrerPolicy:"no-referrer"}).catch(()=>{});
    }catch{}
  }
  function choose(value){
    set(pref,value);
    if(value==="yes")track();else{remove(identity);remove(visitKey);}
    panel.hidden=true;
  }
  const panel=document.createElement("section");
  panel.className="ei-analytics-notice";panel.setAttribute("aria-label","Optional visitor analytics");panel.hidden=true;
  const description=document.createElement("p");description.textContent="Help improve EmbeddedInterview: allow optional first-party analytics to count returning browsers and popular pages. No names, answers or resumes are collected.";
  const link=document.createElement("a");link.href="/privacy/";link.textContent="Privacy policy";
  const actions=document.createElement("div");
  const yes=document.createElement("button"),no=document.createElement("button");yes.type=no.type="button";yes.textContent="Allow analytics";no.textContent="Decline";yes.className="ei-analytics-allow";
  yes.onclick=()=>choose("yes");no.onclick=()=>choose("no");
  actions.append(yes,no,link);panel.append(description,actions);document.body.append(panel);
  const settings=document.getElementById("analytics-settings");
  if(settings)settings.onclick=()=>{if(protectedPrivacy){panel.hidden=false;description.textContent="Your browser privacy preference is respected. Optional visitor analytics are disabled.";yes.hidden=true;no.textContent="Close";}else panel.hidden=!panel.hidden;};
  if(protectedPrivacy){remove(identity);remove(visitKey);return;}
  if(get(pref)==="yes")track();else if(get(pref)!=="no")panel.hidden=false;
})();