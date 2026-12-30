(function () {
  "use strict";
  var root = document.body.dataset.root || "";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- storage (safe) ---------- */
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  var accountSync = window.eiAccount;
  var done = accountSync ? accountSync.read().done : store.get("ei-done", {});
  document.addEventListener("ei:progress", function () {
    var state = accountSync.read();
    done = state.done;
    if (qd) { best = state.best; $("#quizBest").textContent = best !== null ? "Best score: " + best + " / 10" : ""; }
    refresh();
  });
  function isDone(id) { return !!done[id]; }
  function toggle(id) { if (done[id]) delete done[id]; else done[id] = 1; if (accountSync) accountSync.mark(id, !!done[id]); else store.set("ei-done", done); refresh(); }

  /* ---------- theme & menu ---------- */
  $("#themeBtn").addEventListener("click", function () {
    var d = document.documentElement.classList.toggle("dark");
    try { localStorage.setItem("theme", d ? "dark" : "light"); } catch (e) {}
  });
  $("#menuBtn").addEventListener("click", function () { $("#nav").classList.toggle("open"); });

  /* ---------- progress ---------- */
  function refresh() {
    $$("[data-id]").forEach(function (el) {
      var on = isDone(el.dataset.id);
      if (el.classList.contains("mark")) {
        el.classList.toggle("is", on);
        if (!el.dataset.label) el.dataset.label = el.textContent;
        el.textContent = on ? "✓ Done" : el.dataset.label;
      } else el.classList.toggle("done", on);
    });
    $$("[data-topic]").forEach(function (el) {
      var topics = el.dataset.topic.split(" "), total = +el.dataset.total, n = 0;
      for (var k in done) if (topics.indexOf(k.split("/")[0]) !== -1) n++;
      if (el.classList.contains("prog-bar")) el.style.width = (100 * n / total) + "%";
      else el.textContent = n + " / " + total + " done";
    });
    applyBank && applyBank();
    if ($("#priorityFilters") || $(".filters[data-target] .f.on[data-f=todo]")) applyTopicFilters();
  }
  document.addEventListener("click", function (e) {
    var m = e.target.closest(".mark");
    if (m) { e.preventDefault(); toggle(m.dataset.id); return; }
    var t = e.target.closest(".tick");
    if (t) { e.preventDefault(); toggle(t.closest(".qa").dataset.id); }
  });

  /* ---------- topic filters ---------- */
  function applyTopicFilters() {
    var active = $(".filters[data-target] .f.on");
    var f = active ? active.dataset.f : "all";
    var ranks = $$("#priorityFilters input:checked").map(function (box) { return box.value; });
    var rows = $$(".qa"), count = 0;
    rows.forEach(function (q) {
      var matches = f === "all" || q.dataset.d === f || (f === "todo" && !isDone(q.dataset.id));
      var show = matches && (!ranks.length || ranks.indexOf(q.dataset.priority) !== -1);
      q.classList.toggle("hidden", !show);
      if (show) {
        count++;
        if (q.dataset.priority) {
          var number = $("summary .num", q);
          if (number) number.textContent = String(count).padStart(2, "0");
        }
      }
    });
    var status = $("#priorityCount");
    if (status) status.textContent = count ? count + " of " + rows.length + " questions" : "No matches. Select All to reset.";
  }
  $$("#priorityFilters input").forEach(function (box) {
    box.addEventListener("change", applyTopicFilters);
  });
  $$(".filters[data-target] .f").forEach(function (b) {
    b.addEventListener("click", function () {
      $$(".filters[data-target] .f").forEach(function (x) { x.classList.remove("on"); });
      b.classList.add("on");
      if (b.dataset.f === "all") {
        $$("#priorityFilters input").forEach(function (box) { box.checked = false; });
      }
      applyTopicFilters();
    });
  });
  var ex = $("#expandAll");
  if (ex) ex.addEventListener("click", function () {
    var open = ex.textContent === "Expand all";
    $$(".qa").forEach(function (q) { q.open = open; });
    ex.textContent = open ? "Collapse all" : "Expand all";
  });
  if (location.hash) { var h = document.getElementById(location.hash.slice(1)); if (h && h.tagName === "DETAILS") h.open = true; }

  /* ---------- bank / problem table filters ---------- */
  function mountBank(bank) {
    var qi = $("#bankQ"), ti = $("#bankT"), di = $("#bankD"), hd = $("#bankTodo");
    var pi = $("#bankP"), reset = $("#bankReset");
    var params = new URLSearchParams(location.search);
    if (params.get("q")) qi.value = params.get("q");
    if (params.get("topic") && Array.from(ti.options).some(function (o) { return o.value === params.get("topic"); })) ti.value = params.get("topic");
    if (pi && /^[123]$/.test(params.get("priority") || "")) pi.value = params.get("priority");
    if (/^[EMH]$/.test(params.get("difficulty") || "")) di.value = params.get("difficulty");
    var rows = $$("tbody tr[data-id]", bank);
    var groups = $$("tbody[data-practice-topic]", bank);
    var topicButtons = $$(".practice-topics [data-bank-topic]");
    topicButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        ti.value = button.dataset.bankTopic;
        apply();
        if (bank.getBoundingClientRect().top < 70) bank.scrollIntoView({block: "start"});
      });
    });
    function apply() {
      topicButtons.forEach(function (button) {
        button.setAttribute("aria-pressed", String(button.dataset.bankTopic === ti.value));
      });
      var q = qi.value.trim().toLowerCase(), t = ti.value, d = di.value, p = pi ? pi.value : "", n = 0;
      rows.forEach(function (r) {
        var serial = groups.length ? $(".n", r) : null;
        // Search the problem title, not the changing serial number.
        var searchable = serial ? $("a", r).textContent : r.textContent;
        var ok = (!q || searchable.toLowerCase().indexOf(q) >= 0) && (!t || r.dataset.t === t) &&
          (!d || r.dataset.d === d) && (!p || r.dataset.priority === p) && (!hd.checked || !isDone(r.dataset.id));
        r.classList.toggle("hidden", !ok);
        if (ok) {
          n++;
          if (serial) serial.textContent = String(n);
        }
      });
      groups.forEach(function (group) {
        var items = $$("tr[data-id]", group);
        var visible = items.filter(function (r) { return !r.classList.contains("hidden"); }).length;
        group.hidden = !visible;
        var count = $("[data-group-count]", group);
        if (count) count.textContent = visible === items.length ? items.length + " questions" : visible + " / " + items.length + " questions";
      });
      var dn = rows.filter(function (r) { return isDone(r.dataset.id); }).length;
      $("#bankCount").textContent = n + " shown · " + dn + " / " + rows.length + " done";
      if ($("#practiceEmpty")) $("#practiceEmpty").hidden = n !== 0;
      if ($("#practiceProgress")) {
        $("#practiceSolved").textContent = dn + " / " + rows.length;
        $("#practiceProgress").value = dn;
        ["E","M","H"].forEach(function (level) {
          $("#practice" + level).textContent = rows.filter(function (r) { return r.dataset.d === level && isDone(r.dataset.id); }).length;
        });
        var visibleRows = rows.filter(function (r) { return !r.classList.contains("hidden"); });
        var next = visibleRows.find(function (r) { return !isDone(r.dataset.id); }) || visibleRows[0];
        var cta = $("#continuePractice");
        if (next) {
          cta.href = $("a", next).href;
          cta.hidden = false;
          cta.textContent = isDone(next.dataset.id) ? "Review problems →" : (dn ? "Continue practicing →" : "Start practicing →");
        } else cta.hidden = true;
      }
    }
    [qi, ti, di, hd, pi].filter(Boolean).forEach(function (el) { el.addEventListener("input", apply); el.addEventListener("change", apply); });
    if (reset) reset.addEventListener("click", function () {
      qi.value = ti.value = di.value = "";
      if (pi) pi.value = "";
      hd.checked = false;
      apply();
    });
    return apply;
  }
  var bank = $("#bank");
  var applyBank = bank ? mountBank(bank) : null;

  /* ---------- search ---------- */
  var pop = $("#searchPop"), inp = $("#searchInput"), res = $("#searchResults"), idx = null, sel = 0;
  function openSearch() {
    pop.hidden = false; inp.focus();
    if (!idx) fetch(root + "static/search.json").then(function (r) { return r.json(); }).then(function (d) { idx = d; run(); }).catch(function () {
      res.innerHTML = '<div class="empty">Search index could not be loaded.</div>';
    });
  }
  function closeSearch() { pop.hidden = true; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function run() {
    if (!idx) return;
    var q = inp.value.trim().toLowerCase();
    if (!q) { res.innerHTML = '<div class="empty">Type to search ' + idx.length + ' questions, problems and articles. Try “volatile”, “I2C”, “spinlock”.</div>'; return; }
    var words = q.split(/\s+/), out = [];
    idx.forEach(function (it) {
      var t = it.t.toLowerCase(), x = it.x.toLowerCase(), s = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        if (t.indexOf(w) >= 0) s += 10; else if (x.indexOf(w) >= 0 || it.s.toLowerCase().indexOf(w) >= 0) s += 2; else { s = 0; break; }
      }
      if (s) out.push([s, it]);
    });
    out.sort(function (a, b) { return b[0] - a[0]; });
    sel = 0;
    res.innerHTML = out.length ? out.slice(0, 30).map(function (o, i) {
      return '<a href="' + root + o[1].u + '"' + (i === 0 ? ' class="sel"' : "") + ">" + esc(o[1].t) + "<small>" + esc(o[1].s) + "</small></a>";
    }).join("") : '<div class="empty">No results for “' + esc(q) + '”.</div>';
  }
  $("#searchBtn").addEventListener("click", openSearch);
  inp.addEventListener("input", run);
  pop.addEventListener("click", function (e) { if (e.target === pop) closeSearch(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); openSearch(); }
    if (pop.hidden) return;
    var links = $$("a", res);
    if (e.key === "Escape") closeSearch();
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault(); if (!links.length) return;
      links[sel] && links[sel].classList.remove("sel");
      sel = (sel + (e.key === "ArrowDown" ? 1 : links.length - 1)) % links.length;
      links[sel].classList.add("sel"); links[sel].scrollIntoView({ block: "nearest" });
    }
    if (e.key === "Enter" && links[sel]) location.href = links[sel].href;
  });

  /* Recover old combined-exercise drafts without merging them into new problems. */
  var legacyBitDraft = $("#legacyBitDraft");
  if (legacyBitDraft) {
    ["", ":cpp"].forEach(function (suffix) {
      var old = store.get("ei-code2:" + location.pathname + suffix, null);
      if (typeof old !== "string") return;
      var heading = document.createElement("h3");
      heading.textContent = suffix ? "C++ draft" : "C draft";
      var draft = document.createElement("textarea");
      draft.value = old; draft.readOnly = true; draft.rows = 12; draft.style.width = "100%";
      draft.setAttribute("aria-label", heading.textContent);
      $("#legacyBitDrafts").append(heading, draft);
      legacyBitDraft.hidden = false;
    });
  }

  /* ---------- problem editor ---------- */
  var code = $("#code");
  if (code) {
    var baseKey = "ei-code2:" + location.pathname;
    var gutter = $("#gutter"), outText = $("#outText"), outStatus = $("#outStatus"), out = $("#out");
    var langSelect = $("#codeLang"), language = "c";
    var solutionSelect = $("#solutionLang"), solutionLanguage = "c";
    function restoreSolutionLanguage(next) {
      solutionLanguage = next === "cpp" && $("#solsrc-cpp") ? "cpp" : "c";
      if (solutionSelect) solutionSelect.value = solutionLanguage;
      if ($("#solution-c")) $("#solution-c").hidden = solutionLanguage !== "c";
      if ($("#solution-cpp")) $("#solution-cpp").hidden = solutionLanguage !== "cpp";
    }
    function selectedSolution() {
      return $("#solsrc" + (solutionLanguage === "cpp" ? "-cpp" : "")).value;
    }
    var configs = {
      c: { compiler: "cg132", lang: "c", standard: "gnu11", file: "solution.c", command: "gcc", suffix: "" },
      cpp: { compiler: "g132", lang: "c++", standard: "gnu++17", file: "solution.cpp", command: "g++", suffix: "-cpp" }
    };
    function key() { return baseKey + (language === "cpp" ? ":cpp" : ""); }
    function source(id) { return $("#" + id + configs[language].suffix).value; }
    function starterFingerprint(value) {
      // Ignore formatting and generated guidance only, not arbitrary user comments or changes.
      return value.replace(/^[ \t]*\/\/ Write your (?:code|macro implementation) here\.?[ \t]*$/gm, "")
        .replace(/\/\* Provided helper: reverse (?:an array segment|a character range)\. \*\//g, "")
        .replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[^\S\r\n]+|[\r\n]+/g, function (token) {
          return /^["']/.test(token) ? token : "";
        });
    }
    function restoreLanguage(next) {
      language = next === "cpp" && $("#starter-cpp") ? "cpp" : "c";
      if (langSelect) langSelect.value = language;
      var starter = source("starter");
      var saved = store.get(key(), null);
      if (typeof saved === "string" && starterFingerprint(saved) === starterFingerprint(starter)) {
        // Upgrade an untouched old template without discarding edited solutions.
        saved = null;
        store.set(key(), null);
      }
      if (editorAssist) editorAssist.close();
      code.value = typeof saved === "string" ? saved : starter;
      if ($("#codeFile")) $("#codeFile").textContent = configs[language].file;
      renderCases();
      lines();
      position();
      show("", "Press Run tests to compile and execute.", "");
    }

    var caseNodes;
    var PUBLIC_CASE_LIMIT = 0;
    function updateCaseVisibility() {
      var cases = Object.keys(caseNodes || {}).map(function (k) { return caseNodes[k]; });
      var hidden = cases.filter(function (c) { return !c.isPublic; });
      var revealed = hidden.filter(function (c) { return c.failed; });
      var notice = $("#hiddenCaseNote");
      if (notice) {
        notice.hidden = true;
        notice.textContent = hidden.length + " hidden check" + (hidden.length === 1 ? "" : "s") +
          (revealed.length ? " · " + revealed.length + " failed and revealed" : " · revealed only on failure");
      }
    }
    function initialCaseCount() {
      var total = Object.keys(caseNodes || {}).length;
      return total + " hidden checks";
    }
    function renderCases() {
      var panel = $("#testCases");
      if (!panel) return;
      panel.textContent = "";
      caseNodes = Object.create(null);
      var count = 0;
      source("tests").split("\n").forEach(function (line, i) {
        if (!/\bCHECK\s*\(/.test(line) || /^\s*#/.test(line)) return;
        var card = document.createElement("div"), heading = document.createElement("div"), title = document.createElement("span"), status = document.createElement("span"), expr = document.createElement("code");
        card.className = "case-card"; heading.className = "case-heading"; title.textContent = "Case " + (++count) + " · line " + (i + 1);
        status.className = "case-state"; status.textContent = "Not run";
        expr.textContent = line.trim(); heading.append(title, status); card.append(heading, expr); panel.append(card);
        var isPublic = count <= PUBLIC_CASE_LIMIT;
        card.hidden = !isPublic;
        caseNodes[i + 1] = { card: card, status: status, isPublic: isPublic, failed: false };
      });
      $("#testCount").textContent = initialCaseCount();
      updateCaseVisibility();
      if (!count) panel.textContent = "No individual checks available for this problem.";
    }
    function setCaseState(state) {
      Object.keys(caseNodes || {}).forEach(function (k) {
        var c = caseNodes[k]; c.card.className = "case-card"; c.status.textContent = state;
        c.failed = false; c.card.hidden = !c.isPublic;
      });
      updateCaseVisibility();
    }
    function instrument(harness, cfg) {
      // Collect counts by source line, including repeated assertions inside loops.
      var print = language === "cpp" ? "std::printf" : "printf";
      var n = harness.split("\n").length + 2;
      var macro = /^#define CHECK\(c\).*$/m;
      var finish = /^(\s*)((?:std::)?puts\(fails \? "Some tests failed" : "All tests passed"\);)/m;
      if (!macro.test(harness) || !finish.test(harness)) return harness;
      return "static unsigned ei_pass_counts[" + n + "], ei_fail_counts[" + n + "];\n#line 1 \"test_harness\"\n" +
        harness.replace(macro, function () {
          return "#define CHECK(c) do { if (!(c)) { ++ei_fail_counts[__LINE__]; " + print + "(\"FAIL line %d: %s\\n\", __LINE__, #c); fails++; } else { ++ei_pass_counts[__LINE__]; } } while (0)";
        }).replace(finish, function (_, ws, end) {
          return ws + "for (unsigned ei_i=1; ei_i<" + n + "; ++ei_i) if (ei_pass_counts[ei_i] || ei_fail_counts[ei_i]) " + print + "(\"EI_RESULT %u %u %u\\n\", ei_i, ei_pass_counts[ei_i], ei_fail_counts[ei_i]);\n    " + end;
        });
    }
    function readCaseResults(stdout) {
      var passed = 0, failed = 0, reported = 0;
      // A failing CHECK may be printed before an early exit or timeout.
      stdout.replace(/^FAIL line (\d+):[^\r\n]*/gm, function (message, line) {
        var c = caseNodes && caseNodes[line];
        if (c) {
          c.failed = true; c.card.hidden = true;
          c.card.className = "case-card case-fail"; c.status.textContent = "Failed";
        }
        return message;
      });
      var clean = stdout.replace(/^EI_RESULT (\d+) (\d+) (\d+)\r?$/gm, function (_, line, ok, bad) {
        var c = caseNodes && caseNodes[line];
        if (c) {
          passed += +ok; failed += +bad; reported++;
          c.failed = +bad > 0;
          c.card.hidden = true;
          c.card.className = "case-card " + (c.failed ? "case-fail" : "case-pass");
          c.status.textContent = c.failed ? "Failed · " + bad + " / " + (+ok + +bad) : "Passed" + (+ok > 1 ? " × " + ok : "");
        }
        return "";
      }).replace(/\n{3,}/g, "\n\n").trim();
      if (reported) $("#testCount").textContent = passed + " passed · " + failed + " failed (assertions)";
      updateCaseVisibility();
      return clean.replace(/^FAIL line \d+:[^\r\n]*/gm, "").replace(/\n{3,}/g, "\n\n").trim();
    }
    function position() {
      var prefix = code.value.slice(0, code.selectionStart).split("\n");
      if ($("#editorPosition")) $("#editorPosition").textContent = "Ln " + prefix.length + ", Col " + (prefix[prefix.length - 1].length + 1);
    }
    function lines() {
      var n = code.value.split("\n").length, s = "";
      for (var i = 1; i <= n; i++) s += i + "\n";
      gutter.textContent = s;
      var h = $("#codeHighlight");
      if (h) {
        var lex = /\/\/[^\n]*|\/\*[\s\S]*?(?:\*\/|$)|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|^[ \t]*#[^\n]*|\b(?:if|else|for|while|do|switch|case|break|continue|return|sizeof|typedef|struct|union|enum|static|const|volatile|extern|inline|unsigned|signed|void|char|short|int|long|float|double|bool|true|false|class|namespace|template|auto|nullptr|using|new|delete|uint\d+_t|int\d+_t|size_t|NULL)\b|\b(?:0[xX][\da-fA-F]+|\d+(?:\.\d+)?)[uUlLfF]*\b/gm;
        var output = "", at = 0;
        code.value.replace(lex, function (token, offset) {
          output += esc(code.value.slice(at, offset));
          var kind = /^\/[/*]/.test(token) ? "comment" : /^["']/.test(token) ? "string" : /^\s*#/.test(token) ? "directive" : /^\d/.test(token) ? "number" : "keyword";
          output += '<span class="syn-' + kind + '">' + esc(token) + "</span>";
          at = offset + token.length; return token;
        });
        h.innerHTML = output + esc(code.value.slice(at)) + "\n";
        code.classList.add("highlighted");
        h.scrollTop = code.scrollTop; h.scrollLeft = code.scrollLeft;
      }
      gutter.scrollTop = code.scrollTop;
    }
    function save() { store.set(key(), code.value); lines(); position(); if ($("#editorSaved")) $("#editorSaved").textContent = "Saved locally"; if (!running) { setCaseState("Not run"); $("#testCount").textContent = initialCaseCount(); show("", "Code changed · run tests again.", ""); } }
    restoreLanguage(store.get("ei-code-language", "c"));
    restoreSolutionLanguage(store.get("ei-solution-language", language));
    if (solutionSelect) solutionSelect.addEventListener("change", function () {
      restoreSolutionLanguage(solutionSelect.value);
      store.set("ei-solution-language", solutionLanguage);
    });
    var copySol = $("#copySol");
    if (copySol) copySol.addEventListener("click", function () {
      var selected = selectedSolution();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(selected).then(function () {
          copySol.textContent = "Copied";
          setTimeout(function () { copySol.textContent = "Copy solution"; }, 1200);
        }, function () { copyFallback(); });
      } else copyFallback();
      function copyFallback() {
        var tmp = document.createElement("textarea");
        tmp.value = selected;
        document.body.appendChild(tmp);
        tmp.select();
        try { if (document.execCommand("copy")) copySol.textContent = "Copied"; } catch (e) {}
        tmp.remove();
        setTimeout(function () { copySol.textContent = "Copy solution"; }, 1200);
      }
    });
    if (langSelect) langSelect.addEventListener("change", function () {
      if (running) { langSelect.value = language; return; }
      restoreLanguage(langSelect.value);
      store.set("ei-code-language", language);
    });
    code.addEventListener("input", save);
    code.addEventListener("scroll", function () { gutter.scrollTop = code.scrollTop; var h = $("#codeHighlight"); if (h) { h.scrollTop = code.scrollTop; h.scrollLeft = code.scrollLeft; } });
    ["click", "keyup", "select"].forEach(function (event) { code.addEventListener(event, position); });
    var editorAssist = window.eiEditor.attach(code, {language:function(){return language;}, position:position, run:run});

    $("#resetCode").addEventListener("click", function () {
      if (!confirm("Replace your code with the starter code?")) return;
      code.value = source("starter"); store.set(key(), null); restoreLanguage(language);
    });
    $("#copyCode").addEventListener("click", function () {
      var b = this; (navigator.clipboard ? navigator.clipboard.writeText(code.value) : Promise.reject()).then(function () { b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy"; }, 1200); }, function () { code.select(); });
    });
    var ls = $("#loadSol");
    if (ls) ls.addEventListener("click", function () {
      if (running || !confirm("Replace the " + (solutionLanguage === "cpp" ? "C++" : "C") + " editor code with the selected reference solution?")) return;
      if (language !== solutionLanguage) {
        restoreLanguage(solutionLanguage);
        store.set("ei-code-language", language);
      }
      code.value = selectedSolution(); save(); run(true);
    });

    /* tabs */
    $$(".tab").forEach(function (t) {
      t.addEventListener("click", function () {
        $$(".tab").forEach(function (x) { x.classList.toggle("on", x === t); });
        $$(".tabpane").forEach(function (p) { p.classList.toggle("on", p.id === t.dataset.tab); });
      });
    });

    if (location.hash === "#t-ai") {
      var aiTab = document.querySelector('.tab[data-tab="t-ai"]');
      if (aiTab) aiTab.click();
    }

    /* run: compile and execute through the Compiler Explorer API */
    function show(state, msg, text) {
      out.className = "out " + state; outStatus.textContent = msg; outText.textContent = text || "";
    }
    function texts(a) {
      /* strip ANSI colour codes (ESC[01m, ESC[K ...) that GCC adds to diagnostics */
      return (a || []).map(function (x) { return x.text; }).join("\n").replace(/\x1b?\[[0-9;]*[mK]/g, "");
    }
    var running = false;
    function run(referenceRun) {
      if (running) return;
      var submittedCode = code.value, submittedLanguage = language;
      var scope = accountSync && accountSync.studyScope();
      var sample = referenceRun === true, ranItem = "";
      running = true;
      var cfg = configs[language];
      var src = code.value + "\n" + instrument(source("tests"), cfg);
      setCaseState("Running…");
      $("#testCount").textContent = "Running checks…";
      show("busy", "Compiling and running…", "");
      if (editorAssist) editorAssist.close();
      code.readOnly = true;
      $("#resetCode").disabled = true;
      if ($("#loadSol")) $("#loadSol").disabled = true;
      $("#runCode").disabled = true;
      if (langSelect) langSelect.disabled = true;
      fetch("https://godbolt.org/api/compiler/" + cfg.compiler + "/compile", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify({
          source: src, lang: cfg.lang, allowStoreCodeDebug: false,
          options: {
            userArguments: "-O1 -std=" + cfg.standard + " -pthread -Wall -fdiagnostics-color=never",
            executeParameters: { args: [], stdin: "" },
            compilerOptions: { executorRequest: true },
            filters: { execute: true }, tools: [], libraries: []
          }
        })
      }).then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      }).then(function (r) {
        if (accountSync && scope !== accountSync.studyScope()) { show("bad","Account changed","Please run again."); return; }
        ranItem = "p/" + location.pathname.replace(/\/$/, "").split("/").pop();
        var b = r.buildResult || {};
        if (b.code && b.code !== 0) {
          show("bad", "Compile error", texts(b.stderr).split(/\r?\n/).filter(function(line){return !/test_harness|CHECK\(|ei_(?:pass|fail)_counts/.test(line);}).join("\n").replace(/<source>/g, cfg.file));
          return;
        }
        var stdout = readCaseResults(texts(r.stdout)), stderr = texts(r.stderr);
        var txt = r.code === 0 && /All tests passed/.test(stdout) ? "All tests passed" : "Hidden tests did not all pass.";
        var warn = texts(b.stderr);
        // Hide test output and compiler warnings from the test harness.
        if (r.code === 0 && /All tests passed/.test(stdout)) {
          show("good", "✓ All tests passed", txt);
          var id = "p/" + location.pathname.replace(/\/$/, "").split("/").pop();
          if (!sample && !isDone(id)) toggle(id);

        } else if (r.timedOut || r.code === -1) {
          show("bad", "Timed out: check for an infinite loop", txt);
        } else {
          show("bad", "✗ Some tests failed (exit code " + r.code + ")", txt);
        }
      }).catch(function () {
        show("bad", "Could not reach the online compiler.", "Check your internet connection and try again.\nYou can also run your code with the test harness locally: " + cfg.command + " -std=" + cfg.standard + " -pthread -Wall " + cfg.file + " && ./a.out");
      }).then(function () {
        if (ranItem && !sample && accountSync && accountSync.practice) accountSync.practice(ranItem);
        document.dispatchEvent(new CustomEvent("ei:tests-complete", {detail: {code: submittedCode, language: submittedLanguage, sample:sample, scope:scope, status: outStatus.textContent, output: outText.textContent}}));
        running = false; code.readOnly = false;
        $("#runCode").disabled = false; $("#resetCode").disabled = false;
        if ($("#loadSol")) $("#loadSol").disabled = false;
        if (langSelect) langSelect.disabled = false;
        Object.keys(caseNodes || {}).forEach(function (k) { if (caseNodes[k].status.textContent === "Running…") caseNodes[k].status.textContent = "Not reported"; });
        if ($("#testCount").textContent === "Running checks…") $("#testCount").textContent = "No individual results reported";
      });
    }
    $("#runCode").addEventListener("click", run);
  }

  /* ---------- quiz ---------- */
  var qd = $("#quizData");
  if (qd) {
    var all = JSON.parse(qd.textContent), box = $("#quiz"), set = [], cur = 0, score = 0;
    var best = accountSync ? accountSync.read().best : store.get("ei-quiz-best", null);
    function showBest() { $("#quizBest").textContent = best !== null ? "Best score: " + best + " / 10" : ""; }
    showBest();
    function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
    function start() {
      var c = $("#quizCat").value;
      set = shuffle(all.filter(function (q) { return !c || q.cat === c; })).slice(0, 10); cur = 0; score = 0; render();
    }
    function render() {
      if (cur >= set.length) {
        var pct = Math.round(100 * score / set.length);
        if (set.length && accountSync && accountSync.practice) accountSync.practice("quiz");
        if (set.length === 10 && (best === null || score > best)) { best = score; if (accountSync) accountSync.score(best); else store.set("ei-quiz-best", best); showBest(); }
        box.innerHTML = '<div class="qcard score"><b>' + score + " / " + set.length + "</b><p>" + (pct >= 80 ? "Interview ready on this set. 🎯" : pct >= 50 ? "Good. Review the explanations you missed." : "Keep going. Read the topic pages, then retry.") + '</p><button class="btn" id="again">Try another set</button></div>';
        $("#again").onclick = start; return;
      }
      var q = set[cur];
      box.innerHTML = '<div class="qcard"><div class="qhead"><span>Question ' + (cur + 1) + " of " + set.length + "</span><span>" + esc(q.cat) + '</span></div><p class="qtext">' + esc(q.q).replace(/`([^`]+)`/g, "<code>$1</code>") + "</p>" +
        q.o.map(function (o, i) { return '<button class="opt" data-i="' + i + '">' + esc(o).replace(/`([^`]+)`/g, "<code>$1</code>") + "</button>"; }).join("") + '<div id="why"></div><div class="qfoot"></div></div>';
      $$(".opt", box).forEach(function (b) {
        b.onclick = function () {
          var i = +b.dataset.i;
          $$(".opt", box).forEach(function (x) { x.disabled = true; if (+x.dataset.i === q.a) x.classList.add("right"); });
          if (i === q.a) score++; else b.classList.add("wrong");
          $("#why").innerHTML = '<div class="why"><b>' + (i === q.a ? "Correct. " : "Not quite. ") + "</b>" + esc(q.e).replace(/`([^`]+)`/g, "<code>$1</code>") + "</div>";
          $(".qfoot", box).innerHTML = '<button class="btn" id="next">' + (cur + 1 < set.length ? "Next →" : "See score") + "</button>";
          $("#next").onclick = function () { cur++; render(); };
        };
      });
    }
    $("#quizStart").addEventListener("click", start);
    box.innerHTML = '<div class="qcard score"><p>Press <b>Start quiz</b> to get 10 random questions.</p></div>';
  }

  /* ---------- forum: relative times + filters ---------- */
  (function () {
    var units = [["year", 31536e6], ["month", 2592e6], ["week", 6048e5], ["day", 864e5], ["hour", 36e5], ["minute", 6e4]];
    $$("time[data-t]").forEach(function (t) {
      var ms = Date.now() - Date.parse(t.dataset.t);
      if (isNaN(ms)) return;
      for (var i = 0; i < units.length; i++) {
        var n = Math.floor(ms / units[i][1]);
        if (n >= 1) { t.textContent = n + " " + units[i][0] + (n > 1 ? "s" : "") + " ago"; return; }
      }
      t.textContent = "just now";
    });
    var list = $("#flist");
    if (!list || !$(".fpost")) return;
    var cat = "all", q = $("#fq"), co = $("#fco"), out = $("#fout"), sort = $("#fsort");
    function apply() {
      var posts = $$(".fpost", list), n = 0, text = q.value.toLowerCase();
      posts.sort(function (a, b) {
        return sort.value === "top" ? (+b.dataset.votes - +a.dataset.votes) || (b.dataset.time > a.dataset.time ? 1 : -1)
                                    : (b.dataset.time > a.dataset.time ? 1 : -1);
      }).forEach(function (p) {
        var ok = (cat === "all" || p.dataset.cat === cat) && (!co.value || p.dataset.co === co.value) &&
                 (!out.value || p.dataset.out === out.value) && (!text || p.textContent.toLowerCase().indexOf(text) >= 0);
        p.classList.toggle("hidden", !ok); if (ok) n++;
        list.appendChild(p);
      });
      $("#fcount").textContent = n + (n === 1 ? " discussion" : " discussions");
    }
    $$(".ftabs .f").forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".ftabs .f").forEach(function (x) { x.classList.remove("on"); });
        b.classList.add("on"); cat = b.dataset.cat; apply();
      });
    });
    [q, co, out, sort].forEach(function (el) { el.addEventListener("input", apply); el.addEventListener("change", apply); });
  })();

  /* ---------- forum: on-site anonymous posting ---------- */
  (function () {
    var cfgEl = $("#forumCfg");
    if (!cfgEl) return;
    var api = (cfgEl.dataset.api || "").replace(/\/$/, "");

    function openDlg(id, cat) {
      var d = document.getElementById(id);
      if (!d) return;
      if (cat) { var sel = $("select[name=category]", d); if (sel) sel.value = cat; }
      if (d.showModal) d.showModal(); else d.setAttribute("open", "");
      var first = $("input, textarea, select", d); if (first) first.focus();
    }
    $$("[data-open]").forEach(function (b) {
      b.addEventListener("click", function () { openDlg("dlg-" + b.dataset.open, b.dataset.cat); });
    });
    $$(".fclose").forEach(function (b) {
      b.addEventListener("click", function () { b.closest("dialog").close(); });
    });
    $$(".fdialog").forEach(function (d) {
      d.addEventListener("click", function (e) { if (e.target === d) d.close(); });
    });
    if (location.hash === "#share") openDlg("dlg-exp");

    $$(".fform").forEach(function (form) {
      var msg = $(".fmsg", form), btn = $("button[type=submit]", form);
      function say(text, ok) { msg.textContent = text; msg.className = "fmsg " + (ok ? "ok" : "bad"); }
      form.addEventListener("submit", async function (e) {
        e.preventDefault();
        if (!api) { say("Posting opens very soon. Please check back shortly.", false); return; }
        var fd = new FormData(form), data = {};
        fd.forEach(function (v, k) { data[k] = typeof v === "string" ? v.trim() : v; });
        var kind = form.dataset.kind, path = "/api/post";
        if (kind === "exp") { data.category = "interview-experience"; data.nda = !!form.querySelector("[name=nda]").checked; }
        if (kind === "reply") { path = "/api/reply"; data.number = form.dataset.number; }
        data.turnstile = data["cf-turnstile-response"] || "";
        delete data["cf-turnstile-response"];
        if (!data.turnstile) { say("Please complete the human check above.", false); return; }
        btn.disabled = true; say("Posting…", true);
        var name = $(".forum-name", form).value.trim();
        var scope = accountSync.studyScope(), ref = "", title = data.title || data.company || document.title.split("|")[0];
        if (name) {
          try {
            if (!/^[\p{L}\p{N}][\p{L}\p{N} .'-]{0,35}$/u.test(name)) throw Error("Use letters, numbers, spaces, apostrophes, dots or hyphens.");
            ref = crypto.randomUUID().replace(/-/g,"").slice(0,24);
            if (accountSync.token() && kind !== "reply") {
              var receipt = await fetch($("#accountBtn").dataset.api.replace(/\/$/,"")+"/study/receipt", {
                method:"POST",headers:{Authorization:"Bearer "+accountSync.token()}
              });
              if (!receipt.ok) throw Error("Could not register this post. Sign in again or retry later.");
              ref = (await receipt.json()).ref;
            }
            var field = kind === "exp" ? "rounds" : "body";
            data[field] += "\n\nEI author " + name + " · ref " + ref;
            if (data[field].length > (kind === "reply" ? 4000 : 8000)) throw Error("Shorten your message to leave room for the name.");
          } catch (err) { say(err.message,false); btn.disabled=false; return; }
        }
        fetch(api + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
          .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
          .then(function (res) {
            if (!res.ok || !res.j.ok) throw new Error(res.j.error || "Something went wrong.");
            var logKey = "ei-study:"+scope+":forum";
            var record = {title:title, ref:ref, name:name, kind:kind, day:new Date().toISOString().slice(0,10)};
            store.set(logKey,[record].concat(store.get(logKey,[])).slice(0,500));
            form.reset();
            form.innerHTML = '<div class="fdone"><h2>Thank you! 🎉</h2><p>Your ' + (kind === "reply" ? "reply" : "post") +
              (name ? ' was submitted with your display name.' : ' was submitted anonymously.') + ' It will appear here in about a minute.</p><p><button class="btn" type="button" onclick="location.reload()">Refresh page</button></p></div>';
          })
          .catch(function (err) {
            say(err.message || "Could not post. Please try again.", false);
            btn.disabled = false;
            if (window.turnstile) try { window.turnstile.reset(); } catch (x) {}
          });
      });
    });
  })();

  /* ---------- interactive visual dry runs ---------- */
  function mountDryRun(player) {
    var frames = $$(".dr-frame", player), dots = $$(".dr-dot", player);
    var counter = $(".dr-counter", player), prev = $('[data-dr-action="prev"]', player);
    var next = $('[data-dr-action="next"]', player), play = $('[data-dr-action="play"]', player);
    var restart = $('[data-dr-action="restart"]', player);
    if (!frames.length || !counter || !prev || !next || !play || !restart) return;
    var index = 0, interval = null;
    function stop() {
      if (interval !== null) clearInterval(interval);
      interval = null;
      play.textContent = "▶ Play";
      play.setAttribute("aria-pressed", "false");
    }
    // Match unique array values and linked-list nodes across adjacent frames,
    // then animate from their old screen position to their new position.
    function positions(frame) {
      var found = Object.create(null), duplicates = Object.create(null);
      $$(".dr-lane", frame).forEach(function (lane) {
        var label = $(".dr-label", lane), group = $(".dr-lane-values", lane);
        if (!label || !group) return;
        var linked = group.classList.contains("dr-kind-l") || group.classList.contains("dr-kind-d");
        if (!linked && !group.classList.contains("dr-kind-a") && !group.classList.contains("dr-kind-q")) return;
        $$(".dr-cell", group).forEach(function (cell) {
          var value = cell.textContent.trim();
          if (value === "NULL" || value === "·" || value === "empty" || value.indexOf("↩") === 0) return;
          var key = (linked ? "linked" : label.textContent) + ":" + value;
          if (found[key]) duplicates[key] = true;
          found[key] = {cell:cell, rect:cell.getBoundingClientRect()};
        });
      });
      Object.keys(duplicates).forEach(function (key) { delete found[key]; });
      return found;
    }
    function show(i) {
      var target = Math.max(0, Math.min(frames.length - 1, i));
      var motion = target !== index && Math.abs(target - index) === 1 &&
        player.getClientRects().length && typeof window.matchMedia === "function" &&
        !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      var before = motion ? positions(frames[index]) : null;
      index = target;
      frames.forEach(function (frame, j) { frame.hidden = j !== index; });
      if (before) {
        var after = positions(frames[index]);
        Object.keys(after).forEach(function (key) {
          if (!before[key]) return;
          var node = after[key], dx = before[key].rect.left - node.rect.left, dy = before[key].rect.top - node.rect.top;
          if (typeof node.cell.animate === "function" && (Math.abs(dx) > 3 || Math.abs(dy) > 3)) {
            node.cell.animate([{transform:"translate(" + dx + "px," + dy + "px)"},{transform:"translate(0,0)"}],
              {duration:420,easing:"cubic-bezier(.2,.75,.25,1)"});
          }
        });
      }
      dots.forEach(function (dot, j) { dot.setAttribute("aria-current", j === index ? "step" : "false"); });
      counter.textContent = "Step " + (index + 1) + " of " + frames.length;
      prev.disabled = index === 0;
      next.disabled = index === frames.length - 1;
      if (next.disabled) stop();
    }
    function manual(i) { stop(); show(i); }
    prev.addEventListener("click", function () { manual(index - 1); });
    next.addEventListener("click", function () { manual(index + 1); });
    restart.addEventListener("click", function () { manual(0); });
    dots.forEach(function (dot, i) { dot.addEventListener("click", function () { manual(i); }); });
    play.addEventListener("click", function () {
      if (interval !== null) { stop(); return; }
      if (index === frames.length - 1) show(0);
      play.textContent = "❚❚ Pause";
      play.setAttribute("aria-pressed", "true");
      interval = setInterval(function () {
        if (document.hidden || !player.getClientRects().length) { stop(); return; }
        show(index + 1);
      }, 1600);
    });
    player.addEventListener("keydown", function (e) {
      if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
      if (e.key === "ArrowRight") { e.preventDefault(); manual(index + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); manual(index - 1); }
      if (e.key === "Home") { e.preventDefault(); manual(0); }
      if (e.key === "End") { e.preventDefault(); manual(frames.length - 1); }
    });
    document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); });
    show(0);
  }
  $$(".dr-player").forEach(mountDryRun);

  refresh();
})();
