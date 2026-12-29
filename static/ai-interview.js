(() => {
  "use strict";
  const root=document.getElementById("ai-interview");
  if(!root)return;
  const $=id=>document.getElementById("ai-iv-"+id);
  const api=root.dataset.api.replace(/\/$/,""), Speech=window.SpeechRecognition||window.webkitSpeechRecognition;
  let guestAttempt=false;
  let token="", deadline=0, timer, recognition, busy=false, ended=false, question="", report="", transcript=[];
  let total=0, chosen=false, awaitingMode=false, serviceReady=false, feedbackReceipt="", codingRound=false;
  const sayStatus=s=>{$("status").textContent=s;$("live-status").textContent=s;};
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
  let voiceRun=0, voiceRequest=null, voiceAudio=null, voiceUrl="", voiceUtterance=null;
  const voiceCache=new Map();
  const synth=window.speechSynthesis;
  // Load the device's available voices early; some browsers populate these asynchronously.
  synth?.getVoices();
  function stopSpeech(){
    cancelCapture();
    ++voiceRun;
    if(voiceRequest){voiceRequest.abort();voiceRequest=null;}
    if(voiceAudio){voiceAudio.pause();voiceAudio.removeAttribute("src");voiceAudio.load();voiceAudio=null;}
    if(voiceUrl){URL.revokeObjectURL(voiceUrl);voiceUrl="";}
    if(recognition){const r=recognition;recognition=null;r.abort();}
    synth?.cancel();voiceUtterance=null;
    $("stop").disabled=true;micState(false);speaking(false);
  }
  function naturalBrowserVoice(){
    const voices=(synth?.getVoices()||[]).filter(v=>/^en(?:-|_)/i.test(v.lang));
    const score=v=>(/natural|neural|premium|enhanced/i.test(v.name)?100:0)
      +(/google us english|samantha|daniel|microsoft (aria|guy|jenny|ryan)/i.test(v.name)?35:0)
      +(/^en[-_]US$/i.test(v.lang)?15:0)+(v.default?2:0);
    return voices.sort((a,b)=>score(b)-score(a))[0];
  }
  function browserSpeak(text,run){
    if(!synth||!window.SpeechSynthesisUtterance||run!==voiceRun||ended){speaking(false);return;}
    const u=new SpeechSynthesisUtterance(text);
    const v=naturalBrowserVoice();
    if(v)u.voice=v;
    u.lang=v?.lang||"en-US";u.rate=.96;u.pitch=1;voiceUtterance=u;
    u.onstart=()=>{if(run===voiceRun)speaking(true);};
    u.onend=u.onerror=()=>{if(run===voiceRun){voiceUtterance=null;speaking(false);}};
    synth.speak(u);
  }
  async function speak(text=question){
    stopSpeech();
    if(!text||ended)return;
    const run=voiceRun, kind=text===question?"question":"explanation";
    if(!token||text.length>600){browserSpeak(text,run);return;}
    $("voice").textContent="Preparing voice…";
    try{
      let blob=voiceCache.get(text);
      if(!blob){
        const controller=new AbortController();voiceRequest=controller;
        const timeout=setTimeout(()=>controller.abort(),12500);
        try{
          const r=await fetch(api+"/interview/voice",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:JSON.stringify({kind}),cache:"no-store",signal:controller.signal});
          if(!r.ok||!r.headers.get("content-type")?.startsWith("audio/wav"))throw Error("Voice unavailable");
          blob=await r.blob();
          if(!blob.size||blob.size>1800000)throw Error("Invalid audio");
          if(run!==voiceRun)return;
          voiceCache.set(text,blob);
        }finally{clearTimeout(timeout);if(voiceRequest===controller)voiceRequest=null;}
      }
      if(run!==voiceRun||ended)return;
      const audio=new Audio();voiceAudio=audio;voiceUrl=URL.createObjectURL(blob);audio.src=voiceUrl;
      const release=()=>{if(run!==voiceRun)return;voiceAudio=null;if(voiceUrl){URL.revokeObjectURL(voiceUrl);voiceUrl="";}speaking(false);};
      audio.onplaying=()=>{if(run===voiceRun)speaking(true);};
      audio.onended=release;
      audio.onerror=()=>{if(run===voiceRun){release();browserSpeak(text,run);}};
      await audio.play();
    }catch{
      if(run!==voiceRun||ended)return;
      if(voiceAudio){voiceAudio.onerror=null;voiceAudio.pause();voiceAudio=null;}
      if(voiceUrl){URL.revokeObjectURL(voiceUrl);voiceUrl="";}
      browserSpeak(text,run);
    }
  }
  function controls(){
    const locked=busy||ended||!!capture;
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
    busy=true;$("start").disabled=true;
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
      guestAttempt=!account;
      total=result.seconds;token=result.token;deadline=Date.now()+result.seconds*1000;transcript=[];ended=false;
      $("setup").hidden=true;meeting(true);$("resume").value=$("invite").value="";
      $("answer").value="";renderQuestion(result.question);
      sayStatus((aiAudio||Speech)?"Speak or type your answer. Submit when you are done.":"Voice recognition unavailable in this browser. Type your answers.");
      timer=setInterval(tick,500);tick();
    }catch(err){sayStatus(err.message||"Could not start.");$("start").disabled=false;refreshQuota();}
    finally{domain.disabled=company.disabled=false;busy=false;controls();updateAccess();}
  });
  // Bias recognition toward technical vocabulary without changing typed answers,
  // supplying missing concepts, or correcting a candidate's technical reasoning.
  const technicalTerms = ("volatile|storage classes|structure padding|memory alignment|structure packing|thread|interrupt|interrupt handler|mutex|semaphore|spinlock|context switch|stack|heap|register|pointer|dereference|endianness|bitwise|atomicity|race condition|deadlock|cache coherency|cache coherence|cache line|memory barrier|DMA|MMIO|IOMMU|MMU|TLB|ISR|IRQ|RTOS|UART|SPI|I2C|GPIO|PWM|ADC|DAC|BSS|BSP|ARM|Cortex-M|Cortex-A|NVIC|EL0|EL1|EL2|EL3|Linux kernel|device driver|Device Tree|ioctl|syscall|scheduler|preemption|priority inversion|watchdog|bootloader|U-Boot|QEMU|KVM|DRM|KMS|PCIe|firmware|bare metal|microcontroller|FreeRTOS|Zephyr|ring buffer|linked list|segmentation fault|page fault|virtual memory|physical address|register map|static|extern|malloc|calloc|realloc|memcpy|memset").split("|");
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
      const corrected=value.replace(pattern,term);
      // Real English words such as "threat" or "stuck" may be intentional.
      // Only replace them when the speech engine independently offers the
      // same sentence with the technical wording.
      if(!needsAlternate||candidates.includes(plain(corrected)))value=corrected;
    }
    return value;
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
  function startRecognition(useBias=true){
    const r=new Speech();recognition=r;
    r.lang=/^en(?:-|$)/i.test(navigator.language||"")?navigator.language:"en-US";
    r.continuous=true;r.interimResults=false;r.maxAlternatives=5;
    let biased=false,retry=false,received=false;
    if(useBias&&!phraseBiasUnavailable&&"phrases" in r&&typeof window.SpeechRecognitionPhrase==="function"){
      try{
        const current=question.toLowerCase();
        r.phrases=technicalTerms.map(term=>new window.SpeechRecognitionPhrase(term,current.includes(term.toLowerCase())?4:1.5));
        biased=true;
      }catch{phraseBiasUnavailable=true;}
    }
    r.onresult=e=>{
      if(recognition!==r)return;
      for(let i=e.resultIndex;i<e.results.length;i++){
        if(e.results[i].isFinal){
          received=true;
          $("answer").value=($("answer").value+" "+technicalTranscript(e.results[i])).trim().slice(0,6000);
        }
      }
    };
    r.onerror=e=>{
      if(recognition!==r)return;
      if(biased&&e.error==="phrases-not-supported"&&!received){phraseBiasUnavailable=true;retry=true;return;}
      sayStatus("Speech recognition: "+e.error+". You can type your answer.");
    };
    r.onend=()=>{
      if(recognition!==r)return;
      recognition=null;
      if(retry&&!busy&&!ended){startRecognition(false);return;}
      $("stop").disabled=true;micState(false);
      if(received)sayStatus("Check the technical transcript, edit if needed, then submit.");
    };
    try{
      r.start();$("stop").disabled=false;micState(true);
      sayStatus("Listening with browser recognition. Stop when finished, check the text, then submit.");
    }catch{
      recognition=null;
      if(biased&&!received){phraseBiasUnavailable=true;startRecognition(false);return;}
      $("stop").disabled=true;micState(false);sayStatus("Microphone unavailable. Type your answer instead.");
    }
  }
  // Only capture while the candidate explicitly records an answer.
  const AudioInput=window.AudioContext||window.webkitAudioContext;
  const canRecord=!!(AudioInput && window.AudioWorkletNode && navigator.mediaDevices?.getUserMedia);
  const workletURL=new URL("interview-pcm.js",document.currentScript.src);
  let aiAudio=false, capture=null;
  if(!canRecord)$("browser-only").disabled=true;

  function releaseInput(c){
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
    c.abort.abort();
    releaseInput(c);
    controls();
  }
  function fallback(c,setup=false){
    if(capture!==c)return;
    cancelCapture();
    aiAudio=false;
    controls();
    if(ended||busy)return;
    if(Speech && setup)startRecognition();
    else sayStatus(Speech
      ?"AI transcription unavailable. Tap Speak answer to repeat using browser recognition, or type."
      :"Voice input unavailable. Please type your answer.");
  }
  async function sendRecording(c){
    if(capture!==c||c.sending)return;
    c.sending=true;
    releaseInput(c);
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
      const field=$("answer");
      const combined=(field.value+" "+result.text).trim();
      field.value=combined.slice(0,6000);
      sayStatus(combined.length>6000?"Transcript trimmed to 6,000 characters. Check before submitting."
        :"Review the transcript, edit if needed, then submit.");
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
    $("stop").disabled=true;
    c.node.port.postMessage("flush");
    c.flush=setTimeout(()=>sendRecording(c),300);
  }
  async function recordAnswer(){
    const c={abort:new AbortController(),blocks:[],samples:0};
    capture=c;
    controls();
    $("stop").disabled=false;
    sayStatus("Waiting for microphone access…");
    try{
      c.ctx=new AudioInput({sampleRate:16000});
      await c.ctx.resume();
      if(capture!==c)return;
      await c.ctx.audioWorklet.addModule(workletURL.href);
      if(capture!==c)return;
      const stream=await navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:true}});
      if(capture!==c){stream.getTracks().forEach(t=>t.stop());return;}
      c.stream=stream;
      c.node=new AudioWorkletNode(c.ctx,"interview-pcm",{channelCount:1,channelCountMode:"explicit"});
      c.node.onprocessorerror=()=>fallback(c);
      c.node.port.onmessage=({data})=>{
        if(capture!==c||c.sending)return;
        if(!data){sendRecording(c);return;}
        const chunk=data.subarray(0,16000*120-c.samples);
        if(!c.audible)c.audible=chunk.some(v=>Math.abs(v)>24);
        c.blocks.push(chunk);
        c.samples+=chunk.length;
        if(c.samples>=16000*120)stopRecording();
      };
      c.ctx.createMediaStreamSource(stream).connect(c.node).connect(c.ctx.destination);
      stream.getAudioTracks()[0].onended=()=>{if(capture===c)stopRecording();};
      c.limit=setTimeout(stopRecording,120000);
      micState(true);
      sayStatus("Recording for AI transcription. Press Stop listening when finished (2 min max).");
    }catch(err){
      if(capture!==c)return;
      if(err.name==="NotAllowedError"){
        cancelCapture();sayStatus("Microphone permission denied. Allow access or type your answer.");
      }else fallback(c,true);
    }
  }
  $("mic").addEventListener("click",()=>{
    if(busy||ended||awaitingMode||recognition||capture)return;
    stopSpeech();
    if(aiAudio)recordAnswer();
    else if(Speech)startRecognition();
  });
  $("stop").addEventListener("click",()=>capture?stopRecording():recognition?.stop());
  $("repeat").addEventListener("click",()=>speak());
  $("answer-form").addEventListener("submit",async e=>{
    e.preventDefault();if(busy||ended||awaitingMode||capture)return;const answer=$("answer").value.trim();if(!answer)return;
    stopSpeech();busy=true;controls();sayStatus("Reviewing your answer…");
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
    if(!token||busy)return;busy=true;ended=true;clearInterval(timer);stopSpeech();controls();sayStatus("Generating your interview report…");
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
  window.addEventListener("pagehide",()=>{stopSpeech();if(token)fetch(api+"/interview/discard",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+token},body:"{}",keepalive:true}).catch(()=>{});});
  if(!/^https:\/\//.test(api)){sayStatus("AI service is not connected yet.");return;}
  fetch(api+"/health",{cache:"no-store"}).then(r=>r.ok?r.json():{}).then(j=>{if(j.ready&&j.free_interview_limit===2){serviceReady=true;guestEnabled=Array.isArray(j.guest_interviews)&&j.guest_interviews.includes(5)&&j.guest_interviews.includes(10);refreshQuota();sayStatus(guestEnabled?"Try a free 5- or 10-minute AI interview without signing in. Guest demos are subject to daily availability.":"Choose any two free 5- or 10-minute interviews each day. Longer sessions require a beta invite.");}else sayStatus("AI service is not ready. Please reload and try again.");}).catch(()=>sayStatus("AI service unavailable."));
})();
