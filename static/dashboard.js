(() => {
  "use strict";
  const account = window.eiAccount;
  const $ = id => document.getElementById(id);
  const dashboard = $("study");
  const marks = [...document.querySelectorAll("button.mark[data-id]")];
  if (!account || (!dashboard && !marks.length)) return;
  const key = field => "ei-study:" + account.studyScope() + ":" + field;
  const read = field => {
    try {
      const ids = JSON.parse(localStorage.getItem(key(field)));
      return Array.isArray(ids) ? ids.filter(id => typeof id === "string") : [];
    } catch { return []; }
  };
  function write(field, ids) {
    try { localStorage.setItem(key(field), JSON.stringify(ids)); return true; }
    catch { return false; }
  }
  const listen = fn => {
    document.addEventListener("ei:account", fn);
    window.addEventListener("storage", e => {
      if (!e.key || e.key.startsWith("ei-study:") || e.key.startsWith("ei-done") || e.key === "ei-quiz-best") fn();
    });
    window.addEventListener("pageshow", fn);
  };
  const without = (ids, id) => ids.filter(item => item !== id);
  if (!dashboard) {
    const saves = new Map();
    function paint() {
      const saved = new Set(read("saved"));
      saves.forEach((button, id) => {
        button.setAttribute("aria-pressed", String(saved.has(id)));
        button.textContent = saved.has(id) ? "★ Bookmarked" : "☆ Bookmark";
      });
    }
    function visit(id) {
      write("recent", [id, ...without(read("recent"), id)].slice(0, 6));
    }
    marks.forEach(mark => {
      const id = mark.dataset.id, details = mark.closest("details.qa");
      const save = document.createElement("button");
      save.type = "button";
      save.className = "study-save";
      save.onclick = () => {
        const saved = read("saved");
        if (write("saved", saved.includes(id) ? without(saved,id) : [id,...saved])) paint();
        else save.textContent = "Storage unavailable";
      };
      saves.set(id, save);
      mark.after(document.createTextNode(" "), save);
      if (!details) visit(id);
      else details.querySelector("summary").addEventListener("click", () => {
        if (!details.open) visit(id);
      });
    });
    paint();
    listen(paint);
    return;
  }

  const groups = JSON.parse($("studyData").textContent);
  const items = new Map();
  groups.forEach(g => g.items.forEach(([id, title, level]) => {
    const path = id.startsWith("article/") ? "articles/" + id.slice(8) : id.startsWith("p/") ? "problems/" + id.slice(2) : "topics/" + id;
    items.set(id, {id, title, level, group:g, href:"../" + path + "/" + (document.body.dataset.preview === "1" ? "index.html" : "")});
  }));
  let type = "Theory", expanded = false;
  const levels = {E:"Easy", M:"Medium", H:"Hard", R:"Article"};
  const node = (tag, text, cls) => {
    const el = document.createElement(tag);
    if (text != null) el.textContent = text;
    if (cls) el.className = cls;
    return el;
  };
  const resolve = field => read(field).map(id => items.get(id)).filter(Boolean);
  const next = g => items.get((g.items.find(([id]) => !g.done.has(id)) || g.items[0])[0]);
  const inPlan = g => g.items.length && (!window.studySelection || window.studySelection.has(g.items[0][0]));
  function rows() {
    const q = $("studyQuery").value.trim().toLowerCase(), filter = $("studyFilter").value;
    const topics = groups.filter(g => g.type === type && inPlan(g));
    const list = topics.filter(g => g.name.toLowerCase().includes(q) &&
      (filter === "all" || filter === g.status));
    const root = $("studyRows");
    root.replaceChildren();
    if (!topics.length) root.append(node("p","No "+type.toLowerCase()+" topics in your roadmap. Choose more steps under Customize roadmap.","muted"));
    else if (!list.length) root.append(node("p","No matching topics. Try another filter.","muted"));
    list.slice(0,expanded ? list.length : 6).forEach(g => {
      const a = node("a", null, "study-row"), count = g.count, total = g.items.length;
      a.href = next(g).href;
      a.append(node("b",g.name),node("span",count+" / "+total));
      const bar = node("progress");
      bar.max = total; bar.value = count;
      bar.setAttribute("aria-label", g.name);
      a.append(bar,node("small", g.status === "done" ? "Review →" : count ? "Continue →" : "Start →"));
      root.append(a);
    });
    $("studyMore").hidden = list.length <= 6;
    $("studyMore").textContent = expanded ? "Show fewer" : "Show all " + list.length + " topics";
  }
  function shelf(field, root, empty) {
    const list = resolve(field);
    root.replaceChildren();
    if (!list.length) root.append(node("p",empty,"muted"));
    list.forEach(item => {
      const row = node("div",null,"study-item"), a = node("a");
      a.href = item.href;
      a.append(node("small",item.group.name),node("b",item.title));
      row.append(a);
      if (field === "saved") {
        const remove = node("button","×");
        remove.type = "button";
        remove.setAttribute("aria-label","Remove bookmark for "+item.title);
        remove.onclick = () => {
          if (write(field,without(read(field),item.id))) render();
          else $("studyNote").textContent = "Browser storage unavailable.";
        };
        row.append(remove);
      }
      root.append(row);
    });
    return list.length;
  }
  function render() {
    const signed = account.studyScope() !== "guest";
    const state = account.studySnapshot();
    const done = new Set(Object.keys(state.done).filter(id => state.done[id] && items.has(id)));
    const totals = {Theory:0,Coding:0,Reading:0}, counts = {Theory:0,Coding:0,Reading:0};
    groups.forEach(g => {
      g.done = done;
      g.count = g.items.filter(([id]) => done.has(id)).length;
      g.status = !g.count ? "new" : g.count === g.items.length ? "done" : "started";
      totals[g.type] += g.items.length;
      counts[g.type] += g.count;
    });
    const pct = done.size * 100 / items.size;
    $("studyRing").style.setProperty("--pct",pct+"%");
    $("studyPct").textContent = (pct > 0 && pct < 1 ? "<1" : Math.floor(pct))+"%";
    $("theoryTotal").textContent = counts.Theory+" / "+totals.Theory;
    $("codingTotal").textContent = counts.Coding+" / "+totals.Coding;
    $("quizTotal").textContent = state.best == null ? "— / 10" : state.best+" / 10";
    $("mockTotal").textContent = (state.mockBest ?? "—")+" / 100";
    $("articleTotal").textContent = counts.Reading+" / "+totals.Reading;
    $("articleRate").textContent = (totals.Reading ? Math.floor(100*counts.Reading/totals.Reading) : 0)+"% read · Articles ↗";
    const recent = resolve("recent")[0];
    const eligible = groups.filter(inPlan);
    const group = (recent && eligible.includes(recent.group) && recent.group.status !== "done" && recent.group) ||
      eligible.find(g => g.status === "started") || eligible.find(g => g.status === "new") || eligible[0] || groups[0];
    const choice = recent && eligible.includes(recent.group) && !done.has(recent.id) ? recent : next(group);
    const complete = eligible.length && eligible.every(g=>g.status==="done");
    $("nextLabel").textContent = complete ? "PLAN COMPLETE" : choice === recent ? "PICK UP WHERE YOU LEFT OFF" : "UP NEXT";
    $("nextTitle").textContent = choice.title;
    $("nextMeta").textContent = [choice.group.name, choice.group.type, levels[choice.level]].join(" · ");
    $("nextLink").href = choice.href;
    $("nextLink").textContent = complete ? "Review →" : choice === recent ? "Resume →" : choice.group.type === "Reading" ? "Read article →" : choice.group.type === "Coding" ? "Solve problem →" : "Open question →";
    $("studyAccount").textContent = signed ? "Manage account" : "Sign in to sync";
    $("studyNote").textContent = (signed ? "Your account saves completions and your best quiz and AI mock scores. " : "Guest progress stays in this browser. ")+"Bookmarks and recent items are saved only in this browser.";
    $("savedCount").textContent = shelf("saved",$("studySaved"),"Select ☆ Bookmark on a question or coding problem to save it here.");
    $("clearRecent").hidden = !shelf("recent",$("studyRecent"),"Open a question or problem to see it here.");
    rows();
  }
  $("studyAccount").onclick = () => account.open();
  $("clearRecent").onclick = () => {
    if (write("recent",[])) render();
    else $("studyNote").textContent = "Browser storage unavailable.";
  };
  const switches = [...document.querySelectorAll(".study-switch button")];
  switches.forEach(button => button.onclick = () => {
    type = button.textContent;
    switches.forEach(b => b.setAttribute("aria-pressed",String(b === button)));
    $("studyQuery").value = "";
    $("studyFilter").value = "all";
    expanded = false;
    rows();
  });
  $("studyMore").onclick = () => { expanded = !expanded; rows(); };
  $("studyQuery").oninput = $("studyFilter").onchange = () => { expanded = false; rows(); };
  document.addEventListener("ei:progress",render);
  document.addEventListener("ei:plan",render);
  listen(render);
  render();
})();
