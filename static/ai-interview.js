(() => {
  "use strict";
  const root=document.getElementById("ai-interview");
  if(!root)return;
  const $=id=>document.getElementById("ai-iv-"+id);
  const api=root.dataset.api.replace(/\/$/,""), Speech=window.SpeechRecognition||window.webkitSpeechRecognition;
  let token="", deadline=0, timer, recognition, busy=false, ended=false, question="", report="", transcript=[];
  const sayStatus=s=>{$("status").textContent=s;};
  async function post(path,data,auth=false){
    const headers={"Content-Type":"application/json"};
    if(auth)headers.Authorization="Bearer "+token;
    const r=await fetch(api+path,{method:"POST",headers,body:JSON.stringify(data),cache:"no-store"});
    const j=await r.json().catch(()=>({}));
    if(!r.ok)throw Error(typeof j.detail==="string"?j.detail:"AI service unavailable.");
    return j;
  }
  function stopSpeech(){if(recognition){recognition.abort();recognition=null;}window.speechSynthesis?.cancel();$("stop").disabled=true;}
  function speak(){
    stopSpeech();
    if(!window.speechSynthesis||!question)return;
    const u=new SpeechSynthesisUtterance(question);u.lang="en-US";u.rate=.95;window.speechSynthesis.speak(u);
  }
  function controls(){ $("next").disabled=busy||ended;$("end").disabled=busy;$("discard").disabled=busy;$("mic").disabled=busy||ended||!Speech;$("repeat").disabled=busy||ended; }
  function renderQuestion(q){question=q; $("question").textContent=q;transcript.push("Interviewer: "+q);$("transcript").textContent=transcript.join("\n\n");speak();}
  function tick(){const s=Math.max(0,Math.ceil((deadline-Date.now())/1000));$("clock").textContent=String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");if(!s){ended=true;controls();clearInterval(timer);stopSpeech();sayStatus("Time is up. Get your interview report.");if(!busy)finish();}}
  const domain = $("domain");
  let topic = "";
  function updateDomain() {
    const needsResume = domain.value === "resume";
    $("resume").required = needsResume;
    $("file-label").textContent = needsResume ? "Resume (required)" : "Resume (optional)";
    $("hint").textContent = domain.selectedOptions[0].dataset.hint;
  }
  domain.addEventListener("change", updateDomain);
  window.addEventListener("pageshow", updateDomain);
  updateDomain();
  $("setup").addEventListener("submit",async e=>{
    e.preventDefault();if(busy||$("start").disabled)return;
    const f=$("resume").files[0];if((!f && domain.value==="resume") || (f && (!f.size || f.size>2*1024*1024))){sayStatus("Choose a resume up to 2 MB.");return;}
    busy=true;$("start").disabled=true;
    const selected = domain.value;
    topic = domain.selectedOptions[0].textContent;
    domain.disabled = true;
    sayStatus(f ? "Reading your resume and preparing questions…" : "Preparing your first question…");
    try{
      const encoded=f ? await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(String(reader.result).split(",")[1]);reader.onerror=reject;reader.readAsDataURL(f);}) : "";
      const result=await post("/interview/start",{domain:selected,resume:encoded,filename:f ? f.name : "",role:$("role").value,jd:$("jd").value,duration:Number($("duration").value),invite:$("invite").value,consent:$("consent").checked});
      $("active-domain").textContent=topic;
      $("report-domain").textContent=topic;
      token=result.token;deadline=Date.now()+result.seconds*1000;transcript=[];ended=false;
      $("setup").hidden=true;$("live").hidden=false;$("resume").value=$("invite").value="";
      $("answer").value="";renderQuestion(result.question);
      sayStatus(Speech?"Speak or type your answer. Submit when you are done.":"Voice recognition unavailable in this browser. Type your answers.");
      timer=setInterval(tick,500);tick();
    }catch(err){sayStatus(err.message||"Could not start.");$("start").disabled=false;}
    finally{domain.disabled=false;busy=false;controls();}
  });
  $("mic").addEventListener("click",()=>{
    if(!Speech||busy||ended||recognition)return;window.speechSynthesis?.cancel();
    const r=new Speech();recognition=r;r.lang="en-US";r.continuous=true;r.interimResults=false;
    r.onresult=e=>{if(recognition!==r)return;for(let i=e.resultIndex;i<e.results.length;i++){if(e.results[i].isFinal){$("answer").value=($("answer").value+" "+e.results[i][0].transcript).trim().slice(0,6000);}}};
    r.onerror=e=>sayStatus("Speech recognition: "+e.error+". You can type your answer.");
    r.onend=()=>{if(recognition===r)recognition=null;$("stop").disabled=true;};
    try{r.start();$("stop").disabled=false;sayStatus("Listening. Stop when finished, then submit.");}catch{recognition=null;sayStatus("Microphone unavailable. Type your answer instead.");}
  });
  $("stop").addEventListener("click",()=>recognition?.stop());
  $("repeat").addEventListener("click",speak);
  $("answer-form").addEventListener("submit",async e=>{
    e.preventDefault();if(busy||ended)return;const answer=$("answer").value.trim();if(!answer)return;
    stopSpeech();busy=true;controls();sayStatus("Preparing follow-up question…");
    try{const result=await post("/interview/answer",{answer},true);
      transcript.push("Candidate: "+answer);$("transcript").textContent=transcript.join("\n\n");$("answer").value="";
      if(result.done||Date.now()>=deadline){ended=true;sayStatus("Interview complete. Generate your report.");}
      else{renderQuestion(result.question);sayStatus("Speak or type your next answer.");}
    }catch(err){sayStatus(err.message);}
    finally{busy=false;controls();if(ended)finish();}
  });
  async function finish(){
    if(!token||busy)return;busy=true;ended=true;clearInterval(timer);stopSpeech();controls();sayStatus("Generating your interview report…");
    try{const result=await post("/interview/finish",{},true);token="";report=result.report;$("report").textContent=report;$("live").hidden=true;$("result").hidden=false;sayStatus("Your practice feedback is ready.");}
    catch(err){sayStatus(err.message+" You can retry or discard.");}
    finally{busy=false;controls();}
  }
  $("end").addEventListener("click",finish);
  $("discard").addEventListener("click",async()=>{if(busy)return;busy=true;controls();stopSpeech();clearInterval(timer);try{await post("/interview/discard",{},true);token="";location.reload();}catch(err){sayStatus(err.message);ended=true;busy=false;controls();}});
  $("reset").addEventListener("click",()=>location.reload());
  $("download").addEventListener("click",()=>{const url=URL.createObjectURL(new Blob([topic+"\n\n"+report],{type:"text/plain"}));const a=document.createElement("a");a.href=url;a.download="embeddedinterview-report.txt";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
  window.addEventListener("pagehide",()=>{stopSpeech();if(token)fetch(api+"/interview/discard",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:"{}",keepalive:true}).catch(()=>{});});
  if(!/^https:\/\//.test(api)){sayStatus("Private beta: AI service is not connected yet.");return;}
  fetch(api+"/health",{cache:"no-store"}).then(r=>r.ok?r.json():{}).then(j=>{if(j.ready){$("start").disabled=false;sayStatus("Private beta ready. Enter your invite code.");}else sayStatus("AI service not configured.");}).catch(()=>sayStatus("AI service unavailable."));
})();
