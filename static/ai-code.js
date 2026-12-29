(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const panel = $("ai-code-panel");
  if (!panel) return;
  const api = panel.dataset.api.replace(/\/$/, "");
  const status = $("ai-code-status"), output = $("ai-code-result");
  const submit = $("ai-code-submit"), unlock = $("ai-unlock");
  let token = "", test = null, busy = false, ready = false, initializing, reviewRequested = false;
  const say = message => { status.textContent = message; };
  const languageName = lang => lang === "cpp" ? "C++" : "C";
  function matches(snapshot) {
    return snapshot && snapshot.code === $("code").value && snapshot.language === $("codeLang").value;
  }
  function observations() {
    return matches(test) ? (test.status + "\n" + test.output).trim() : "No test run for this code and language.";
  }
  function updateTests() {
    $("ai-current").textContent = observations();
    if (!output.hidden) say("The review below refers to the saved submission.");
  }
  const rankNote = $("rank-note");
  let rankEnabled;
  function rankLabel() {
    const enabled = window.eiAccount.read().ranked === true;
    if (rankEnabled === enabled) return;
    rankEnabled = enabled;
    rankNote.textContent = enabled ? "Leaderboard on. Passing submissions are automatically reviewed by OpenAI." : "";
  }
  document.addEventListener("ei:progress",rankLabel);
  document.addEventListener("ei:account",rankLabel);
  rankLabel();
  let ranking = null;
  async function scorePass(run) {
    const user = window.eiAccount, active = user.token();
    if (!active || run.sample || run.status !== "✓ All tests passed" ||
        run.scope !== user.studyScope() || !user.read().ranked) return;
    const payload = {
      consent:true, automatic:true, item:panel.dataset.item, title:panel.dataset.title,
      problem:$("t-problem").textContent.trim().slice(0,12000),
      language:run.language, code:run.code,
      reference:$("solsrc"+(run.language==="cpp"?"-cpp":"")).value.slice(0,16000),
      test_observation:(run.status+"\n"+run.output).trim().slice(0,4000)
    };
    rankNote.textContent = "Tests passed. Checking leaderboard points…";
    const previous = ranking;
    if (previous) await previous.catch(()=>{});
    if (active !== user.token()) return;
    try {
      const raw=JSON.stringify(payload);
      const res=await fetch(api+"/code/evaluate",{method:"POST",headers:{"Content-Type":"application/json",Authorization:"Bearer "+active},
        body:raw,keepalive:new Blob([raw]).size<60000});
      const result=await res.json();
      if(!res.ok || typeof result.rankPoints!=="number") throw Error();
      if(active===user.token() && test===run){
        rankNote.textContent="Best AI points for this problem: "+result.rankPoints.toFixed(1)+" / 10.";
        if(token===active && ready && !busy) request("/code/history").then(info=>{if(token===active)account(info)}).catch(()=>{});
      }
    } catch {
      if(active===user.token() && test===run) rankNote.textContent="AI points pending. Run tests again or choose AI review to retry.";
    }
  }
  document.addEventListener("ei:tests-complete", event => {
    test = event.detail;
    ranking = scorePass(test);
    $("ai-run-btn").disabled = false;
    updateTests();
  });
  $("code").addEventListener("input", updateTests);
  $("codeLang").addEventListener("change", updateTests);
  for (const id of ["resetCode","loadSol"]) $(id)?.addEventListener("click", () => setTimeout(updateTests));
  $("runCode").addEventListener("click", () => {
    $("ai-current").textContent = "Compiling and running…";
    $("ai-run-btn").disabled = true;
  });
  $("ai-run-btn").onclick = () => $("runCode").click();
  const tab = document.querySelector('[data-tab="t-ai"]');
  $("ai-code-open").onclick = () => { tab?.click(); requestReview(); };
  function signOut() {
    token = "";
    try { sessionStorage.removeItem("ei-review-session"); } catch {}
    $("ai-list").replaceChildren();
    $("ai-access").hidden = false;
    $("ai-account").hidden = output.hidden = true;
    $("ai-corrected").hidden = true;
    $("ai-corrected-code").textContent = "";
    for (const id of ["snapshot","code-test","code-strengths","code-issues","code-improvements"])
      $("ai-" + id).textContent = "";

    ready = false;
    submit.disabled = true;
    $("ai-quota").textContent = "";
    $("ai-save-note").textContent = "Guest submissions are not saved in review history.";
    say("Signed out.");
  }
  async function request(path, data) {
    const active = token;
    const headers = {};
    if (token) headers.Authorization = "Bearer " + token;
    if (data) headers["Content-Type"] = "application/json";
    const r = await fetch(api + path, {headers, cache:"no-store", method:data ? "POST" : "GET",
      body:data ? JSON.stringify(data) : undefined});
    if (active !== token) throw Error("Account changed. Try again.");
    if (r.status === 401) { if (token && token === window.eiAccount.token()) window.eiAccount.expire(); signOut(); }
    if (path === "/code/evaluate" && r.status >= 500)
      throw Object.assign(Error("AI review unavailable."), {reviewUnavailable:true});
    const value = await r.json();
    if (!r.ok) throw Error(value.detail || "Request failed. Try again.");
    return value;
  }
  async function perform(action) {
    if (busy) return;
    busy = submit.disabled = unlock.disabled = $("ai-clear").disabled = $("ai-logout").disabled = true;
    try { await action(); }
    catch (error) { say(error.message || "Could not reach the review service."); }
    finally {
      busy = unlock.disabled = $("ai-clear").disabled = $("ai-logout").disabled = false;
      submit.disabled = !ready;
    }
  }
  function render(review, code, tests, title) {
    const fallback = !review;
    for (const el of output.querySelectorAll(".ai-quick-score, .ai-quick-feedback, details"))
      el.hidden = fallback;
    $("ai-corrected").querySelector("h3").textContent = fallback ? "Reference solution" : "Suggested code";
    $("ai-corrected").querySelector(".ai-muted").textContent = fallback
      ? "From the problem’s solution. Run tests to verify." : "AI suggestion — run tests to verify.";
    if (fallback) {
      $("ai-corrected-code").textContent = code;
      $("ai-copy-corrected").textContent = "Copy code";
      $("ai-corrected").hidden = output.hidden = false;
      return;
    }
    $("ai-reviewed-title").textContent = title;
    $("ai-snapshot").textContent = code;
    $("ai-code-test").textContent = tests;
    $("ai-code-total").textContent = review.total + "/100";
    for (const k of ["correctness","complexity","edge_cases","code_quality"]) {
      $("ai-bar-" + k).value = review[k];
      $("ai-val-" + k).textContent = review[k];
    }
    for (const k of ["strengths","issues","improvements"]) $("ai-code-" + k).textContent = review[k];
    $("ai-code-time").textContent = review.time_complexity;
    $("ai-code-space").textContent = review.space_complexity;
    const corrected = typeof review.corrected_code === "string" ? review.corrected_code.trim() : "";
    $("ai-corrected-code").textContent = corrected;
    $("ai-corrected").hidden = !corrected;
    $("ai-copy-corrected").textContent = "Copy code";
    output.hidden = false;
  }
  $("ai-copy-corrected").onclick = async () => {
    try { await navigator.clipboard.writeText($("ai-corrected-code").textContent); $("ai-copy-corrected").textContent = "Copied"; }
    catch { say("Could not copy automatically. Select and copy the suggested code."); }
  };
  function showQuota(info) {
    $("ai-quota").textContent = info.limit === null ? "Unlimited free code reviews · no daily limit." : info.remaining + " of " + info.limit + " reviews left today (server limit).";
  }
  function account(info) {
    ready = true;
    $("ai-save-note").textContent = "Signed-in submissions and feedback are saved for up to 30 days.";
    $("ai-access").hidden = true;
    $("ai-account").hidden = false;
    $("ai-user").textContent = info.kind === "google" ? "Signed in with Google" : info.kind === "email" ? "Signed in with email" : "Private beta";
    showQuota(info);
    $("ai-count").textContent = "(" + info.items.length + ")";
    $("ai-list").replaceChildren();
    $("ai-clear").hidden = !info.items.length;
    for (const item of info.items) {
      const button = document.createElement("button");
      const label = item.title + " · " + languageName(item.language);
      button.textContent = item.total + "/100 · " + label + " · " + new Date(item.created*1000).toLocaleString();
      button.onclick = () => perform(async () => {
        const detail = await request("/code/history/" + item.id);
        render(detail.review, detail.code, detail.tests, label);
        $("ai-history").open = false;
        say("Saved review. Your editor is unchanged.");
        output.scrollIntoView({block:"nearest"});
      });
      $("ai-list").append(button);
    }
  }
  function login(data) {
    return perform(async () => {
      say("Signing in…");
      const info = await request("/code/login", data);
      token = info.token;
      try { sessionStorage.setItem("ei-review-session", token); } catch {}
      account(info);
      say("Ready to review your code.");
    });
  }
  $("ai-login").onsubmit = event => {
    event.preventDefault();
    const invite = $("ai-code-invite").value;
    $("ai-code-invite").value = "";
    try {
      const device = localStorage.getItem("ei-review-device") || crypto.randomUUID();
      localStorage.setItem("ei-review-device", device);
      login({invite, device});
    } catch { say("Enable browser storage to use invite history."); }
  };
  $("ai-logout").onclick = () => perform(async () => {
    if (window.eiAccount.token()) return window.eiAccount.logout();
    try { await request("/code/logout", {}); } finally { signOut(); await start(); }
  });
  $("ai-clear").onclick = () => {
    if (!confirm("Delete all saved reviews and code for this account? This cannot be undone.")) return;
    perform(async () => {
      account(await request("/code/clear", {}));
      output.hidden = true;
      say("History deleted.");
    });
  };
  async function requestReview() {
    if (reviewRequested || (busy && ready)) return;
    if (ranking) await ranking;
    if (reviewRequested || busy && ready) return;
    const code = $("code").value, language = $("codeLang").value;
    const title = panel.dataset.title, tests = observations().slice(0,4000);
    const reference = $("solsrc" + (language === "cpp" ? "-cpp" : "")).value;
    const showReference = () => {
      say("AI review unavailable. Showing the " + languageName(language) + " reference solution.");
      render(null, reference);
      output.scrollIntoView({block:"nearest"});
    };
    reviewRequested = true;
    $("ai-code-open").disabled = true;
    try {
      if (!ready) {
        say("Connecting to the review service…");
        await initializing;
      }
      if (!ready) return reference.trim() ? showReference() : say("Review service unavailable. Please try again.");
      if (busy) return say("Please finish the current account action, then try again.");
      await perform(async () => {
        output.hidden = true;
        say("Reviewing your code…");
        let result;
        try {
          result = await request("/code/evaluate", {
            consent:true, problem:$("t-problem").textContent.trim().slice(0,12000),
            item: matches(test) && !test.sample ? panel.dataset.item : "", title, code, language, reference:reference.slice(0,16000), test_observation:tests
          });
        } catch (error) {
          if (reference.trim() && (error.reviewUnavailable || error instanceof TypeError)) return showReference();
          throw error;
        }
        if (typeof result.rankPoints==="number") rankNote.textContent="Best AI points for this problem: "+result.rankPoints.toFixed(1)+" / 10.";
        render(result,code,tests,title + " · " + languageName(language));
        say((result.cached ? "Saved review." : "Review complete.") +
          (matches({code,language}) ? "" : " The editor has changed since submission."));
        if (token) account(await request("/code/history"));
        else showQuota({remaining:result.remaining, limit:result.remaining === null ? null : 10});
        output.scrollIntoView({block:"nearest"});
      });
    } finally {
      reviewRequested = false;
      $("ai-code-open").disabled = false;
    }
  }
  $("ai-code-form").onsubmit = event => { event.preventDefault(); requestReview(); };
  $("ai-site-login").onclick = () => window.eiAccount.open();
  async function start() {
    if (!api.startsWith("https://")) return say("AI evaluation unavailable.");
    const info = await request("/health");
    if (!info.ready || info.reviews_version !== 2) return say("Review service unavailable. Please try later.");
    unlock.disabled = false;

    token = window.eiAccount.token();
    if (!token) {
      try { token = sessionStorage.getItem("ei-review-session") || ""; } catch {}
    }
    if (!token) {
      const quota = await request("/code/quota");
      showQuota(quota);
      ready = true;
      submit.disabled = busy;
      say("Ready for guest review. No sign-in required.");
      return;
    }
    await perform(async () => {
      const active = token;
      const info = await request("/code/history");
      if (active === token) { account(info); say("Ready to review your code."); }
    });
  }
  function reloadAccount() {
    signOut();
    initializing = start().catch(() => say("Review service unavailable. You can still run tests."));
  }
  document.addEventListener("ei:account", reloadAccount);
  initializing = start().catch(() => say("Review service unavailable. You can still run tests."));
})();
