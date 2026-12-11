(() => {
  "use strict";
  const $ = id => document.getElementById("mi-" + id);
  const root = document.getElementById("mi");
  if (!root) return;
  const api = root.dataset.api.replace(/\/$/, "");
  let pc, dc, media, token, timer, deadline, ending = false, active = false;
  let items = new Map(), seq = 0, report = "";
  function status(s) { $("status").textContent = s; }
  function state(s) { $("state").textContent = s; $("orb").classList.toggle("active", /Speaking|Listening/.test(s)); }
  async function call(path, data, auth = false) {
    const headers = {"Content-Type":"application/json"};
    if (auth) headers.Authorization = "Bearer " + token;
    const r = await fetch(api + path, {method:"POST",headers,body:JSON.stringify(data),cache:"no-store"});
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(typeof j.detail === "string" ? j.detail : "Interview service unavailable.");
    return j;
  }
  function record(id, role, text) {
    if (!id) id = "local-" + (++seq);
    if (!items.has(id)) items.set(id,{role,text:""});
    const item = items.get(id);
    if (text) item.text = text;
    if (role === "Interviewer" && text) $("question").textContent = text;
    $("transcript").textContent = transcript();
  }
  function transcript() {
    return [...items.values()].filter(x=>x.text).map(x=>x.role+": "+x.text).join("\n\n");
  }
  function receive(e) {
    let x;
    try { x=JSON.parse(e.data); } catch { return; }
    switch (x.type) {
      case "conversation.item.added":
      case "conversation.item.created":
        if (x.item?.role === "user" || x.item?.role === "assistant") record(x.item.id,x.item.role==="user"?"Candidate":"Interviewer","");
        break;
      case "input_audio_buffer.speech_started": state("Listening to your answer…"); break;
      case "input_audio_buffer.speech_stopped": state("Thinking…"); break;
      case "response.created": state("Preparing question…"); break;
      case "output_audio_buffer.started": state("Speaking…"); break;
      case "output_audio_buffer.stopped": state("Listening — take your time"); break;
      case "conversation.item.input_audio_transcription.completed": record(x.item_id,"Candidate",x.transcript); break;
      case "conversation.item.input_audio_transcription.failed": record(x.item_id,"Candidate","[Speech recognition unavailable]"); break;
      case "response.output_audio_transcript.done": record(x.item_id,"Interviewer",x.transcript); break;
      case "error": status("The voice service reported an error. You can end the interview and request feedback."); break;
    }
  }
  function stopMedia() {
    clearInterval(timer);
    if (media) media.getTracks().forEach(t=>t.stop());
    if (dc) dc.close();
    if (pc) pc.close();
    $("audio").srcObject=null; pc=dc=media=null;
    active=false;
  }
  function tick() {
    const s=Math.max(0,Math.ceil((deadline-Date.now())/1000));
    $("clock").textContent=String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
    if (!s) finish();
  }
  async function finish() {
    if (ending || !token) return;
    ending=true;
    $("end").disabled=$("mute").disabled=$("cancel").disabled=true;
    state("Preparing feedback…");
    if (media) media.getAudioTracks().forEach(t=>t.enabled=false);
    // Allow outstanding transcription events a short grace period on manual end.
    if (active) await new Promise(r=>setTimeout(r,1500));
    const text=transcript();
    stopMedia();
    try {
      const result=await call("/finish",{transcript:text.slice(0,120000)},true);
      report=result.report;
      $("report").textContent=report;
      $("live").hidden=true; $("result").hidden=false;
      status("Interview complete. Review your personalized feedback below.");
      token=null;
    } catch(e) {
      status(e.message+" You can retry feedback or discard this session.");
      $("end").disabled=$("cancel").disabled=false;
      state("Interview ended");
    } finally { ending=false; }
  }
  async function discard() {
    if (ending) return;
    ending=true;
    stopMedia();
    try { if(token) await call("/cancel",{},true); }
    catch { status("Could not confirm server hangup. The server timer will attempt to end the call."); }
    finally { token=null; items.clear(); report=""; $("transcript").textContent=""; $("question").textContent=""; $("report").textContent=""; ending=false; $("live").hidden=true; $("result").hidden=true; $("setup").hidden=false; $("start").disabled=false; $("invite").value=""; $("resume").value=""; }
  }
  $("setup").addEventListener("submit",async e=>{
    e.preventDefault();
    if ($("start").disabled) return;
    const file=$("resume").files[0];
    if(!file || file.size>5*1024*1024) {status("Choose a resume up to 5 MB.");return;}
    if(!navigator.mediaDevices?.getUserMedia || !window.RTCPeerConnection) {status("Your browser does not support secure voice interviews.");return;}
    $("start").disabled=true;
    items.clear(); seq=0;
    $("question").textContent=$("transcript").textContent="";
    status("Requesting microphone access and preparing your interview…");
    try {
      media=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true}});
      pc=new RTCPeerConnection();
      pc.ontrack=e=>{ $("audio").srcObject=e.streams[0] || new MediaStream([e.track]); $("audio").play().catch(()=>{}); };
      media.getTracks().forEach(t=>pc.addTrack(t,media));
      dc=pc.createDataChannel("oai-events");
      dc.addEventListener("message",receive);
      dc.addEventListener("open",()=>{
        active=true;
        state("Connected — your interviewer will begin");
        dc.send(JSON.stringify({type:"response.create",response:{instructions:"Briefly introduce yourself as an AI interviewer and ask the first resume-based question."}}));
      });
      pc.onconnectionstatechange=()=>{ if (pc?.connectionState==="failed" && token && !ending) {status("Connection lost. Ending the interview.");finish();} };
      await pc.setLocalDescription(await pc.createOffer());
      // Give ICE gathering a bounded chance to complete.
      await new Promise(resolve=>{
        if(pc.iceGatheringState==="complete") return resolve();
        const peer=pc;
        const done=()=>{peer.removeEventListener("icegatheringstatechange",check);clearTimeout(timeout);resolve();};
        const check=()=>{if(peer.iceGatheringState==="complete")done();};
        const timeout=setTimeout(done,3000);
        peer.addEventListener("icegatheringstatechange",check);
      });
      const encoded=await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(String(reader.result).split(",")[1]);reader.onerror=reject;reader.readAsDataURL(file);});
      const result=await call("/start",{resume:encoded,filename:file.name,role:$("role").value,jd:$("jd").value,duration:Number($("duration").value),invite:$("invite").value,consent:$("consent").checked,sdp:pc.localDescription.sdp});
      token=result.token;
      deadline=Date.now()+result.seconds*1000;
      $("setup").hidden=true; $("live").hidden=false;
      $("end").disabled=$("mute").disabled=$("cancel").disabled=false;
      $("mute").textContent="Mute microphone";
      $("resume").value=$("invite").value="";
      state("Connecting…");
      await pc.setRemoteDescription({type:"answer",sdp:result.sdp});
      status("AI interviewer connected. Speak naturally and allow time for follow-up questions.");
      tick(); timer=setInterval(tick,500);
    } catch(e) {
      stopMedia();
      if(token) {try{await call("/cancel",{},true);}catch{} token=null;}
      $("setup").hidden=false; $("live").hidden=true; $("start").disabled=false;
      status(e.name==="NotAllowedError"?"Microphone access was denied. Allow it in browser settings.":e.message||"Could not start the interview.");
    }
  });
  $("mute").addEventListener("click",()=>{
    const t=media?.getAudioTracks()[0]; if(!t)return;
    t.enabled=!t.enabled; $("mute").textContent=t.enabled?"Mute microphone":"Unmute microphone";
  });
  $("end").addEventListener("click",finish);
  $("cancel").addEventListener("click",discard);
  $("reset").addEventListener("click",discard);
  $("download").addEventListener("click",()=>{
    const url=URL.createObjectURL(new Blob([report],{type:"text/plain;charset=utf-8"}));
    const a=document.createElement("a");a.href=url;a.download="embeddedinterview-feedback.txt";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
  window.addEventListener("pagehide",()=>{
    if(token && api) fetch(api+"/cancel",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:"{}",keepalive:true}).catch(()=>{});
    stopMedia();
  });
  if(!api) {status("AI voice interviews are in private beta. The interview service has not been connected yet.");return;}
  if(!/^https:\/\//.test(api) && !/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(api)) {status("Invalid interview service configuration.");return;}
  fetch(api+"/health",{cache:"no-store"}).then(r=>r.ok?r.json():{}).then(j=>{
    if(j.ready){$("start").disabled=false;status("Private beta is ready. Enter your invite code to begin.");}
    else status("The private beta service is not configured yet.");
  }).catch(()=>status("The private beta service is temporarily unavailable."));
})();