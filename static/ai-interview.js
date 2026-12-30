(() => {
  "use strict";
  const root=document.getElementById("ai-interview");
  if(!root)return;
  const $=id=>document.getElementById("ai-iv-"+id);
  const api=root.dataset.api.replace(/\/$/,""), Speech=window.SpeechRecognition||window.webkitSpeechRecognition;
  let guestAttempt=false;
  let token="", deadline=0, timer, recognition, busy=false, ended=false, question="", report="", transcript=[];
  let total=0, chosen=false, awaitingMode=false, serviceReady=false, feedbackReceipt="", codingRound=false;
  function sayStatus(s){
    for(const id of ["status","live-status"]){
      if($(id).textContent!==s)$(id).textContent=s;
    }
  }
  function setChat(open){
    $("chat-panel").hidden=!open;$("chat").setAttribute("aria-expanded",String(open));
    if(open)$("transcript").scrollTop=$("transcript").scrollHeight;
  }
  $("chat").addEventListener("click",()=>setChat($("chat-panel").hidden));
  $("chat-close").addEventListener("click",()=>{setChat(false);$("chat").focus();});
  function renderTranscript(){
    const log=$("transcript"), frag=document.createDocumentFragment();
    for(const entry of transcript){
      const own=entry.startsWith("Candidate: "), item=document.createElement("div");
      item.className="iv-chat-message"+(own?" iv-own":"");
      const name=document.createElement("strong"), message=document.createElement("p");
      name.textContent=own?"You":"Alex · AI interviewer";
      message.textContent=entry.slice(entry.indexOf(": ")+2);
      item.append(name,message);frag.append(item);
    }
    log.replaceChildren(frag);log.scrollTop=log.scrollHeight;
  }
  function micState(active){
    $("mic-state").textContent=active?"Listening…":"Microphone off";
    $("candidate-tile").classList.toggle("iv-listening",active);
    $("mic").setAttribute("aria-pressed",String(active));
    $("mic").querySelector("span").textContent=active?"Stop listening":"Speak answer";
    $("mic").disabled=!active&&(busy||ended||awaitingMode||!!recognition||!!capture||!(aiAudio||Speech));
  }
  function speaking(active){
    $("interviewer-tile").classList.toggle("iv-speaking",active);
    $("voice").textContent=active?"Speaking…":"Your turn";
  }
  function meeting(open){
    document.body.classList.toggle("iv-meeting-open",open);
    $("live").hidden=!open;
    for(const el of document.querySelectorAll("body > header, body > footer, #ai-interview > header, #ai-iv-status, #ai-iv-setup, #ai-iv-result")){
      el.inert=open;
    }
    if(open){
      setChat(false);
      renderTranscript();$("question").setAttribute("tabindex","-1");$("question").focus({preventScroll:true});
    }else{
      $("result").scrollIntoView({block:"start"});
      $("result").setAttribute("tabindex","-1");$("result").focus({preventScroll:true});
    }
  }
  async function post(path,data,auth=false){
    const headers={"Content-Type":"application/json"};
    if(auth)headers.Authorization="Bearer "+(typeof auth==="string"?auth:token);
    const r=await fetch(api+path,{method:"POST",headers,body:JSON.stringify(data),cache:"no-store"});
    const j=await r.json().catch(()=>({}));
    if(!r.ok)throw Error(typeof j.detail==="string"?j.detail:"AI service unavailable.");
    return j;
  }
  let output=null, playback=null;
  const voiceCache=new Map();
  function enableOutput(){
    if(!AudioInput)return;
    try{
      if(!output||output.state==="closed")output=new AudioInput();
      if(output.state!=="running")output.resume().catch(()=>{});
    }catch{output=null;}
  }
  function stopVoice(){
    const p=playback;
    playback=null;
    if(p){
      clearTimeout(p.timer);
      p.socket?.close();
      for(const node of p.nodes){node.onended=null;node.stop();node.disconnect();}
    }
    speaking(false);
  }
  function stopSpeech(){
    cancelCapture();
    stopVoice();
    clearTimeout(recognitionTimer);
    clearPreview();
    if(recognition){const r=recognition;recognition=null;r.abort();controls();}
    $("stop").disabled=true;micState(false);
  }
  function releaseOutput(){
    voiceCache.clear();
    if(output&&output.state!=="closed")output.close().catch(()=>{});
    output=null;
  }
  function speak(text=question,manual=false){
    if(!text||ended||(!manual&&!$("read-aloud").checked))return;
    stopSpeech();
    enableOutput();
    if(!output||!window.WebSocket){$("voice").textContent="Voice unavailable";return;}
    const p=playback={nodes:new Set(),next:0,parts:[],done:false};
    const fail=(message="Tap Repeat for audio")=>{
      if(playback!==p)return;
      stopVoice();
      $("voice").textContent=message;
    };
    const finish=()=>{
      if(playback===p&&p.done&&!p.nodes.size)stopVoice();
    };
    function play(buffer){
      const node=output.createBufferSource();
      node.buffer=buffer;
      node.connect(output.destination);
      node.onended=()=>{node.disconnect();p.nodes.delete(node);finish();};
      const start=Math.max(output.currentTime+(p.next?0.005:0.1),p.next);
      node.start(start);
      p.next=start+buffer.duration;
      p.nodes.add(node);
      if(p.nodes.size===1)speaking(true);
    }
    function start(){
      if(playback!==p)return;
      if(output.state!=="running"){fail();return;}
      clearTimeout(p.timer);
      try{
        if(voiceCache.has(text)){
          for(const buffer of voiceCache.get(text))play(buffer);
          p.done=true;
          return;
        }
        const url=new URL(api+"/interview/voice");
        url.protocol="wss:";
        const ws=p.socket=new WebSocket(url);
        ws.binaryType="arraybuffer";
        p.timer=setTimeout(()=>fail(),36000);
        ws.onopen=()=>{
          if(playback===p)ws.send(JSON.stringify({token,kind:text===question?"question":"explanation"}));
        };
        ws.onerror=ws.onclose=()=>{if(!p.done)fail();};
        ws.onmessage=({data})=>{
          if(playback!==p||p.done)return;
          if(typeof data==="string"){
            if(data==="done"&&p.parts.length){
              clearTimeout(p.timer);
              p.done=true;
              voiceCache.set(text,p.parts);
              finish();
            }else fail(data==="limit"?"Voice limit reached":"Voice unavailable · Retry");
            return;
          }
          try{
            const samples=new Int16Array(data);
            const buffer=output.createBuffer(1,samples.length,24000);
            const channel=buffer.getChannelData(0);
            for(let i=0;i<samples.length;i++)channel[i]=samples[i]/32768;
            p.parts.push(buffer);
            play(buffer);
          }catch{fail();}
        };
      }catch{fail();}
    }
    $("voice").textContent="Starting AI voice…";
    if(output.state==="running")start();
    else{
      p.timer=setTimeout(()=>fail(),1600);
      output.resume().then(start,()=>fail());
    }
  }
  function controls(){
    const locked=busy||ended||!!capture||!!recognition;
    $("input-mode").disabled=locked||!aiAudio||(!Speech&&!liveAudio);
    $("next").disabled=$("explain").disabled=locked||awaitingMode;
    $("theory").disabled=$("coding").disabled=$("repeat").disabled=locked;
    $("end").disabled=$("discard").disabled=busy;
    $("mic").disabled=locked||awaitingMode||!(aiAudio||Speech);
  }
  function renderQuestion(q){voiceCache.clear();$("voice").textContent="Your turn";$("clarification").hidden=true;$("clarification").textContent="";question=q; $("question").textContent=q;transcript.push("Interviewer: "+q);renderTranscript();speak();}
  function clock(seconds){return [Math.floor(seconds/60),seconds%60].map(n=>String(n).padStart(2,"0")).join(":");}
  function tick(){
    const remaining=Math.max(0,Math.ceil((deadline-Date.now())/1000)), elapsed=total-remaining;
    $("clock").textContent=clock(elapsed)+" / "+clock(total);
    $("progress").value=100*elapsed/total;
    $("choice").hidden=ended||chosen||!codingRound||total!==3600||elapsed<1800;
    if(!remaining){ended=true;clearInterval(timer);controls();stopSpeech();if(!busy)finish();}
  }
  for(const mode of ["theory","coding"]) $(mode).addEventListener("click",async()=>{
    if(busy||ended)return;
    busy=true;stopSpeech();controls();
    const answer=$("answer").value.trim();
    try{
      const result=await post("/interview/mode",{mode,answer},true);
      chosen=true;$("choice").hidden=true;
      if(mode==="coding"||awaitingMode){
        if(mode==="coding"&&answer)transcript.push("Candidate: "+answer);
        $("answer").value="";renderQuestion(result.question);
      }
      awaitingMode=false;$("answer").classList.toggle("coding",mode==="coding");
      sayStatus(mode==="coding"?"Coding round. Type your C solution and explain your reasoning.":"Continuing with theory.");
    }catch(err){sayStatus(err.message);}
    finally{busy=false;controls();if(ended)finish();}
  });
  $("explain").addEventListener("click",async()=>{
    if(busy||ended||awaitingMode)return;busy=true;controls();stopSpeech();
    try{const box=$("clarification");
      if(!box.textContent)box.textContent=(await post("/interview/explain",{},true)).explanation;
      box.hidden=false;speak(box.textContent);
    }catch(err){sayStatus(err.message);}
    finally{busy=false;controls();if(ended)finish();}
  });
  const domain = $("domain");
  const company = $("company");
  function showCompany(){ $("company-hint").textContent=company.selectedOptions[0].dataset.hint; }
  company.addEventListener("change",showCompany);
  window.addEventListener("pageshow",showCompany);
  showCompany();
  let topic = "";
  function updateDomain() {
    $("hint").textContent = domain.selectedOptions[0].dataset.hint;
  }
  domain.addEventListener("change", updateDomain);
  window.addEventListener("pageshow", updateDomain);
  updateDomain();
  const accountToken=()=>window.eiAccount?.token()||"";
  let quota=null, quotaRequest=0, guestEnabled=false;
  async function refreshQuota(){
    const account=accountToken(), request=++quotaRequest;
    quota=null;updateAccess();
    if(!serviceReady||(!account&&!guestEnabled))return;
    try{
      const r=await fetch(api+"/interview/quota",{headers:account?{Authorization:"Bearer "+account}:{},cache:"no-store"});
      if(account&&r.status===401&&request===quotaRequest&&account===accountToken()){window.eiAccount?.expire();return;}
      if(!r.ok)return;
      const q=await r.json();
      if(request===quotaRequest&&account===accountToken()&&Number.isInteger(q.remaining)){quota=q.remaining;updateAccess();}
    }catch{}
  }
  function updateAccess(){
    const signedIn=!!accountToken(), beta=Number($("duration").value)>10;
    $("invite-label").hidden=!beta;$("invite").required=beta;$("invite").disabled=!beta;
    if(!beta)$("invite").value="";
    $("login").hidden=signedIn;
    $("account").textContent=signedIn?"Signed in":beta?"Sign in for longer beta interviews.":guestEnabled?"Guest demo · no registration required":"Sign in to start your interview.";
    $("quota").textContent=quota===null?"":signedIn?"Free interviews remaining today: "+quota+" / 2":guestEnabled?(quota===0?"Guest allowance unavailable today. Sign in to continue.":"Guest demos available today: "+quota+" / 2"):"";
    $("start").textContent=!signedIn&&!beta&&guestEnabled?"Start free demo":"Start interview";
    $("start").disabled=!serviceReady||(!signedIn&&(beta||!guestEnabled))||busy||(!beta&&quota===0);
  }
  $("duration").addEventListener("change",updateAccess);
  $("login").addEventListener("click",()=>window.eiAccount?.open());
  document.addEventListener("ei:account",refreshQuota);
  window.addEventListener("pageshow",refreshQuota);
  updateAccess();
  function guestPracticeId(){
    try {
      const key = "ei.guestPractice";
      const saved = localStorage.getItem(key);
      if (/^[a-f0-9]{32}$/.test(saved)) return saved;
      const id = crypto.randomUUID().replaceAll("-", "");
      localStorage.setItem(key, id);
      return id;
    } catch { return ""; }
  }
  $("setup").addEventListener("submit",async e=>{
    e.preventDefault();if(busy||$("start").disabled)return;
    const account=accountToken();if(!account&&(!guestEnabled||Number($("duration").value)>10)){window.eiAccount?.open();return;}
    const f=$("resume").files[0];if(f && (!f.size || f.size>2*1024*1024)){sayStatus("Choose a resume up to 2 MB.");return;}
    endTest();if($("read-aloud").checked)enableOutput();
    busy=true;$("start").disabled=true;$("test-mic").disabled=true;
    const selected = domain.value;
    topic = [domain.selectedOptions[0].textContent,company.selectedOptions[0].textContent].join(" · ");
    domain.disabled = company.disabled = true;
    sayStatus(f ? "Reading your resume and preparing questions…" : "Preparing your first question…");
    try{
      const encoded=f ? await new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(String(reader.result).split(",")[1]);reader.onerror=reject;reader.readAsDataURL(f);}) : "";
      const result=await post("/interview/start",{domain:selected,ai_audio:canRecord&&!$("browser-only").checked,practice_id:account?"":guestPracticeId(),experience:$("experience")?.value || "auto",company:company.value,resume:encoded,filename:f ? f.name : "",role:$("role").value,jd:$("jd").value,duration:Number($("duration").value),invite:$("invite").value,consent:$("consent").checked},account);
      $("active-domain").textContent=[$("role").value,topic].filter(Boolean).join(" · ");
      $("report-domain").textContent=topic;
      codingRound=result.coding_round??["mixed","embedded-c","coding"].includes(selected);
      aiAudio=canRecord&&result.ai_audio===true&&!$("browser-only").checked;
      liveAudio=aiAudio&&result.live_audio===true&&!!window.WebSocket;
      const mode=$("input-mode");
      mode.querySelector('[value="ai"]').disabled=!aiAudio;
      mode.querySelector('[value="live"]').disabled=!liveAudio;
      mode.querySelector('[value="browser"]').disabled=!Speech;
      mode.value=liveAudio?"live":aiAudio?"ai":"browser";
      mode.hidden=!Speech&&!aiAudio;
      guestAttempt=!account;
      total=result.seconds;token=result.token;deadline=Date.now()+result.seconds*1000;transcript=[];ended=false;
      $("setup").hidden=true;meeting(true);$("resume").value=$("invite").value="";
      $("answer").value="";renderQuestion(result.question);
      sayStatus((aiAudio||Speech)?"Speak or type your answer. Submit when you are done.":"Voice recognition unavailable in this browser. Type your answers.");
      timer=setInterval(tick,500);tick();
    }catch(err){sayStatus(err.message||"Could not start.");$("start").disabled=false;refreshQuota();}
    finally{$("test-mic").disabled=!canTest;domain.disabled=company.disabled=false;busy=false;controls();updateAccess();}
  });
  // Bias recognition toward technical vocabulary without changing typed answers,
  // supplying missing concepts, or correcting a candidate's technical reasoning.
  const technicalTerms = ("integer|uint32_t|int32_t|uint16_t|uint8_t|volatile|storage classes|structure padding|memory alignment|structure packing|thread|interrupt|interrupt handler|mutex|semaphore|spinlock|context switch|stack|heap|register|pointer|dereference|endianness|bitwise|atomicity|race condition|deadlock|cache coherency|cache coherence|cache line|memory barrier|DMA|MMIO|IOMMU|MMU|TLB|ISR|IRQ|RTOS|UART|SPI|I2C|GPIO|PWM|ADC|DAC|BSS|BSP|ARM|Cortex-M|Cortex-A|NVIC|EL0|EL1|EL2|EL3|Linux kernel|device driver|Device Tree|ioctl|syscall|scheduler|preemption|priority inversion|watchdog|bootloader|U-Boot|QEMU|KVM|DRM|KMS|PCIe|firmware|bare metal|microcontroller|FreeRTOS|Zephyr|ring buffer|linked list|segmentation fault|page fault|virtual memory|physical address|register map|static|extern|malloc|calloc|realloc|memcpy|memset").split("|");
  // Unambiguous spelling/spacing errors are safe to normalize in speech.
  const speechAliases = [
    [/\b(?:mut[\s-]+ex|mu[\s-]+tex|mute[\s-]+ex|cmutex|mutecks|mutecs)\b/gi,"mutex"],
    [/\b(?:vola[\s-]+tile|vola[\s-]+t[ai]l|volitile|volit[eai]l)\b/gi,"volatile"],
    [/\b(?:inter[\s-]+rupts?|interupts?)\b/gi,m=>/s$/i.test(m)?"interrupts":"interrupt"],
    [/\b(?:sema[\s-]+phore|semaphor)\b/gi,"semaphore"],
    [/\bspin[\s-]+lock\b/gi,"spinlock"],
    [/\b(?:boot[\s-]+loader|bootloder)\b/gi,"bootloader"],
    [/\b(?:micro[\s-]+controller|microcontroler)\b/gi,"microcontroller"],
    [/\b(?:endian[\s-]+ness|endianess)\b/gi,"endianness"],
    [/\b(?:cache[\s-]+coherency|cash coherency)\b/gi,"cache coherency"],
    [/\b(?:eye squared sea|i squared c|i square c|i two c|i 2 c)\b/gi,"I2C"],
    [/\b(?:d m a|d m a controller)\b/gi,m=>/controller/i.test(m)?"DMA controller":"DMA"],
    [/\b(?:r t o s|r toss|ar toss)\b/gi,"RTOS"],
    [/\b(?:g p i o|g p io)\b/gi,"GPIO"],
    [/\b(?:u a r t|u art)\b/gi,"UART"],
    [/\b(?:s p i)\b/gi,"SPI"],
    [/\b(?:i s r)\b/gi,"ISR"],
    [/\b(?:i r q)\b/gi,"IRQ"],
    [/\b(?:m m u)\b/gi,"MMU"],
    [/\b(?:i o m m u)\b/gi,"IOMMU"],
    [/\b(?:q e m u|q emu)\b/gi,"QEMU"],
    [/\b(?:k v m)\b/gi,"KVM"]
  ];
  // Ambiguous everyday-English words require explicit surrounding evidence.
  const contextualAliases = [
    [/\b(?:sem[ai]|sam[ai])[\s-]*(?:four|for|fore|4|phor|phore)(s?)\b/gi,"semaphore$1",/\b(?:sama4|sema4|mutex(?:es)?|semaphores?|spinlocks?|rtos|freertos|threads?|tasks?|binary|counting|signall?ing|synchroni[sz]\w*|critical section|priority inversion|deadlocks?|concurrency|isr|locks?|locking)\b/i],
    [/\b(?:mew tex|myoo tex|mute eggs|mute axe|mutext)\b/gi,"mutex",/\b(?:mutex|semaphore|lock|critical section|thread|task|rtos|synchroni[sz]\w*)\b/i],
    [/\b(?:in teger|in tejer|intejer|intiger|in t[ei] jer)\b/gi,"integer",/\b(?:integer|int|bits?|signed|unsigned|overflow|data type|variable|pointer|typecast)\b/i],
    [/\b(?:u int|you int|uint)[ -]?(8|16|32|64)[ _-]?(?:t|tee)\b/gi,"uint$1_t",/\b(?:uint\w*|int|integer|bits?|unsigned|type|register|pointer|mask)\b/i],
    [/\b(?:eye two see|eye square[d]? see|i square[d]? see)\b/gi,"I2C",/\b(?:i2c|spi|uart|bus|sda|scl|protocol|slave|sensor|serial)\b/i],
    [/\b(?:free r toss|free r t o s|free rtos)\b/gi,"FreeRTOS",/\b(?:rtos|tasks?|scheduling|scheduler|semaphore|mutex|freertos)\b/i],
    [/\b(?:you boot|u boot)\b/gi,"U-Boot",/\b(?:bootloader|u-boot|kernel|linux|spl|boot sequence)\b/i],
    [/\b(?:mute x|mu text)\b/gi,"mutex",/\b(?:mutex|semaphore|spinlock|lock|locking|critical section|synchroni[sz]ation)\b/i],
    [/\bnew text\b/gi,"mutex",/\b(?:mutex|semaphore|spinlock|lock|locking|critical section)\b/i,true],
    [/\b(?:wall a tile|volley tile|vola tell)\b/gi,"volatile",/\b(?:volatile|keyword|memory.mapped|compiler optimiz\w*|hardware register)\b/i],
    [/\b(?:in to rub|into rupt|inter rubt)\b/gi,"interrupt",/\b(?:interrupt|ISR|IRQ|handler|NVIC)\b/i],
    [/\b(?:threat|tread)\b/gi,"thread",/\b(?:thread|threads|scheduler|multithreading|context switch)\b/i,true],
    [/\b(?:stuck|stock)\b/gi,"stack",/\b(?:stack|heap|memory layout|call frame)\b/i,true],
    [/\bred sister\b/gi,"register",/\b(?:register|registers|MMIO|hardware|CPU)\b/i,true],
    [/\bcontext witch\b/gi,"context switch",/\b(?:context|scheduler|thread|task)\b/i],
    [/\bcash line\b/gi,"cache line",/\b(?:cache|DMA|coheren\w*|memory)\b/i],
    [/\b(?:structure peddling|structure patting)\b/gi,"structure padding",/\b(?:structure|struct|padding|alignment)\b/i]
  ];
  function normalizeSpeech(raw, context, alternatives=[]){
    const plain=value=>value.toLowerCase().replace(/[^\w]+/g," ").trim();
    function spelling(value){
      for(const [pattern,term] of speechAliases)value=value.replace(pattern,term);
      return value;
    }
    let value=spelling(raw);
    const candidates=alternatives.map(spelling).map(plain);
    for(const [pattern,term,hint,needsAlternate] of contextualAliases){
      if(!hint.test(context+" "+value))continue;
      // A processor name is not a synchronization primitive.
      if(term==="semaphore$1"&&/\b(?:atmel|microchip|sama[57]\w*|sam4\w*|chip|soc|processor|board|part number|microcontroller|mpu|mcu)\b/i.test(context+" "+value)
         && !/\b(?:binary|counting)\s+(?:sam|sem)/i.test(value))continue;
      const corrected=value.replace(pattern,term);
      // Real English words such as "threat" or "stuck" may be intentional.
      // Only replace them when the speech engine independently offers the
      // same sentence with the technical wording.
      if(!needsAlternate||candidates.includes(plain(corrected)))value=corrected;
    }
    return value;
  }
  function speechText(raw){
    return normalizeSpeech(raw,question+" "+$("answer").value.slice(-500));
  }
  function previewSentences(raw){
    // Deltas can split words. Leave the unfinished tail for the next sentence or Stop.
    const boundary=/[.!?]["'”)]*(?=\s|$)/g;
    let end=0;
    while(boundary.exec(raw))end=boundary.lastIndex;
    if(!end)return;
    const complete=raw.slice(0,end);
    const preview=$("preview");
    const text=speechText(complete.trim());
    if(preview.textContent===text)return;
    preview.textContent=text;
    preview.hidden=!text;
    preview.scrollTop=preview.scrollHeight;
  }
  function technicalTranscript(result){
    const context=question+" "+$("answer").value.slice(-500);
    const alternatives=[];
    const best=result[0];
    for(let i=1;i<result.length;i++){
      const alternative=result[i];
      // Do not promote an extremely low-confidence alternative.
      if(!best.confidence||!alternative.confidence||best.confidence-alternative.confidence<=0.2)
        alternatives.push(alternative.transcript);
    }
    return normalizeSpeech(best.transcript,context,alternatives);
  }
  let phraseBiasUnavailable=false;
  let recognitionTimer;
  function clearPreview(){
    $("preview").hidden=true;
    $("preview").textContent="";
  }
  function micError(code){
    switch(code){
      case "NotAllowedError":case "SecurityError":case "not-allowed":
        return "Microphone blocked. Allow microphone access in site and device settings, then retry.";
      case "NotFoundError":case "audio-capture":
        return "No microphone available. Connect or select a microphone in your device settings and retry.";
      case "NotReadableError":case "AbortError":
        return "Microphone busy. Close other apps using it and retry.";
      case "no-speech":
        return "No speech detected. Check mute and the selected microphone, then retry.";
      default:return "Voice input unavailable. Check your microphone and connection.";
    }
  }
  function startRecognition(useBias=true){
    let r,received=false,retry=false,partial="",error="",stopping=false;
    function finishListening(){
      if(recognition!==r)return;
      recognition=null;
      clearTimeout(recognitionTimer);
      clearPreview();
      $("stop").disabled=true;micState(false);controls();
      if(retry&&!stopping&&!busy&&!ended){startRecognition(false);return;}
      if(partial)append(speechText(partial));
      if(error&&aiAudio&&!["not-allowed","audio-capture","no-speech"].includes(error)){
        $("input-mode").value="ai";
        sayStatus("Live text unavailable. Select Speak answer again for AI transcription after Stop, or type.");
      }else if(error)sayStatus(micError(error)+" You can also type.");
      else sayStatus(received||partial?"Review the text, edit if needed, then submit.":micError("no-speech"));
    }
    function append(text){
      const field=$("answer");
      field.value=(field.value+" "+text).trim().slice(0,6000);
      field.scrollTop=field.scrollHeight;
    }
    try{r=new Speech();}catch{
      if(aiAudio)$("input-mode").value="ai";
      sayStatus(aiAudio?"Live text unavailable. Tap Speak answer for AI transcription.":"Live text unavailable. Type your answer.");
      return;
    }
    recognition=r;
    controls();
    $("stop").disabled=false;
    $("mic-state").textContent="Starting mic…";
    sayStatus("Allow microphone access. Wait for Listening before speaking.");
    r.lang=/^en(?:-|$)/i.test(navigator.language||"")?navigator.language:"en-US";
    r.continuous=true;r.interimResults=true;r.maxAlternatives=5;
    let biased=false;
    if(useBias&&!phraseBiasUnavailable&&"phrases" in r&&typeof window.SpeechRecognitionPhrase==="function"){
      try{
        const current=question.toLowerCase();
        r.phrases=technicalTerms.map(term=>new window.SpeechRecognitionPhrase(term,current.includes(term.toLowerCase())?4:1.5));
        biased=true;
      }catch{phraseBiasUnavailable=true;}
    }
    const ready=()=>{
      if(recognition!==r||stopping)return;
      clearTimeout(recognitionTimer);
      recognitionTimer=setTimeout(()=>{if(recognition===r&&!received&&!partial)timeout();},18000);
      micState(true);
      sayStatus("Listening. Stop when finished, then review your answer.");
    };
    r.onaudiostart=ready;
    r.onstart=ready;
    r.onresult=e=>{
      if(recognition!==r)return;
      let draft=[];
      for(let i=0;i<e.results.length;i++){
        const result=e.results[i];
        if(!result.isFinal)draft.push(result[0].transcript);
        else if(i>=e.resultIndex){received=true;append(technicalTranscript(result));}
      }
      partial=draft.join(" ").trim();
      const preview=$("preview");
      preview.textContent=partial;
      preview.hidden=!partial;
      preview.scrollTop=preview.scrollHeight;
    };
    r.onerror=e=>{
      if(recognition!==r)return;
      if(biased&&e.error==="phrases-not-supported"&&!received){phraseBiasUnavailable=true;retry=true;}
      else if(!stopping)error=e.error;
      finishListening();
    };
    r.onend=finishListening;
    function timeout(){
      if(recognition!==r)return;
      if(!stopping)error="timeout";
      finishListening();
      r.abort();
    }
    r.stopListening=()=>{
      stopping=true;
      $("stop").disabled=true;
      micState(false);
      sayStatus("Finishing live text…");
      clearTimeout(recognitionTimer);
      recognitionTimer=setTimeout(timeout,1800);
      try{r.stop();}catch{timeout();}
    };
    recognitionTimer=setTimeout(timeout,15000);
    try{r.start();}catch(err){
      if(biased&&err.name!=="NotAllowedError"){phraseBiasUnavailable=true;retry=true;}
      else error=err.name==="NotAllowedError"?"not-allowed":err.name;
      finishListening();
    }
  }
  // Only capture while the candidate explicitly records an answer.
  const AudioInput=window.AudioContext||window.webkitAudioContext;
  const canRecord=!!(AudioInput && window.AudioWorkletNode && navigator.mediaDevices?.getUserMedia);
  const workletURL=new URL("interview-pcm.js",document.currentScript.src);
  let aiAudio=false, liveAudio=false, capture=null;
  if(!canRecord||!Speech){
    $("browser-option").hidden=true;
    $("browser-only").checked=false;
  }
  if(!canRecord)$("audio-help").textContent=Speech
    ?"AI audio is unavailable here. Use browser recognition or type your answer."
    :"Voice input is unavailable here. You can still type your answers.";
  const canTest=!!(AudioInput&&navigator.mediaDevices?.getUserMedia);
  const constraints={audio:{channelCount:1,echoCancellation:true}};
  let test=null;
  function endTest(message=""){
    if(!test)return;
    const t=test;test=null;
    clearInterval(t.interval);
    clearTimeout(t.timeout);
    t.stream?.getTracks().forEach(track=>track.stop());
    t.ctx?.close().catch(()=>{});
    $("level").hidden=true;
    $("test-mic").textContent="Test microphone";
    $("test-status").textContent=message;
  }
  if(!canTest){
    $("test-mic").disabled=true;
    $("test-status").textContent="Mic test unavailable. Try opening this page in a full browser over HTTPS.";
  }
  $("test-mic").addEventListener("click",async()=>{
    if(test){endTest("Mic test stopped.");return;}
    if(busy||token||!canTest)return;
    const t=test={};
    $("test-mic").textContent="Stop mic test";
    $("test-status").textContent="Allow microphone access to check the input level.";
    t.timeout=setTimeout(()=>endTest("Check microphone permissions and try again."),20000);
    try{
      t.ctx=new AudioInput();
      const [,stream]=await Promise.all([t.ctx.resume(),openStream(t)]);
      if(test!==t)return;
      const analyser=t.ctx.createAnalyser();
      t.ctx.createMediaStreamSource(stream).connect(analyser);
      const data=new Uint8Array(analyser.fftSize);
      $("level").hidden=false;
      $("test-status").textContent="Say a few words. Watch the level move.";
      let detected=0;
      t.interval=setInterval(()=>{
        analyser.getByteTimeDomainData(data);
        const peak=data.reduce((m,v)=>Math.max(m,Math.abs(v-128)),0);
        $("level").value=Math.min(1,peak/32);
        if(peak>=3&&++detected>=3)endTest("Sound detected. Microphone off.");
      },100);
      clearTimeout(t.timeout);
      t.timeout=setTimeout(()=>endTest(micError("no-speech")),6000);
    }catch(err){if(test===t)endTest(micError(err.name));}
  });
  async function openStream(owner){
    const stream=await navigator.mediaDevices.getUserMedia(constraints);
    if(owner!==test&&owner!==capture){stream.getTracks().forEach(track=>track.stop());return;}
    owner.stream=stream;
    return stream;
  }
  $("input-mode").addEventListener("change",()=>sayStatus({
    live:"Live AI waits for sentence context. Tap Speak answer to start.",
    ai:"Audio goes to OpenAI after Stop. Tap Speak answer to start.",
    browser:"Your browser’s speech service handles recognition."
  }[$("input-mode").value]));

  function appendTranscript(text){
    const field=$("answer");
    const combined=(field.value+" "+speechText(text)).trim();
    field.value=combined.slice(0,6000);
    field.scrollTop=field.scrollHeight;
    sayStatus(combined.length>6000?"Transcript trimmed to 6,000 characters. Check before submitting."
      :"Review the transcript, edit if needed, then submit.");
  }
  function liveFailed(c,status){
    if(capture!==c)return;
    const partial=c.draft.trim();
    cancelCapture();
    if(partial)appendTranscript(partial);
    const limited=status===429;
    $("input-mode").value=limited&&Speech?"browser":"ai";
    const reason=limited?"AI speech limit reached.":"Live connection interrupted.";
    sayStatus(reason+(partial?" Draft saved in your answer.":"")+
      (limited?(Speech?" Retry with browser recognition or type.":" Type your answer.")
        :" Use Speak answer to record the remaining words, or type."));
  }
  function sendLive(c,chunk){
    if(!c.ready){c.pending.push(chunk);return;}
    if(c.socket.readyState!==WebSocket.OPEN||c.socket.bufferedAmount>480000){
      liveFailed(c);return;
    }
    c.socket.send(chunk);
  }
  function openLive(c){
    const url=new URL(api+"/interview/transcribe/live");
    url.protocol="wss:";
    const ws=c.socket=new WebSocket(url);
    c.connectTimer=setTimeout(()=>liveFailed(c),16000);
    ws.onopen=()=>{if(capture===c)ws.send(token);};
    ws.onclose=ws.onerror=()=>liveFailed(c);
    ws.onmessage=e=>{
      if(capture!==c)return;
      let msg;
      try{msg=JSON.parse(e.data);}catch{liveFailed(c);return;}
      if(msg.type==="ready"){
        clearTimeout(c.connectTimer);
        c.ready=true;
        for(const chunk of c.pending){
          sendLive(c,chunk);
          if(capture!==c)return;
        }
        c.pending=[];
        if(c.sending)ws.send("stop");
      }else if(msg.type==="delta"){
        c.draft=(c.draft+msg.text).slice(0,6000);
        previewSentences(c.draft);
      }else if(msg.type==="final"){
        const text=msg.text.trim()||c.draft.trim();
        cancelCapture();
        if(text)appendTranscript(text);
        else sayStatus(micError("no-speech"));
      }else if(msg.type==="error")liveFailed(c,msg.status);
    };
  }

  function releaseInput(c){
    if(c.released)return;
    c.released=true;
    clearTimeout(c.setup);
    clearTimeout(c.limit);
    clearTimeout(c.flush);
    c.stream?.getTracks().forEach(t=>t.stop());
    c.node?.disconnect();
    c.node?.port.close();
    if(c.ctx && c.ctx.state!=="closed")c.ctx.close().catch(()=>{});
    micState(false);
    $("stop").disabled=true;
  }
  function cancelCapture(){
    if(!capture)return;
    const c=capture;
    capture=null;
    clearTimeout(c.connectTimer);
    clearTimeout(c.finalTimer);
    c.socket?.close();
    clearPreview();
    c.abort.abort();
    releaseInput(c);
    controls();
  }
  function fallback(c,setup=false){
    if(capture!==c)return;
    cancelCapture();
    if(Speech)$("input-mode").value="browser";
    controls();
    if(ended||busy)return;
    if(Speech && setup)sayStatus("AI recording unavailable. Tap Speak answer to retry with live browser text.");
    else sayStatus(Speech
      ?"AI transcription unavailable. Tap Speak answer to repeat using browser recognition, or type."
      :"Recording unavailable. Retry or type your answer.");
  }
  async function sendRecording(c){
    if(capture!==c||c.sending)return;
    c.sending=true;
    releaseInput(c);
    if(c.live){
      if(c.samples<c.rate/2||!c.audible){
        cancelCapture();sayStatus(micError("no-speech"));return;
      }
      sayStatus("Finishing live transcript…");
      c.finalTimer=setTimeout(()=>liveFailed(c),20000);
      if(c.ready&&c.socket.readyState===WebSocket.OPEN)c.socket.send("stop");
      return;
    }
    const audio=new Blob(c.blocks,{type:"application/octet-stream"});
    c.blocks=[];
    const timeout=setTimeout(()=>c.abort.abort(),32000);
    try{
      if(audio.size<16000||!c.audible){
        sayStatus("No speech detected. Tap Speak answer and try again.");
        return;
      }
      sayStatus("Transcribing your answer…");
      const r=await fetch(api+"/interview/transcribe",{method:"POST",cache:"no-store",
        headers:{Authorization:"Bearer "+token,"Content-Type":audio.type},body:audio,signal:c.abort.signal});
      if(capture!==c)return;
      if(r.status===422){sayStatus("No speech detected. Please try again.");return;}
      if(!r.ok)throw Error();
      const result=await r.json();
      if(capture!==c)return;
      if(typeof result.text!=="string"||!result.text.trim())throw Error();
      appendTranscript(result.text);
    }catch{fallback(c);}
    finally{
      clearTimeout(timeout);
      if(capture===c){capture=null;controls();}
    }
  }
  function stopRecording(){
    const c=capture;
    if(!c||c.stopping||c.sending)return;
    if(!c.node){cancelCapture();sayStatus("Recording cancelled.");return;}
    c.stopping=true;
    micState(false);
    $("stop").disabled=true;
    c.node.port.postMessage("flush");
    c.flush=setTimeout(()=>sendRecording(c),300);
  }
  async function recordAnswer(){
    const live=liveAudio&&$("input-mode").value==="live";
    const c={abort:new AbortController(),blocks:[],samples:0,live,rate:live?24000:16000,pending:[],draft:""};
    capture=c;
    controls();
    $("stop").disabled=false;
    sayStatus("Waiting for microphone access…");
    try{
      c.ctx=new AudioInput({sampleRate:c.rate});
      c.setup=setTimeout(()=>{
        if(capture===c){cancelCapture();sayStatus("Mic startup timed out. Check site permissions and retry.");}
      },20000);
      const [,stream]=await Promise.all([c.ctx.resume(),openStream(c),c.ctx.audioWorklet.addModule(workletURL.href)]);
      if(capture!==c)return;
      clearTimeout(c.setup);
      if(c.ctx.sampleRate!==c.rate)throw Error("Unsupported recording rate");
      c.node=new AudioWorkletNode(c.ctx,"interview-pcm",{channelCount:1,channelCountMode:"explicit"});
      c.node.onprocessorerror=()=>fallback(c);
      c.node.port.onmessage=({data})=>{
        if(capture!==c||c.sending)return;
        if(!data){sendRecording(c);return;}
        const chunk=data.subarray(0,c.rate*120-c.samples);
        if(!c.audible)c.audible=chunk.some(v=>Math.abs(v)>24);
        if(!chunk.length)return;
        if(c.live)sendLive(c,chunk);
        else c.blocks.push(chunk);
        if(capture!==c)return;
        c.samples+=chunk.length;
        if(!c.stopping){
          $("mic-state").textContent="Recording "+clock(Math.floor(c.samples/c.rate));
          if(c.samples>=c.rate*3&&!c.audible)sayStatus(micError("no-speech"));
          else if(c.audible)sayStatus(c.live?(c.ready?"Listening. Complete sentences appear here. Stop to finish.":"Recording while live text connects…"):"Sound detected. Stop listening to transcribe (2 min max).");
        }
        if(c.samples>=c.rate*120)stopRecording();
      };
      if(c.live)openLive(c);
      c.ctx.createMediaStreamSource(stream).connect(c.node).connect(c.ctx.destination);
      stream.getAudioTracks()[0].onended=()=>{if(capture===c)stopRecording();};
      c.setup=setTimeout(()=>{
        if(capture===c&&!c.samples&&!c.stopping&&!c.sending)fallback(c,true);
      },4000);
      c.limit=setTimeout(stopRecording,120000);
      micState(true);
      sayStatus(c.live?"Listening. Connecting live text…":"Recording for AI transcription. Press Stop listening when finished (2 min max).");
    }catch(err){
      if(capture!==c)return;
      if(["NotAllowedError","NotReadableError","NotFoundError","SecurityError"].includes(err.name)){
        cancelCapture();sayStatus(micError(err.name));
      }else fallback(c,true);
    }
  }
  $("mic").addEventListener("click",()=>{
    if(busy||ended||awaitingMode)return;
    if(recognition||capture){stopInput();return;}
    stopSpeech();
    if(aiAudio&&$("input-mode").value!=="browser")recordAnswer();
    else if(Speech)startRecognition();
  });
  function stopInput(){
    if(capture)stopRecording();
    else recognition?.stopListening();
  }
  $("stop").addEventListener("click",stopInput);
  $("repeat").addEventListener("click",()=>speak(question,true));
  $("answer-form").addEventListener("submit",async e=>{
    e.preventDefault();if(busy||ended||awaitingMode||capture||recognition)return;const answer=$("answer").value.trim();if(!answer)return;
    stopSpeech();if($("read-aloud").checked)enableOutput();busy=true;controls();sayStatus("Reviewing your answer…");
    try{const result=await post("/interview/answer",{answer},true);
      transcript.push("Candidate: "+answer);renderTranscript();$("answer").value="";
      if(result.done||Date.now()>=deadline){ended=true;sayStatus("Interview complete. Generate your report.");}
      else if(result.await_mode){awaitingMode=true;sayStatus("Theory answers saved. Choose your next round at the 30-minute mark.");tick();}
      else{renderQuestion(result.question);sayStatus("Speak or type your next answer.");}
    }catch(err){sayStatus(err.message);}
    finally{busy=false;controls();if(ended)finish();}
  });
  function renderReport(card){
    const box=$("report");
    function add(parent,tag,value,style){const el=document.createElement(tag);el.textContent=value;if(style)el.className=style;parent.append(el);return el;}
    box.replaceChildren();
    add(box,"h3",card.role);
    add(box,"p",clock(card.seconds)+" · "+card.questions+" questions answered · "+card.followups+" follow-ups answered");
    const summary=add(box,"div","","iv-summary"), ring=add(summary,"div","","iv-ring");
    ring.style.setProperty("--score",(card.score??0)+"%");add(ring,"strong",card.score??"—");add(ring,"small","out of 100");add(summary,"p",card.summary);
    for(const [name,value] of Object.entries(card.scores)){
      const row=add(box,"div",name,"iv-metric");add(row,"span",value===null?"Unassessed":value+"/100");
      if(value!==null){const bar=add(row,"progress","");bar.max=100;bar.value=value;bar.setAttribute("aria-label",name);}
    }
    for(const [key,title,style] of [["strengths","What you did well","iv-good"],["gaps","Areas for improvement","iv-gaps"],["coding_review","Coding review",""],["study_plan","Recommended study plan",""]]){
      if(!card[key].length)continue;add(box,"h3",title,style);const list=add(box,"ul","");for(const item of card[key])add(list,"li",item);
    }
  }
  async function finish(){
    if(!token||busy)return;busy=true;ended=true;clearInterval(timer);stopSpeech();releaseOutput();controls();sayStatus("Generating your interview report…");
    try{const result=await post("/interview/finish",{},true);token="";report=result.report;
    if(guestAttempt && Number.isInteger(result.scorecard?.score)){
      try{
        const key="ei-guest-mock-best";
        localStorage.setItem(key,String(Math.max(Number(localStorage.getItem(key))||0,result.scorecard.score)));
      }catch{}
    }
    if(result.scorecard)renderReport(result.scorecard);else $("report").textContent=report;$("result").hidden=false;meeting(false);feedbackReceipt=result.feedback_receipt||"";$("feedback").hidden=!feedbackReceipt;sayStatus("Your practice feedback is ready.");}
    catch(err){sayStatus(err.message+" You can retry or discard.");}
    finally{busy=false;controls();}
  }
  $("end").addEventListener("click",finish);
  $("discard").addEventListener("click",async()=>{if(busy||!window.confirm("Discard this interview without generating a report? Your used free attempt will not be restored."))return;busy=true;controls();stopSpeech();clearInterval(timer);try{await post("/interview/discard",{},true);token="";location.reload();}catch(err){sayStatus(err.message);ended=true;busy=false;controls();}});
  $("feedback").addEventListener("submit",async e=>{
    e.preventDefault();if(!feedbackReceipt||$("send-feedback").disabled)return;
    $("send-feedback").disabled=true;$("skip-feedback").disabled=true;
    try{
      await post("/interview/feedback",{receipt:feedbackReceipt,rating:Number($("rating").value),comment:$("comment").value});
      feedbackReceipt="";$("feedback").hidden=true;$("feedback-status").textContent="Thank you! Your feedback will help us improve.";
    }catch(err){$("feedback-status").textContent=err.message;$("send-feedback").disabled=false;$("skip-feedback").disabled=false;}
  });
  $("skip-feedback").addEventListener("click",()=>{feedbackReceipt="";$("feedback").hidden=true;});
  $("reset").addEventListener("click",()=>location.reload());
  $("download").addEventListener("click",()=>{const url=URL.createObjectURL(new Blob([topic+"\n\n"+report],{type:"text/plain"}));const a=document.createElement("a");a.href=url;a.download="embeddedinterview-report.txt";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
  window.addEventListener("pagehide",()=>{endTest();stopSpeech();releaseOutput();if(token)fetch(api+"/interview/discard",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:"{}",keepalive:true}).catch(()=>{});});
  if(!/^https:\/\//.test(api)){sayStatus("AI service is not connected yet.");return;}
  fetch(api+"/health",{cache:"no-store"}).then(r=>r.ok?r.json():{}).then(j=>{if(j.ready&&j.free_interview_limit===2){serviceReady=true;guestEnabled=Array.isArray(j.guest_interviews)&&j.guest_interviews.includes(5)&&j.guest_interviews.includes(10);refreshQuota();sayStatus(guestEnabled?"Try a free 5- or 10-minute AI interview without signing in. Guest demos are subject to daily availability.":"Choose any two free 5- or 10-minute interviews each day. Longer sessions require a beta invite.");}else sayStatus("AI service is not ready. Please reload and try again.");}).catch(()=>sayStatus("AI service unavailable."));
})();
