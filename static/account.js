(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const btn = $("accountBtn");
  if (!btn) return;
  const api = btn.dataset.api.replace(/\/$/, "");
  const dialog = document.createElement("dialog");
  dialog.id = "eiAccount";
  dialog.setAttribute("aria-labelledby","accountTitle");
  dialog.innerHTML = `
    <button class="link close" id="accountClose" aria-label="Close">×</button>
    <span class="caps">EMBEDDED INTERVIEW</span>
    <h2 id="accountTitle">Sign in</h2>
    <div id="accountAccess">
      <p>Pick up where you left off on any device.</p>
      <label id="googleRemindersLabel" hidden><input type="checkbox" id="googleReminders"> With Google sign-in, share my name and verified email privately with the site admin for occasional practice reminders. Optional. Unsubscribe anytime.</label>
      <div id="accountGoogle"></div>
      <form id="accountForm">
        <label>Email address<input type="email" id="accountEmail" name="email" maxlength="254" autocomplete="username" required></label>
        <label id="recoveryLabel" hidden>Recovery code<input id="recoveryInput" autocomplete="off" maxlength="100"></label>
        <label><span id="passLabel">Password</span><input type="password" id="accountPassword" name="password" minlength="15" maxlength="128" autocomplete="current-password" required></label>
        <p id="passwordHelp" hidden>Use 15–128 characters. Save the recovery code shown after setup. We don't send password reset emails.</p>
        <p>Google and email accounts are separate. Use the same sign-in method on every device.</p>
        <label id="importLabel" hidden><input type="checkbox" id="importGuest"> Move this browser’s guest progress to my account</label>
        <button class="action" id="accountSubmit">Sign in with email</button>
      </form>
      <div class="strip"><button class="link" id="switchMode">Create account</button><button class="link" id="resetMode">Forgot password?</button></div>
    </div>
    <div id="accountInfo" hidden>
      <div class="notice" id="newRecovery" hidden>Save this private recovery code now. It is shown only once and replaces any previous code.<code id="recoveryValue"></code></div>
      <p id="accountKind"></p>
      <div class="strip stats"><span><b id="studyCount"></b>Questions</span><span><b id="solveCount"></b>Problems</span><span><b id="bestScore"></b>Quiz best</span></div>
      <p id="syncState" role="status"></p>
      <details id="reminderPanel">
        <summary style="cursor:pointer;font-weight:600">Email practice reminders</summary>
        <p id="reminderStatus" role="status"></p>
        <form id="reminderForm" hidden>
          <label>Email address<input id="reminderEmail" type="email" required maxlength="254" autocomplete="email"></label>
          <label>Name (optional)<input id="reminderName" maxlength="100" autocomplete="given-name"></label>
          <label><input type="checkbox" id="reminderConsent" required> Share these details privately with the site admin and email me occasional reminders to return to EmbeddedInterview. I can unsubscribe anytime.</label>
          <button class="action">Request confirmation</button>
        </form>
        <button class="link" id="reminderStop" hidden>Unsubscribe</button>
      </details>
      <p>Unsubmitted code drafts stay on this browser.</p>
      <div class="strip"><button class="link" id="syncNow">Sync now</button><button class="link" id="accountLogout">Sign out</button></div>
    </div>
    <p><a href="${document.body.dataset.root}dashboard/${document.body.dataset.preview==="1"?"index.html":""}">Open my dashboard →</a></p>
    <p role="alert" id="accountError"></p>
    <a href="/privacy/">Privacy policy</a>`;
  document.body.append(dialog);
  const key = "ei-account-v1";
  const authKey = "ei-account-auth-v1";
  function get(session, name, fallback) {
    try { return JSON.parse((session ? sessionStorage : localStorage).getItem(name)) ?? fallback; }
    catch { return fallback; }
  }
  function guest() { return {mockBest:get(false,"ei-guest-mock-best",null),dates:get(false,"ei-study-days",{}),done:get(false,"ei-done",{}),best:get(false,"ei-quiz-best",null)}; }
  // Share only authentication across tabs; keep each tab's pending progress
  // separate so concurrent sync requests cannot overwrite each other's queue.
  function sharedAuth() {
    try {
      const raw = localStorage.getItem(authKey);
      return raw === null ? undefined : JSON.parse(raw);
    } catch { return undefined; }
  }
  function writeAuth(auth) {
    try { localStorage.setItem(authKey, JSON.stringify(auth)); }
    catch { /* Fall back to this tab's session storage. */ }
  }
  function sameAuth(a,b) { return !!a && !!b && a.token === b.token && a.account === b.account; }
  function credentials(s) { return {token:s.token,kind:s.kind,account:s.account}; }
  function makeSession(auth) {
    return {...auth,state:{done:{},best:null},items:{},best:null};
  }
  const cached = get(true,key,null);
  let auth = sharedAuth();
  // Migrate an existing tab session on first use. A stored null is an
  // explicit sign-out, not an invitation to restore an old tab's token.
  if (auth === undefined && cached) {
    auth = credentials(cached);
    writeAuth(auth);
  }
  let session = auth ? (sameAuth(cached,auth) ? cached : makeSession(auth)) : null;
  if (session) delete session.googleName;
  let state = session?.state || guest();
  let mode = "login", syncing = false, authBusy = false, googleStarted = false;
  const error = msg => { $("accountError").textContent = msg; };
  const emit = name => document.dispatchEvent(new Event("ei:"+name));
  function persist() {
    try {
      if (session) sessionStorage.setItem(key,JSON.stringify(session));
      else sessionStorage.removeItem(key);
    } catch { error("Browser storage is disabled. Sign-in may end when you leave this page."); }
  }
  function paint() {
    $("accountAccess").hidden = !!session;
    $("accountInfo").hidden = !session;
    btn.textContent = session ? "Account" : "Sign in";
    btn.dataset.pending = String(!!session && (!!Object.keys(session.items).length || session.best !== null));
    if (!session) return;
    $("accountTitle").textContent = "Your progress";
    $("accountKind").textContent = session.kind === "google" ? "Signed in with Google" : "Signed in with email";
    const ids = Object.keys(state.done).filter(k=>state.done[k]);
    const problems = ids.filter(k=>k.startsWith("p/")).length;
    $("studyCount").textContent = ids.filter(k=>!k.startsWith("p/")&&!k.startsWith("article/")).length;
    $("solveCount").textContent = problems;
    $("bestScore").textContent = state.best === null ? "—" : state.best+"/10";
  }
  async function call(path,data,token="",keepalive=false) {
    const headers = {"Content-Type":"application/json"};
    if (token) headers.Authorization = "Bearer "+token;
    const response = await fetch(api+path,{method:"POST",headers,body:JSON.stringify(data),keepalive});
    if (!response.ok) {
      const json = await response.json().catch(()=>({}));
      const e = Error(typeof json.detail === "string" ? json.detail : "Service unavailable. Try again.");
      e.status = response.status;
      throw e;
    }
    return response.json();
  }
  function savePending() {
    if (!session) return;
    if (Object.keys(session.items).length || session.best !== null) {
      try { sessionStorage.setItem("ei-pending-"+session.account, JSON.stringify({items:session.items,best:session.best,importDates:session.importDates})); } catch {}
    }
  }
  function clearSession() {
    resetReminders();
    session = null;
    state = guest();
    persist();
    $("newRecovery").hidden = true;
    $("recoveryValue").textContent = "";
    changeMode("login");
    paint();
    window.google?.accounts?.id.disableAutoSelect();
    emit("progress"); emit("account");
  }
  function expire() {
    if (!session) return;
    const auth = sharedAuth();
    savePending();
    // A delayed 401 or logout must not clear another tab's newer login.
    if (auth === undefined || sameAuth(session,auth)) writeAuth(null);
    clearSession();
    reconcileAuth();
  }
  function reconcileAuth() {
    const auth = sharedAuth();
    if (auth === undefined || sameAuth(session,auth) || (!session && !auth)) return;
    savePending();
    if (!auth) { clearSession(); return; }
    resetReminders();
    session = makeSession(auth);
    state = session.state;
    $("newRecovery").hidden = true;
    $("recoveryValue").textContent = "";
    try { sessionStorage.removeItem("ei-review-session"); } catch {}
    persist(); paint(); error("");
    emit("account"); emit("progress");
    sync();
  }
  async function sync() {
    const current = session;
    if (!current || syncing) return;
    syncing = true;
    $("syncState").textContent = "Syncing…";
    let repeat = false;
    try {
      const sent = {...current.items}, best = current.best;
      const activity = (current.activity || []).slice(0,256);
      const remote = await call("/account/progress",{items:sent,best,activity,importDates:current.importDates || {}},current.token,Object.keys(sent).length<50);
      if (current !== session) return;
      for (const [id,value] of Object.entries(sent)) {
        if (current.items[id] === value) delete current.items[id];
      }
      if (current.best === best) current.best = null;
      current.activity = (current.activity||[]).slice(activity.length);
      delete current.importDates;
      state.mockBest = remote.mockBest ?? null;
      state.reviewDates = remote.reviewDates || {};
      state.activity = remote.activity || {};
      state.ranked = remote.ranked === true;
      state.dates = remote.dates || {};
      state.done = Object.fromEntries(remote.done.map(id=>[id,1]));
      for (const [id,value] of Object.entries(current.items)) {
        if (value) state.done[id] = 1; else delete state.done[id];
      }
      state.best = current.best === null ? remote.best : Math.max(current.best,remote.best ?? 0);
      repeat = Object.keys(current.items).length || current.best !== null || current.activity.length;
      $("syncState").textContent = "Synced · "+new Date().toLocaleTimeString();
      persist(); paint(); emit("progress");
    } catch (e) {
      if (current !== session) return;
      if (e.status === 401) { expire(); error("Session expired. Sign in again."); }
      else { $("syncState").textContent = "Sync paused. Reconnect and choose Sync now."; btn.dataset.pending = "true"; }
    } finally { syncing = false; if (repeat || (session && session !== current)) sync(); }
  }
  function practice(item) {
    if (session) {
      session.activity ||= [];
      if (!session.activity.includes(item)) session.activity.push(item);
      persist(); sync();
    } else {
      const history = get(false,"ei-practice-days",{});
      const day = new Date().toISOString().slice(0,10);
      history[day] = [...new Set([...(history[day]||[]),item])];
      for (const d of Object.keys(history).sort().slice(0,-182)) delete history[d];
      try { localStorage.setItem("ei-practice-days",JSON.stringify(history)); } catch {}
    }
  }
  function update(id,value) {
    if (id && value && !session && !state.done[id]) {
      state.dates ||= {};
      state.dates[id] ||= new Date().toISOString().slice(0,10);
      try { localStorage.setItem("ei-study-days",JSON.stringify(state.dates)); } catch {}
    }
    if (id) { if (value) state.done[id]=1; else delete state.done[id]; }
    else state.best = value;
    if (!session) {
      try { localStorage.setItem(id ? "ei-done" : "ei-quiz-best",JSON.stringify(id ? state.done : value)); } catch {}
      return;
    }
    if (id) session.items[id]=value; else session.best=value;
    persist(); paint(); sync();
  }
  async function login(path,data) {
    if (authBusy || session) return;
    $("accountClose").disabled = true;
    authBusy = $("accountSubmit").disabled = true;
    error("Signing in…");
    const move = $("importGuest").checked;
    try {
      const auth = await call(path,data);
      $("googleReminders").checked=false;
      $("accountForm").reset();
      const old = guest();
      const previous = get(true,"ei-pending-"+auth.account,null);
      const items = move ? Object.fromEntries(Object.keys(old.done).filter(k=>old.done[k]).map(k=>[k,true])) : {};
      const importDates = Object.fromEntries(Object.keys(items).map(id=>[id,old.dates?.[id]||null]));
      if (previous) { Object.assign(items,previous.items); Object.assign(importDates,previous.importDates||{}); }
      state = {done:{},best:null};
      let best = move ? old.best : null;
      if (previous && previous.best !== null) best = Math.max(previous.best,best ?? 0);
      session = {token:auth.token,kind:auth.kind,account:auth.account,state,items,best,importDates};
      try { sessionStorage.removeItem("ei-pending-"+auth.account); } catch {}
      try { sessionStorage.removeItem("ei-review-session"); } catch {}
      writeAuth(credentials(session));
      persist(); paint(); error("");
      $("newRecovery").hidden = !auth.recovery;
      $("recoveryValue").textContent = auth.recovery || "";
      emit("account");
      await sync();
      if (session && move && btn.dataset.pending === "false") {
        try { localStorage.removeItem("ei-study-days"); localStorage.removeItem("ei-practice-days"); localStorage.removeItem("ei-done"); localStorage.removeItem("ei-quiz-best"); } catch {}
      }
      if (session && auth.reminderNotice) {
        $("reminderPanel").open=true;
        error(auth.reminderNotice);
      } else if (session && !auth.recovery && btn.dataset.pending === "false") dialog.close();
    } catch(e) { error(e.message); }
    finally { authBusy = $("accountSubmit").disabled = $("accountClose").disabled = false; }
  }
  async function logout() {
    if (!session) return;
    if (syncing) { error("Sync is in progress. Try again in a moment."); return; }
    if (btn.dataset.pending === "true" && !confirm("Some changes are unsynced. Sign out and discard them?")) return;
    const token = session.token;
    session.items = {}; session.best = null;
    expire();
    dialog.close();
    await call("/code/logout",{},token,true).catch(()=>{});
  }
  function changeMode(next) {
    mode = next;
    error("");
    const normal = mode==="login", reset = mode==="recover";
    $("accountTitle").textContent = normal ? "Sign in" : reset ? "Reset password" : "Create account";
    $("accountSubmit").textContent = normal ? "Sign in with email" : reset ? "Reset password" : "Create account";
    $("switchMode").textContent = normal ? "Create account" : "Back to sign in";
    $("resetMode").hidden = !normal;
    $("passwordHelp").hidden = normal;
    $("passLabel").textContent = normal ? "Password" : "New password";
    $("accountPassword").autocomplete = normal ? "current-password" : "new-password";
    $("accountPassword").value = $("recoveryInput").value = "";
    $("recoveryLabel").hidden = !reset;
    $("recoveryInput").required = reset;
    $("accountGoogle").hidden = !normal;
    $("googleRemindersLabel").hidden = !normal || !$("accountGoogle").childElementCount;
    $("googleReminders").checked=false;
  }
  async function googleLogin() {
    if (googleStarted) return;
    googleStarted = true;
    try {
      const info = await (await fetch(api+"/health",{cache:"no-store"})).json();
      if (!info.google_client_id) throw Error();
      const script = document.createElement("script");
      script.src = "https://accounts.google.com/gsi/client";
      await new Promise((resolve,reject)=>{ script.onload=resolve; script.onerror=reject; document.head.append(script); });
      google.accounts.id.initialize({client_id:info.google_client_id,callback:r=>login("/code/login",{credential:r.credential,reminders:$("googleReminders").checked})});
      $("googleRemindersLabel").hidden=mode!=="login";
      google.accounts.id.renderButton($("accountGoogle"),{theme:"outline",size:"large"});
    } catch { googleStarted=false; error("Google sign-in unavailable. Email sign-in is still available."); }
  }
  let reminderSeq=0;
  function resetReminders(){
    reminderSeq++;
    $("reminderPanel").open=false;
    $("reminderForm").reset();
    $("reminderForm").hidden=$("reminderStop").hidden=true;
    $("reminderStatus").textContent="";
    $("googleReminders").checked=false;
  }
  async function reminderAction(action){
    if(!session)return;
    const seq=++reminderSeq, current=session, payload={action};
    if(action==="subscribe")Object.assign(payload,{email:$("reminderEmail").value.trim(),name:$("reminderName").value.trim(),consent:$("reminderConsent").checked});
    const form=$("reminderForm"), stop=$("reminderStop"), msg=$("reminderStatus");
    form.hidden=stop.hidden=true;msg.textContent="Checking preferences…";
    try{
      const r=await call("/account/reminders",payload,current.token);
      if(seq!==reminderSeq||current!==session)return;
      form.reset(); form.hidden=r.status!=="Off";stop.hidden=!form.hidden;
      stop.textContent=r.status==="Subscribed"?"Unsubscribe":"Cancel request";
      msg.textContent=r.status==="Pending confirmation"?"Pending confirmation. The admin can send a confirmation link within seven days.":r.status==="Off"?"Reminders are off. Confirm your address before receiving reminders.":"Subscribed to occasional practice reminders.";
    }catch(e){
      if(seq!==reminderSeq||current!==session)return;
      msg.textContent=e.message;form.hidden=action!=="subscribe";stop.hidden=action!=="stop";
    }
  }
  $("reminderPanel").ontoggle=()=>{if($("reminderPanel").open)reminderAction("status")};
  $("reminderForm").onsubmit=e=>{e.preventDefault();reminderAction("subscribe")};
  $("reminderStop").onclick=()=>reminderAction("stop");
  function open() {
    error("");
    if (!session) {
      changeMode("login");
      const old = guest();
      $("importGuest").checked = false;
      $("importLabel").hidden = !Object.keys(old.done).length && old.best===null;
    }
    dialog.showModal();
    if (session) sync(); else googleLogin();
  }
  $("accountForm").onsubmit = e => {
    e.preventDefault();
    login("/account/password",{action:mode,email:$("accountEmail").value.trim(),password:$("accountPassword").value,recovery:$("recoveryInput").value});
  };
  $("accountClose").onclick=()=>dialog.close();
  dialog.oncancel=e=>{ if (authBusy) e.preventDefault(); };
  dialog.onclose=()=>{resetReminders(); $("accountPassword").value=$("recoveryInput").value=""; $("recoveryValue").textContent=""; $("newRecovery").hidden=true; };
  $("switchMode").onclick=()=>changeMode(mode==="login"?"register":"login");
  $("resetMode").onclick=()=>changeMode("recover");
  $("accountLogout").onclick=logout;
  $("syncNow").onclick=sync;
  btn.onclick=open;
  window.eiAccount={practice,studySnapshot:()=>session ? state : guest(),studyScope:()=>session ? 'user-'+session.account : 'guest',read:()=>state,mark:update,score:v=>update(null,v),token:()=>session?.token || "",open,logout,expire};
  persist();
  paint();
  sync();
  window.addEventListener("storage",e=>{
    if (e.storageArea === localStorage && (e.key === authKey || e.key === null)) {
      if (e.key === null && sharedAuth() === undefined) {
        savePending();
        if (session) clearSession();
      } else reconcileAuth();
    }
  });
  window.addEventListener("online",()=>{reconcileAuth();sync();});
  window.addEventListener("pageshow",e=>{if(e.persisted) location.reload();});
  document.addEventListener("visibilitychange",()=>{if(!document.hidden){reconcileAuth();sync();}});
})();
