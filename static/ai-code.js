(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const panel = $("ai-code-panel");
  if (!panel) return;
  const api = panel.dataset.api.replace(/\/$/, "");
  const status = $("ai-code-status"), output = $("ai-code-result");
  const submit = $("ai-code-submit"), unlock = $("ai-unlock");
  let token = "", test = null, googleClient = "", busy = false;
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
  document.addEventListener("ei:tests-complete", event => {
    test = event.detail;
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
  $("ai-code-open").onclick = () => tab?.click();
  function signOut() {
    token = "";
    try { sessionStorage.removeItem("ei-review-session"); } catch {}
    $("ai-code-consent").checked = false;
    $("ai-list").replaceChildren();
    $("ai-access").hidden = false;
    $("ai-account").hidden = output.hidden = true;
    for (const id of ["snapshot","code-test","code-strengths","code-issues","code-improvements"])
      $("ai-" + id).textContent = "";
    window.google?.accounts.id.disableAutoSelect();
    say("Signed out.");
  }
  async function request(path, data) {
    const headers = {};
    if (token) headers.Authorization = "Bearer " + token;
    if (data) headers["Content-Type"] = "application/json";
    const r = await fetch(api + path, {headers, cache:"no-store", method:data ? "POST" : "GET",
      body:data ? JSON.stringify(data) : undefined});
    if (r.status === 401) signOut();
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
      submit.disabled = !token;
    }
  }
  function render(review, code, tests, title) {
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
    output.hidden = false;
  }
  function account(info) {
    $("ai-access").hidden = true;
    $("ai-account").hidden = false;
    $("ai-user").textContent = info.kind === "google" ? "Signed in with Google" : "Private beta · shared invite allowance";
    $("ai-quota").textContent = info.remaining + " of 3 free reviews left today. Resets at 00:00 UTC. Saved matches are free.";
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
    try { await request("/code/logout", {}); } finally { signOut(); }
  });
  $("ai-clear").onclick = () => {
    if (!confirm("Delete all saved reviews and code for this account? This cannot be undone.")) return;
    perform(async () => {
      account(await request("/code/clear", {}));
      output.hidden = true;
      say("History deleted. Today's allowance is unchanged.");
    });
  };
  $("ai-code-form").onsubmit = event => {
    event.preventDefault();
    if (!token || submit.disabled) return;
    const code = $("code").value, language = $("codeLang").value;
    const title = panel.dataset.title, tests = observations().slice(0,4000);
    const reference = $("solsrc" + (language === "cpp" ? "-cpp" : "")).value;
    perform(async () => {
      output.hidden = true;
      say("Evaluating your submission…");
      const result = await request("/code/evaluate", {
        consent:$("ai-code-consent").checked, problem:$("t-problem").textContent.trim().slice(0,12000),
        title, code, language, reference:reference.slice(0,16000), test_observation:tests
      });
      render(result,code,tests,title + " · " + languageName(language));
      say((result.cached ? "Saved match. No review used." : "Review complete.") +
        (matches({code,language}) ? "" : " The editor has changed since submission."));
      account(await request("/code/history"));
    });
  };
  function showGoogle() {
    if (!googleClient || $("ai-google").dataset.loading) return;
    $("ai-google").dataset.loading = "1";
    const script = document.createElement("script");
    script.src = "https://accounts.google.com/gsi/client";
    script.onload = () => {
      google.accounts.id.initialize({client_id:googleClient, callback:r => login({credential:r.credential})});
      google.accounts.id.renderButton($("ai-google"), {theme:"outline",size:"large"});
    };
    script.onerror = () => say("Google sign-in could not load. Check your browser settings.");
    document.head.append(script);
  }
  tab?.addEventListener("click", showGoogle);
  async function start() {
    if (!api.startsWith("https://")) return say("AI evaluation unavailable.");
    const info = await request("/health");
    if (!info.ready || info.reviews_version !== 2) return say("Review service unavailable. Please try later.");
    googleClient = info.google_client_id;
    if (panel.offsetWidth) showGoogle();
    unlock.disabled = false;
    say(googleClient ? "Sign in for three free reviews daily." : "Enter your private beta invite to review code.");
    try { token = sessionStorage.getItem("ei-review-session") || ""; } catch {}
    if (token) await perform(async () => { account(await request("/code/history")); say("Ready to review your code."); });
  }
  start().catch(() => say("Review service unavailable. You can still run tests."));
})();
