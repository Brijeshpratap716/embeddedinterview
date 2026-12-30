#!/usr/bin/env python3
"""Static site generator for EmbeddedInterview.com.

Usage:
    python3 build.py            # production build -> ./site  (pretty URLs)
    python3 build.py --preview  # links point at explicit index.html files

Content lives in ./content:
    questions/*.md   one file per topic, each "### Question {E|M|H}" starts a Q&A
    problems/*.md    one coding problem per file
    articles/*.md    one article per file
    quiz.json        multiple-choice questions
"""
import json, os, re, shutil, sys, html, datetime
import markdown
from pygments.formatters import HtmlFormatter

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(BASE, "content")
OUT = os.path.join(BASE, "site")
SITE_URL = "https://embeddedinterview.com"
SITE_NAME = "EmbeddedInterview"
PREVIEW = "--preview" in sys.argv
TODAY = datetime.date.today().isoformat()
import hashlib
# version tag for static files, so browsers fetch fresh copies after every change
ASSET_V = hashlib.sha1(b"".join(open(os.path.join(BASE, "static", f), "rb").read()
                                for f in ("learning.js", "learning.css", "dashboard.js", "dashboard.css", "home-tour.js", "home-tour.css", "app.js", "editor.js", "style.css", "account.js", "account.css", "ai-code.js", "ai-interview.js", "ai-practice.css", "interview-admin.js", "interview-admin.css", "site-analytics.js"))).hexdigest()[:10]
DIFF = {"E": "Easy", "M": "Medium", "H": "Hard"}


# ---------------------------------------------------------------- helpers
def slugify(text, maxlen=70):
    s = re.sub(r"<[^>]+>", "", text).lower()
    s = re.sub(r"[`'\"?.,:;()\[\]{}!]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:maxlen].rstrip("-") or "item"


def md(text):
    return markdown.markdown(
        text,
        extensions=["fenced_code", "codehilite", "tables", "sane_lists"],
        extension_configs={"codehilite": {"guess_lang": False, "css_class": "hl"}},
    )


def plain(text, n=155):
    t = re.sub(r"```.*?```", " ", text, flags=re.S)
    t = re.sub(r"^\s*[-*+]\s+", " ", t, flags=re.M)      # list bullets
    t = re.sub(r"^\s*\|?\s*-{3,}.*$", " ", t, flags=re.M)  # table rules
    t = re.sub(r"[`*_#>|]", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return (t[: n - 1] + "…") if len(t) > n else t


def front_matter(raw):
    meta = {}
    if raw.startswith("---"):
        _, fm, body = raw.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1]                      # strip YAML quotes
                meta[k.strip()] = v
        return meta, body.strip()
    return meta, raw.strip()


def url(path):
    """path like 'topics/c/' -> link usable from root-relative prefix."""
    if PREVIEW and (path == "" or path.endswith("/")):
        return path + "index.html"
    return path


def write(path, content):
    if PREVIEW and path.endswith(".html"):
        content = re.sub(r'href="(?!https?:|mailto:|#)([^"]*/)(#[^"]*)?"', lambda m: f'href="{m.group(1)}index.html{m.group(2) or ""}"', content)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- layout
NAV = [("Dashboard", "dashboard/"), ("Topics", "topics/"), ("Questions", "questions/"), ("Coding Practice", "problems/"),
       ("Quiz", "quiz/"), ("Articles", "articles/"), ("Companies", "companies/"), ("Forum", "forum/"), ("Roadmap", "roadmap/"), ("AI Mock Interview", "mock-interview/")]


AUTHOR = {"@type": "Person", "name": "Brijesh Pratap Singh", "url": "https://embeddedinterview.com/about/",
          "jobTitle": "Senior Embedded Software Engineer",
          "sameAs": ["https://www.linkedin.com/in/brijesh9/"]}


LEARN_PAGES = {"dashboard/index.html", "roadmap/index.html", "problems/index.html", "forum/index.html"}


def page(path, title, body, desc="", active="", schema=None):
    depth = path.count("/")
    root = "../" * depth
    nav = "".join(
        f'<a href="{root}{url(h)}" class="{"on" if active == h else ""}">{n}</a>' for n, h in NAV)
    canon = SITE_URL + "/" + (path[: -len("index.html")] if path.endswith("index.html") else path)
    full_title = f"{title} | {SITE_NAME}" if title != SITE_NAME else "Embedded Interview Questions & C/C++ Practice | EmbeddedInterview"
    # Breadcrumb markup uses actual parent paths and the visible page topic.
    # Existing article and website schema stays intact.
    structured = []
    if schema:
        if "@graph" in schema:
            structured.extend(schema["@graph"])
        else:
            structured.append({k: v for k, v in schema.items() if k != "@context"})
    parts = [p for p in path.removesuffix("index.html").split("/") if p]
    if path.endswith("index.html") and parts:
        labels = {"topics": "Interview topics", "questions": "Embedded interview questions",
                  "problems": "Coding problems", "articles": "Articles",
                  "companies": "Company guides", "forum": "Interview forum"}
        breadcrumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"}]
        for i, segment in enumerate(parts):
            name = title if i == len(parts) - 1 else labels.get(segment, segment.replace("-", " ").title())
            breadcrumbs.append({"@type": "ListItem", "position": i + 2, "name": name,
                                "item": SITE_URL + "/" + "/".join(parts[:i+1]) + "/"})
        structured.append({"@type": "BreadcrumbList", "itemListElement": breadcrumbs})
    ld = ('<script type="application/ld+json">' +
          json.dumps({"@context": "https://schema.org", "@graph": structured}).replace("<", "\\u003c") +
          "</script>") if structured else ""
    noindex = path in ("dashboard/index.html", "404.html", "problems/set-clear-toggle-bits/index.html") or PREVIEW
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc or 'Embedded systems interview questions, coding practice and articles: C, Embedded C, RTOS, Linux device drivers, ARM, I2C, SPI, UART, CAN.')}">
<link rel="canonical" href="{canon}">
{'<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'}
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/static/og.png">
<meta property="og:site_name" content="{SITE_NAME}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/static/favicon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/static/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/static/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}static/style.css?v={ASSET_V}">
<link rel="stylesheet" href="{root}static/code.css?v={ASSET_V}">
<link rel="stylesheet" href="{root}static/account.css?v={ASSET_V}">
{f'<link rel="stylesheet" href="{root}static/learning.css?v={ASSET_V}">' if path in LEARN_PAGES else ""}
<script>try{{if(localStorage.getItem('theme')==='dark')document.documentElement.classList.add('dark')}}catch(e){{}}</script>
{ld}
</head>
<body data-root="{root}" data-preview="{1 if PREVIEW else 0}">
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="{root}{url('')}"><span class="chip">&lt;/&gt;</span>Embedded<b>Interview</b></a>
    <nav class="nav" id="nav">{nav}</nav>
    <div class="tools">
      <button class="icon" id="searchBtn" aria-label="Search" title="Search (press /)"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>
      <button class="icon" id="themeBtn" aria-label="Toggle dark mode" title="Dark mode"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
      <button class="icon menu" id="menuBtn" aria-label="Menu"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
      <button id="accountBtn" type="button" aria-haspopup="dialog" data-api="{ai_practice_origin()}">Sign in</button>
    </div>
  </div>
</header>
<div class="search-pop" id="searchPop" hidden>
  <div class="search-box">
    <input id="searchInput" type="search" placeholder="Search questions, problems, articles…" autocomplete="off">
    <div id="searchResults" class="search-results"></div>
  </div>
</div>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap cols">
    <div><a class="brand" href="{root}{url('')}"><span class="chip">&lt;/&gt;</span>Embedded<b>Interview</b></a>
      <p class="muted">Free interview preparation for embedded software, firmware and Linux kernel engineers.</p></div>
    <div><h4>Learn</h4><a href="{root}{url('dashboard/')}">My dashboard</a><a href="{root}{url('topics/')}">All topics</a><a href="{root}{url('questions/')}">Embedded interview questions</a><a href="{root}{url('topics/embedded-c/')}">Embedded C interview questions</a><a href="{root}{url('roadmap/')}">Roadmap</a></div>
    <div><h4>Practice</h4><a href="{root}{url('problems/')}">Embedded C/C++ coding practice</a><a href="{root}{url('quiz/')}">MCQ quiz</a><a href="{root}{url('articles/')}">Articles</a><a href="{root}{url('companies/')}">Company guides</a><a href="{root}{url('forum/')}">Forum</a></div>
    <div><h4>Site</h4><a href="{root}{url('about/')}">About</a><a href="{root}{url('contact/')}">Contact</a><a href="{root}{url('privacy/')}">Privacy</a><a href="{root}{url('terms/')}">Terms</a><button id="analytics-settings" type="button">Analytics preferences</button></div>
  </div>
  <div class="wrap copy">© {datetime.date.today().year} EmbeddedInterview.com. All rights reserved.<p>Unauthorized reproduction, redistribution, commercial reuse, or bulk scraping of original website content and source code is prohibited, except as permitted by law.</p></div>
</footer>
<script src="{root}static/account.js?v={ASSET_V}"></script>
<script src="{root}static/editor.js?v={ASSET_V}"></script>
<script src="{root}static/app.js?v={ASSET_V}"></script>
{f'<script src="{root}static/dashboard.js?v={ASSET_V}"></script>' if path.startswith(("dashboard/", "topics/", "problems/", "articles/")) else ""}
{f'<script src="{root}static/learning.js?v={ASSET_V}"></script>' if path in LEARN_PAGES else ""}
<script src="{root}static/site-analytics.js?v={ASSET_V}" defer></script>
<script data-goatcounter="https://embeddedinterview.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>"""


def badge(d):
    return f'<span class="badge b{d}">{DIFF[d]}</span>'


# ---------------------------------------------------------------- load content
def load_topics():
    topics = []
    for fn in sorted(os.listdir(os.path.join(CONTENT, "questions"))):
        if not fn.endswith(".md"):
            continue
        raw = open(os.path.join(CONTENT, "questions", fn), encoding="utf-8").read()
        meta, body = front_matter(raw)
        parts = re.split(r"^### ", body, flags=re.M)
        intro = parts[0].strip()
        qs, seen = [], set()
        for p in parts[1:]:
            head, _, ans = p.partition("\n")
            m = re.search(r"\{([EMH])\}\s*$", head)
            d = m.group(1) if m else "M"
            q = re.sub(r"\s*\{[EMH]\}\s*$", "", head).strip()
            s = slugify(q)
            while s in seen:
                s += "-2"
            seen.add(s)
            qs.append({"q": q, "d": d, "slug": s, "md": ans.strip()})
        meta.update(slug=meta.get("slug", fn[:-3]), intro=intro, qs=qs, order=int(meta.get("order", 99)))
        topics.append(meta)
    topics.sort(key=lambda t: t["order"])
    return topics


def load_dir(sub):
    items = []
    for fn in sorted(os.listdir(os.path.join(CONTENT, sub))):
        if fn.endswith(".md"):
            meta, body = front_matter(open(os.path.join(CONTENT, sub, fn), encoding="utf-8").read())
            meta["slug"] = meta.get("slug", fn[:-3])
            meta["body"] = body
            items.append(meta)
    items.sort(key=lambda x: int(x.get("order", 999)))
    return items


TEST_MARK = "/* ---- tests ---- */"


def load_problems():
    raw = open(os.path.join(CONTENT, "problems.src"), encoding="utf-8").read()
    items = []
    for chunk in raw.split("@@@ ")[1:]:
        slug, _, rest = chunk.partition("\n")
        head, _, body = rest.partition("\n## ")
        meta = {}
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
        meta["slug"] = slug.strip()
        meta["body"] = "## " + body.strip()
        items.append(meta)
    items.sort(key=lambda x: int(x.get("order", 999)))
    return items


def runnable_solution(starter, sol):
    """solution functions + the starter's test harness"""
    i = starter.find(TEST_MARK)
    return sol.rstrip() + "\n\n" + starter[i:] if i >= 0 else sol


# ---------------------------------------------------------------- builders
def inline(text):
    """inline markdown (for question titles)"""
    t = html.escape(text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", t)


TOPIC_SEO = {
    "embedded-ai": ("Embedded AI Interview Questions and Projects", "Explore embedded AI interview questions on edge inference, processor choice, model deployment and memory bandwidth. Start with a hands-on project."),
    "cpp-embedded": ("Embedded C++ Interview Questions and Answers", "Practise embedded C++ interview questions on RAII, virtual functions, templates, memory pools and predictable resource use in firmware."),
    "aerospace-defence": ("DO-178C and Aerospace Software Interview Questions", "Prepare for aerospace software interviews with DO-178C questions on assurance levels, structural coverage, MC/DC and related avionics standards."),
    "embedded-c": ("Embedded C Interview Questions and Answers", "Embedded C interview questions for freshers and experienced engineers, with answers on volatile, interrupts, registers, linker scripts, startup code and firmware."),
    "c-programming": ("C Programming Interview Questions for Embedded Engineers", "Practice C programming interview questions on pointers, arrays, structures, memory, macros and bitwise operations for embedded software roles."),
    "linux-device-drivers": ("Linux Device Driver Interview Questions and Answers", "Prepare for Linux device driver interviews: kernel modules, character drivers, interrupts, DMA, device tree, synchronization and driver debugging."),
    "arm-architecture": ("ARM Architecture Interview Questions and Answers", "Prepare for ARM architecture interviews: registers, exception levels, MMU, TLB, caches, barriers, interrupts, boot and virtualization."),
    "microcontrollers-arm": ("ARM Cortex-M and Microcontroller Interview Questions", "Study ARM Cortex-M and microcontroller interview questions on reset, startup, NVIC, exceptions, GPIO, timers and DMA."),
    "rtos": ("RTOS Interview Questions and Answers", "Practice RTOS interview questions on real-time scheduling, tasks, semaphores, mutexes, priority inversion and inter-task communication."),
    "embedded-linux": ("Embedded Linux Interview Questions and Answers", "Prepare for embedded Linux and BSP interviews with bootloaders, kernel boot, device tree, root filesystems and board bring-up."),
    "virtualization": ("QEMU, KVM and Virtualization Interview Questions", "Prepare for virtualization interviews covering QEMU, KVM, hypervisors, virtual CPUs, memory virtualization and device emulation."),
}


QUESTION_PRIORITY_LABELS = {3: "Most important", 2: "Medium importance", 1: "Less important"}


# Keep search titles independent of question text, which determines the permalink.
QUESTION_SEO = {
    "embedded-ai/what-is-embedded-ai-explain-in-brief": (
        "What Is Embedded AI? Examples and Hardware",
        "See how embedded AI runs models on devices, compare hardware options and calculate the RAM needed for a vibration sensor inference pipeline."),
    "embedded-c/what-is-an-isr-and-what-are-the-rules-for-writing-one": (
        "ISR in Embedded Systems with a UART Example",
        "Learn what an interrupt service routine does, review a UART receive ISR in C and calculate how much interrupt latency a 16-byte FIFO can tolerate."),
    "embedded-c/what-is-a-memory-barrier-and-why-would-firmware-need-one": (
        "Memory Barriers in Embedded C and ARM Firmware",
        "Learn how memory barriers order CPU and device accesses, why volatile alone is insufficient and when firmware needs synchronization."),
    "communication-protocols/what-is-i2s-and-how-is-it-different-from-i2c": (
        "I2S vs I2C for Audio and Device Control",
        "Compare I2S and I2C signals, clocking and data flow. Learn why an audio codec can use I2C for configuration and I2S for digital audio samples."),
    "communication-protocols/what-is-clock-stretching": (
        "I2C Clock Stretching and SCL Timing",
        "What happens when an I2C target holds SCL low? Learn why the controller must wait for the clock line to rise before continuing the transfer."),
    "virtualization/what-is-virtio-and-why-is-it-faster-than-emulating-a-real-device": (
        "How Virtio Works and Why It Can Be Faster",
        "Learn how a guest driver exchanges buffers with a virtual device through virtqueues and how this reduces hardware emulation overhead."),
    "cpp-embedded/what-is-undefined-behavior-in-c-explain-common-examples-and-their-cons": (
        "Undefined Behavior in C++ with Examples",
        "Review common examples of undefined behavior in C++, why compiler optimizations can expose bugs and what to look for when reviewing embedded code."),
}

# Short reading paths link directly to answers, even with filters enabled.
TOPIC_GUIDES = {
    "embedded-ai": ("How do you build an embedded AI project?", [
        ("what-is-embedded-ai-explain-in-brief", "Embedded AI basics"),
        ("how-to-make-simple-embedded-ai-project-for-learning-basics-tell-all-in", "First project"),
        ("how-do-you-deploy-a-trained-ai-model-on-an-embedded-device-explain-ten", "Model deployment"),
    ]),
    "cpp-embedded": ("How do you manage resources in firmware?", [
        ("what-is-raii-resource-acquisition-is-initialization-how-can-it-be-used", "RAII and scope"),
        ("why-is-dynamic-memory-allocation-often-avoided-in-embedded-and-real-ti", "Allocation risks"),
        ("what-is-a-memory-pool-how-can-custom-memory-allocators-improve-determi", "Memory pools"),
    ]),
    "aerospace-defence": ("Preparing for DO-178C interview questions?", [
        ("what-is-do-178c-explain-the-different-design-assurance-levels-dal-a-to", "Assurance levels"),
        ("what-are-statement-coverage-decision-coverage-and-modified-condition-d", "Structural coverage and MC/DC"),
    ]),
    "embedded-c": ("Can volatile make a register update safe?", [
        ("what-is-volatile-and-when-must-you-use-it", "When to use volatile"),
        ("why-can-a-read-modify-write-on-a-register-be-dangerous", "Read-modify-write hazards"),
        ("what-is-a-memory-barrier-and-why-would-firmware-need-one", "Memory barriers in firmware"),
    ]),
    "arm-architecture": ("How does ARM translate a virtual address?", [
        ("what-is-the-mmu", "The MMU"),
        ("what-is-a-tlb-and-what-happens-on-a-tlb-miss", "TLB misses"),
        ("what-data-structure-is-used-for-mmu-page-tables", "Page tables"),
    ]),
    "communication-protocols": ("How do you read an I2C bus trace?", [
        ("what-does-an-i2c-transaction-look-like", "I2C transactions"),
        ("what-is-clock-stretching", "Clock stretching"),
        ("how-do-you-recover-a-stuck-i2c-bus", "Stuck bus recovery"),
    ]),
}


def topic_guide(topic):
    heading, links = TOPIC_GUIDES.get(topic["slug"], ("", []))
    available = {q["slug"] for q in topic["qs"]}
    anchors = [f'<a href="{url(slug + "/")}">{html.escape(label)}</a>'
               for slug, label in links if slug in available]
    if not anchors:
        return ""
    return f'<p><strong>{html.escape(heading)}</strong> {" · ".join(anchors)}</p>'


# Reuse the same worked examples in the question bank and relevant answers.
INTERVIEW_CASES = {
    "embedded-c/what-is-an-isr-and-what-are-the-rules-for-writing-one": (
        "How long can a UART receive interrupt wait before data is lost?",
        "At 115200 baud with 8N1 framing, each byte takes 10 bit times, or about 86.8 µs. "
        "If a 16-byte FIFO raises an interrupt at 12 bytes, the four free slots fill in about 347 µs under continuous traffic. "
        "Treat that as a conservative budget to start draining the FIFO. Include time spent with interrupts masked and in higher-priority handlers.",
        "How would you test it? Measure the worst delay to the first FIFO read under load and check the UART overrun counter separately from software queue drops.",
        "ISR rules and a UART example in Embedded C"),
    "arm-architecture/what-is-a-tlb-and-what-happens-on-a-tlb-miss": (
        "Does a TLB miss always cause a page fault on ARM?",
        "No. On an ARM core with hardware page-table walks, a valid mapping with sufficient permissions lets the processor refill the TLB and continue. "
        "An invalid descriptor can cause a translation fault. A valid mapping can still cause a permission fault.",
        "What if reads work but writes fail? Check the fault syndrome, the access permissions and the exception level of the writer.",
        "ARM address translation and TLB misses"),
    "cpp-embedded/what-is-raii-resource-acquisition-is-initialization-how-can-it-be-used": (
        "How can a C++ driver release an SPI bus on every early return?",
        "Use a scoped guard that owns the bus lock after acquisition. If a transfer times out and the function returns, the guard destructor releases the lock. "
        "Keep the guard non-copyable so two objects cannot release the same lock.",
        "What changes with asynchronous DMA? A local guard ends when the function returns. Keep ownership with the pending transfer until completion or cancellation.",
        "RAII in embedded C++"),
}


def interview_cases():
    cards = []
    for key, (question, answer, follow_up, label) in INTERVIEW_CASES.items():
        href = "../" + url("topics/" + key + "/")
        cards.append(f'<article><h3>{html.escape(question)}</h3><p>{html.escape(answer)}</p>'
                     f'<p>{html.escape(follow_up)}</p><a href="{href}">{html.escape(label)}</a></article>')
    return "".join(cards)


def worked_example(qid):
    if qid == "embedded-ai/what-is-embedded-ai-explain-in-brief":
        return f"""
<h2>How much RAM does an embedded AI application need?</h2>
<p>Suppose a fan monitor collects one second of vibration data at 8,000 samples per second on one axis. At 16 bits per sample, one window needs 16,000 bytes. Two buffers let the sensor fill one while the model processes the other.</p>
<p>With 64 KiB of RAM, the two buffers leave 65,536 − 32,000 = 33,536 bytes. If the inference engine reserves 24 KiB for tensors, only 8,960 bytes remain for the stack, other data and any extra work buffers. This assumes model weights stay in flash.</p>
<p>Measure peak RAM and the time from a completed window to a prediction. With continuous non-overlapping windows, preprocessing and inference must keep pace with one new window per second. Compare this with a <a href="../../../{url('embedded-systems/')}">threshold-based fan controller</a> and try a <a href="../{url('how-to-make-simple-embedded-ai-project-for-learning-basics-tell-all-in/')}">first embedded AI project</a>.</p>"""
    if qid not in INTERVIEW_CASES:
        return ""
    question, answer, follow_up, _ = INTERVIEW_CASES[qid]
    return (f'<h2>{html.escape(question)}</h2><p>{html.escape(answer)}</p><p>{html.escape(follow_up)}</p>'
            f'<p><a href="../../../{url("questions/")}#scenarios">More embedded software interview scenarios</a></p>')


# Worked interview scenarios put domain-specific reasoning at the top of
# the landing pages, without changing any existing questions or permalinks.
TOPIC_DEBUG_SCENARIOS = {
    "embedded-linux": (
        "Embedded Linux interview scenario: the kernel starts but the system never reaches userspace",
        "Separate a missing console from an actual boot failure. Check the boot arguments, early console configuration and the last kernel message. If the kernel cannot mount its root filesystem, check root=, the storage driver and whether the required filesystem support is built in or available in the initramfs. If the root filesystem mounts but init fails, inspect the init path, executable format and its interpreter or shared libraries.",
        "How would you isolate it? Boot a known-good kernel with the same root filesystem, then change one component at a time.",
        [("linux-device-drivers", "Linux device driver interview questions"), ("arm-architecture", "ARM architecture interview questions")],
    ),
    "rtos": (
        "RTOS interview scenario: a high-priority task misses its deadline",
        "First measure where the time went: runnable but not scheduled, blocked on a lock, or waiting for an interrupt. If a low-priority mutex owner is preempted by medium-priority work while the high-priority task waits, suspect priority inversion. Priority inheritance can reduce that delay, but lock duration and other blocking dependencies still matter.",
        "How would you prove it? Capture task state changes, mutex ownership and interrupt latency under worst-case load, then compare response time with the deadline.",
        [("embedded-c", "Embedded C interview questions"), ("operating-systems", "Operating systems interview questions")],
    ),
    "linux-device-drivers": (
        "Linux device driver interview scenario: why is probe not being called?",
        "Check that a device exists on the expected bus and that its compatible string or device ID matches the registered driver. Confirm the device-tree node is enabled, the module is loaded if needed, and no other driver has already bound the device. Distinguish probe never running from a probe that runs and returns an error or EPROBE_DEFER while waiting for a dependency.",
        "How would you debug it? Inspect kernel logs and the relevant bus devices and drivers in sysfs; add targeted debug messages to the registration and probe paths.",
        [("embedded-linux", "Embedded Linux interview questions"), ("embedded-c", "Embedded C interview questions")],
    ),
}


def topic_debug_scenario(slug):
    heading, answer, follow_up, links = TOPIC_DEBUG_SCENARIOS[slug]
    anchors = " · ".join(
        f'<a href="../{url(target + "/")}">{html.escape(label)}</a>' for target, label in links
    )
    return (f'<div class="prose seo-intro topic-debug-scenario"><h2>{html.escape(heading)}</h2>'
            f'<p>{html.escape(answer)}</p><p>{html.escape(follow_up)}</p>'
            f'<p>Related interview topics: {anchors}</p></div>')


SOLUTION_TOPICS = (
    "arrays-strings", "coding-memory-strings", "coding-sorting-arrays",
    "coding-lists-stacks-queues", "coding-embedded-drivers",
    "coding-concurrency", "coding-systems", "data-structures",
)
SOLUTION_PATH = "topics/coding-solutions/"


def topic_cards(topics, root):
    cards = []
    grouped = False
    for t in topics:
        if t["slug"] not in SOLUTION_TOPICS:
            cards.append(topic_card(t, root))
        elif not grouped:
            grouped = True
            total = sum(len(s["qs"]) for s in topics if s["slug"] in SOLUTION_TOPICS)
            cards.append(f"""<a class="card" href="{root}{url(SOLUTION_PATH)}">
<div class="ticon" aria-hidden="true">&lt;/&gt;</div><h3>Coding Solutions</h3>
<p>Explore worked solutions for arrays, strings, data structures, drivers, concurrency and more.</p>
<div class="cardfoot"><span>{total} questions</span><span class="lvl">{len(SOLUTION_TOPICS)} subtopics</span></div>
<div class="bar"><i class="prog-bar" data-topic="{' '.join(SOLUTION_TOPICS)}" data-total="{total}"></i></div></a>""")
    return "".join(cards)


def build_solutions(topics, priorities):
    by_slug = {t["slug"]: t for t in topics}
    groups, options, buttons = [], [], []
    total = 0
    for slug in SOLUTION_TOPICS:
        topic = by_slug[slug]
        title = html.escape(topic["title"].removeprefix("Coding: "))
        count = len(topic["qs"])
        options.append(f'<option value="{slug}">{title} ({count})</option>')
        buttons.append(f'<button type="button" data-bank-topic="{slug}" aria-controls="bank" aria-pressed="false"><span>{title}</span><small>{count}</small></button>')
        rows = [f'<tr class="practice-group-heading"><th colspan="5" scope="rowgroup"><div class="practice-group-title"><h2><a href="../{url(slug + "/")}">{title}</a></h2><span class="practice-group-count" data-group-count>{count} questions</span></div></th></tr>']
        for q in topic["qs"]:
            total += 1
            qid = slug + "/" + q["slug"]
            rank = priorities.get(slug, {}).get(q["slug"], 2)
            rows.append(f"""<tr data-id="{qid}" data-t="{slug}" data-d="{q['d']}" data-priority="{rank}">
<td class="st"></td><td class="n">{total}</td>
<td class="practice-problem-name"><a href="../{url(qid + '/')}">{inline(q['q'])}</a></td>
<td class="practice-priority">{priority_stars({"priority": rank}, QUESTION_PRIORITY_LABELS)}</td>
<td class="practice-difficulty">{badge(q['d'])}</td></tr>""")
        groups.append(f'<tbody data-practice-topic="{slug}">{"".join(rows)}</tbody>')
    body = f"""
<section class="wrap pagehead practice-head">
<div class="crumbs"><a href="../{url('')}">Topics</a> / Coding Solutions</div>
<h1>Coding Solutions</h1>
<p class="lead">Choose a subtopic and open a question to read its solution. Select a section heading to browse all its answers together.</p>
<div class="filters bank practice-filters">
<input id="bankQ" type="search" aria-label="Search solutions" placeholder="Search solutions…">
<select id="bankT" aria-label="Select a subtopic"><option value="">All subtopics</option>{''.join(options)}</select>
<select id="bankP" aria-label="Interview priority"><option value="">All star ratings</option><option value="3">★★★</option><option value="2">★★</option><option value="1">★</option></select>
<select id="bankD" aria-label="Difficulty"><option value="">All levels</option><option value="E">Easy</option><option value="M">Medium</option><option value="H">Hard</option></select>
<label class="chk"><input type="checkbox" id="bankTodo"> Hide completed</label>
<button type="button" class="ghost sm" id="bankReset">Clear filters</button><span class="count" id="bankCount" role="status"></span></div></section>
<section class="wrap practice-list">
<aside class="practice-topics" aria-label="Filter solutions by subtopic"><h2>Subtopics</h2>
<button type="button" data-bank-topic="" aria-pressed="true" aria-controls="bank"><span>All</span><small>{total}</small></button>
{''.join(buttons)}</aside>
<div class="practice-table"><table class="tbl practice-grouped" id="bank">
<thead><tr><th>Status</th><th>#</th><th>Question</th><th>Priority</th><th>Difficulty</th></tr></thead>
{''.join(groups)}</table><p id="practiceEmpty" hidden>No matching solutions. Try changing your filters.</p></div></section>"""
    path = SOLUTION_PATH + "index.html"
    write(path, page(path, "Coding Solutions", body,
                     f"Browse {total} embedded coding interview solutions by subtopic, priority and difficulty.", "topics/"))


def build_topics(topics):
    # Keep priorities tied to stable permalinks even when questions are reordered.
    with open(os.path.join(CONTENT, "question-priorities.json"), encoding="utf-8") as f:
        topic_priorities = json.load(f)
    total = sum(len(t["qs"]) for t in topics)
    # topics index
    build_solutions(topics, topic_priorities)
    cards = topic_cards(topics, "../")
    write("topics/index.html", page("topics/index.html", "All Topics", f"""
<section class="wrap pagehead"><h1>Topics</h1><p class="lead">{len(topics)} topics · {total} interview questions with detailed answers. Start at the top and work down, or jump to what your next interview needs.</p></section>
<section class="wrap grid cards">{cards}</section>""", "All embedded systems interview topics: C, pointers, Embedded C, RTOS, ARM Cortex-M, protocols, Linux drivers.", "topics/"))

    for t in topics:
        seo_title, seo_desc = TOPIC_SEO.get(t["slug"], (f"{t['title']} Interview Questions and Answers", t.get("desc", "")))
        if t["slug"] in ("embedded-c", "arm-architecture"):
            seo_title = f"{len(t['qs'])} {seo_title}"
        rows = []
        priorities = topic_priorities.get(t["slug"], {})
        priority_filters = ""
        if priorities:
            options = "".join(
                f'<label class="f"><input type="checkbox" value="{rank}" autocomplete="off"> '
                f'<span class="problem-stars" aria-hidden="true">{"★" * rank}</span> {label}</label>'
                for rank, label in QUESTION_PRIORITY_LABELS.items()
            )
            priority_filters = (
                '<div class="filters practice-priority-help" id="priorityFilters" role="group" '
                'aria-label="Filter by interview priority"><strong>Interview priority</strong>'
                f'{options}<span class="muted" role="status" id="priorityCount"></span></div>'
            )
        for i, q in enumerate(t["qs"], 1):
            qid = f"{t['slug']}/{q['slug']}"
            # New questions in rated sections start at medium priority.
            rank = priorities.get(q["slug"], 2) if priorities else None
            stars = priority_stars({"priority": rank}, QUESTION_PRIORITY_LABELS) + " " if rank else ""
            priority_attr = f' data-priority="{rank}"' if rank else ""
            rows.append(f"""<details class="qa" id="{q['slug']}" data-id="{qid}" data-d="{q['d']}"{priority_attr}>
<summary><span class="num">{i:02d}</span><span class="qt">{stars}{inline(q['q'])}</span>{badge(q['d'])}<span class="tick" title="Mark as done">✓</span></summary>
<div class="ans">{md(q['md'])}<p class="permalink"><a href="{url(q['slug'] + '/')}">Open as page →</a> <button class="mark" data-id="{qid}">Mark as done</button></p></div>
</details>""")
        schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": seo_title,
                  "description": seo_desc, "url": SITE_URL + "/topics/" + t["slug"] + "/"}
        related = ""
        if t["slug"] == "embedded-c":
            related = f"""
<div class="prose seo-intro">
<h2>Embedded C interview preparation for freshers and experienced engineers</h2>
<p><strong>Warm-up question.</strong> A status register clears each flag when you write a 1 to that bit. Bits 2 and 5 are set. How do you clear only bit 2? For a register made entirely of write-one-to-clear flags, write <code>STATUS = 1u &lt;&lt; 2;</code>. Using <code>|=</code> would read both flags and write both ones back, clearing bit 5 too.</p>
<p>Review volatile, interrupt handling, startup code and linker scripts below. Test your understanding with the <a href="../../{url('problems/')}">embedded C coding interview questions</a>, revise <a href="../{url('c-programming/')}">C programming interview questions</a> and <a href="../{url('pointers-memory/')}">pointers and memory</a>, or browse the <a href="../../{url('questions/')}">complete embedded interview question bank</a>.</p>
</div>"""
        if t["slug"] in TOPIC_DEBUG_SCENARIOS:
            related += topic_debug_scenario(t["slug"])
        body = f"""
<section class="wrap pagehead"><div class="crumbs"><a href="../{url('')}">Topics</a> / {html.escape(t['title'])}</div>
<h1><span class="ticon" aria-hidden="true">{t.get('icon','')}</span>{html.escape(seo_title)}</h1>
<div class="lead">{md(t['intro'])}</div>
{related}
{topic_guide(t)}
<p class="byline">Written by <a href="../../{url('about/')}">Brijesh Pratap Singh</a>, senior embedded software engineer (Qualcomm, Intel, Boeing)</p>
<div class="meta"><span>{len(t['qs'])} questions</span><span>Level: {t.get('level','')}</span><span class="prog" data-topic="{t['slug']}" data-total="{len(t['qs'])}"></span></div>
{priority_filters}<div class="filters" data-target=".qa"><button class="f on" data-f="all">All</button><button class="f" data-f="E">Easy</button><button class="f" data-f="M">Medium</button><button class="f" data-f="H">Hard</button><button class="f" data-f="todo">Not done</button><button class="ghost" id="expandAll">Expand all</button></div>
</section>
<section class="wrap qlist">{''.join(rows)}</section>"""
        write(f"topics/{t['slug']}/index.html", page(f"topics/{t['slug']}/index.html",
              seo_title, body, seo_desc, "topics/", schema))

        # single question pages
        for i, q in enumerate(t["qs"]):
            prev = t["qs"][i - 1] if i > 0 else None
            nxt = t["qs"][i + 1] if i + 1 < len(t["qs"]) else None
            qid = f"{t['slug']}/{q['slug']}"
            pn = '<div class="pn">' + (f'<a href="../{url(prev["slug"] + "/")}">← {inline(prev["q"])}</a>' if prev else "<span></span>") + \
                 (f'<a class="r" href="../{url(nxt["slug"] + "/")}">{inline(nxt["q"])} →</a>' if nxt else "<span></span>") + "</div>"
            search_title, description = QUESTION_SEO.get(qid) or (q["q"], plain(q["md"]))
            schema = {"@context": "https://schema.org", "@type": "Article", "headline": q["q"],
                      "description": description, "author": AUTHOR,
                      "mainEntityOfPage": SITE_URL + "/topics/" + t["slug"] + "/" + q["slug"] + "/"}
            body = f"""
<article class="wrap narrow single">
<div class="crumbs"><a href="../../{url('')}">Topics</a> / <a href="../{url('')}">{html.escape(t['title'])}</a> / Q{i+1}</div>
<h1>{inline(q['q'])}</h1>
<div class="meta">{badge(q['d'])}<span>{html.escape(t['title'])}</span><button class="mark" data-id="{qid}">Mark as done</button></div>
<div class="prose">{md(q['md'])}{worked_example(qid)}</div>
<p class="byline">Written by <a href="../../../{url('about/')}">Brijesh Pratap Singh</a>, senior embedded software engineer</p>
<p class="muted">Continue learning: <a href="../{url('')}">{html.escape(seo_title)}</a> · <a href="../../../{url('questions/')}">All embedded interview questions</a> · <a href="../../../{url('problems/')}">Embedded C/C++ coding practice</a></p>
{pn}
</article>"""
            write(f"topics/{t['slug']}/{q['slug']}/index.html",
                  page(f"topics/{t['slug']}/{q['slug']}/index.html", search_title, body, description, "topics/", schema))


def topic_card(t, root):
    return f"""<a class="card" href="{root}{url('topics/' + t['slug'] + '/')}">
<div class="ticon">{t.get('icon','')}</div><h3>{html.escape(t['title'])}</h3><p>{html.escape(t.get('desc',''))}</p>
<div class="cardfoot"><span>{len(t['qs'])} questions</span><span class="lvl">{t.get('level','')}</span></div>
<div class="bar"><i class="prog-bar" data-topic="{t['slug']}" data-total="{len(t['qs'])}"></i></div></a>"""


def build_question_bank(topics):
    rows = []
    total = sum(len(t["qs"]) for t in topics)
    for t in topics:
        for q in t["qs"]:
            rows.append(f'<tr data-d="{q["d"]}" data-t="{t["slug"]}" data-id="{t["slug"]}/{q["slug"]}"><td class="st"></td>'
                        f'<td><a href="../{url("topics/" + t["slug"] + "/" + q["slug"] + "/")}">{inline(q["q"])}</a></td>'
                        f'<td class="tt">{html.escape(t["title"])}</td><td>{badge(q["d"])}</td></tr>')
    # An index alone is less useful for a searcher than a selection of actual
    # answers. Resolve links against the existing question objects, not guessed URLs.
    samples = [
        ("microcontrollers-arm", "What is the difference between a microcontroller and a microprocessor?", "A microcontroller combines a CPU, memory and peripherals on one chip, often for dedicated control tasks. A microprocessor generally relies on external memory and peripherals and is common in systems requiring more processing power."),
        ("embedded-c", "What is volatile and when must you use it?", "volatile tells the compiler that an object's value may change outside its ordinary view and that the accesses required by the abstract machine must be performed. Use it for suitable memory-mapped registers and interrupt-shared flags; it does not provide atomicity or synchronization."),
        ("embedded-c", "Does volatile make a variable thread-safe or atomic?", "No. Volatile does not make read-modify-write operations indivisible, establish inter-thread happens-before, or supply a memory barrier. Use atomics, locks or a suitable interrupt critical section."),
        ("c-programming", "What does the static keyword do in different contexts?", "A block-scope static object has static storage duration and retains its value across calls. At file scope, static gives an object or function internal linkage."),
        ("pointers-memory", "What is the difference between stack and heap?", "A stack typically holds call frames and automatic objects, with predictable allocation and release as functions enter and exit. A heap supports dynamic allocation and requires explicit lifetime management in C; fragmentation and allocation latency matter in firmware."),
        ("bit-manipulation", "How do you set, clear, toggle and check the nth bit?", "For a valid zero-based bit index n, form an unsigned mask 1u << n. OR sets, AND with the complement clears, XOR toggles, and AND followed by a nonzero comparison tests the bit."),
        ("embedded-c", "What is an ISR and what are the rules for writing one?", "An interrupt service routine handles an interrupt event. Keep it short, acknowledge the hardware as required, avoid blocking operations, and transfer lengthy work to a task or deferred handler."),
        ("embedded-c", "What is a linker script and what does it contain?", "A linker script describes how input sections map into output sections and memory regions. It defines placement, addresses and symbols used by startup code to initialize data and BSS."),
        ("rtos", "What is an RTOS? How is it different from a general-purpose operating system like Linux?", "An RTOS is designed for predictable timing and meeting real-time deadlines. A general-purpose OS usually prioritizes overall throughput and responsiveness; real-time Linux configurations can improve bounded scheduling latency."),
        ("rtos", "What is the difference between a mutex, binary semaphore and counting semaphore?", "A mutex protects shared state with ownership. A binary semaphore represents a single available event or resource, while a counting semaphore represents multiple available resources or events. Mutexes may support priority inheritance."),
        ("linux-device-drivers", "What is the device tree and why is it used?", "A device tree describes hardware to the operating system, including compatible devices, register ranges, interrupts, clocks and other resources. The kernel uses it to discover devices and match suitable drivers."),
        ("microcontrollers-arm", "What causes a HardFault and how do you debug one?", "Inspect fault status registers and the saved exception frame, particularly PC, LR and xPSR. Correlate the fault address and disassembly with the firmware's ELF or map file, accounting for precise versus imprecise faults."),
    ]
    lookup = {(t["slug"], q["q"]): q["slug"] for t in topics for q in t["qs"]}
    sample_cards = []
    for topic, question, answer in samples:
        slug = lookup[(topic, question)]
        sample_cards.append(f'<article class="qa seo-sample"><h3>{html.escape(question)}</h3><p>{html.escape(answer)}</p><a href="../{url("topics/" + topic + "/" + slug + "/")}">Read full answer and follow-up questions →</a></article>')
    top_links = "".join(f'<li><a href="../{url("topics/" + t["slug"] + "/")}">{html.escape(TOPIC_SEO.get(t["slug"], (t["title"] + " interview questions", ""))[0])}</a> <span class="muted">({len(t["qs"])} questions)</span></li>' for t in topics)
    featured_indexes = (0, 1, 6, 8)
    featured_cards = "".join(sample_cards[i] for i in featured_indexes)
    more_cards = "".join(card for i, card in enumerate(sample_cards) if i not in featured_indexes)
    opts = "".join(f'<option value="{t["slug"]}">{html.escape(t["title"])}</option>' for t in topics)
    body = f"""
<section class="wrap pagehead"><h1>{total} Embedded Systems Interview Questions and Answers</h1><p class="lead">Prepare for embedded software, firmware, BSP and Linux driver interviews with {total} embedded interview questions and answers for freshers and experienced engineers. Learn Embedded C, pointers, bit manipulation, ARM Cortex-M, RTOS, I2C/SPI/UART/CAN and Linux device drivers.</p>
<p><a href="#common-questions">12 common interview questions</a> · <a href="#question-bank">Jump to all questions</a> · <a href="#scenarios">3 worked interview scenarios</a> · <a href="../{url('topics/embedded-c/')}">Embedded C interview questions</a> · <a href="../{url('problems/')}">Interactive coding practice</a></p>
<p class="byline">Written by <a href="../{url('about/')}">Brijesh Pratap Singh</a>, embedded software engineer with experience at Qualcomm, Intel and Boeing. Independent preparation resource.</p></section>
<section class="wrap prose" id="common-questions">
<h2>Start with four commonly asked embedded interview questions and answers</h2>
<p>Practise a concise answer before opening the full technical explanation and follow-up questions.</p>
{featured_cards}
<p><a href="#more-common-questions">Read eight more common interview questions</a> · <a href="#question-bank">Jump to the complete question bank</a></p>
</section>
<section class="wrap pagehead" id="question-bank"><h2>Complete embedded interview question bank</h2><p>Filter by topic and difficulty, open the detailed answer, and track your progress.</p>
<div class="filters bank"><input id="bankQ" type="search" placeholder="Filter questions…"><select id="bankT"><option value="">All topics</option>{opts}</select>
<select id="bankD"><option value="">All levels</option><option value="E">Easy</option><option value="M">Medium</option><option value="H">Hard</option></select>
<label class="chk"><input type="checkbox" id="bankTodo"> Hide done</label><span class="count" id="bankCount"></span></div></section>
<section class="wrap"><table class="tbl" id="bank"><thead><tr><th></th><th>Question</th><th>Topic</th><th>Level</th></tr></thead><tbody>{''.join(rows)}</tbody></table></section>
<section class="wrap prose" id="scenarios"><h2>Embedded software interview questions with worked examples</h2>{interview_cases()}</section>
<section class="wrap prose" id="more-common-questions"><h2>Eight more commonly asked embedded interview questions</h2><p>Continue practising concise model answers, then open the complete explanations.</p>{more_cards}</section>
<section class="wrap prose"><h2>Embedded systems interview questions by topic</h2><ul>{top_links}</ul>
<h2>How to prepare for an embedded systems interview</h2><p>For fresher roles, focus on C, memory layout, bitwise operators, microcontrollers, interrupts and communication protocols. For experienced roles, add RTOS scheduling, DMA, cache coherency, device drivers, debugging and design trade-offs. Practise explaining your own projects: requirements, constraints, failures, debugging steps and measurable results.</p><p>Use the <a href="../{url('roadmap/')}">embedded interview preparation roadmap</a> and the <a href="../{url('problems/')}">C and C++ coding problems with animated dry runs</a> to prepare for practical rounds.</p></section>"""
    write("questions/index.html", page("questions/index.html", f"{total} Embedded Systems Interview Questions and Answers", body,
          f"{total} embedded interview questions and answers for freshers and experienced engineers. Embedded C, ARM, RTOS, Linux drivers and coding practice.", "questions/", {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{total} Embedded Systems Interview Questions and Answers", "url": SITE_URL + "/questions/", "author": AUTHOR}))


def section_body(body):
    """split '## Name' sections of a problem file"""
    secs = {}
    for part in re.split(r"^## ", body, flags=re.M)[1:]:
        name, _, txt = part.partition("\n")
        secs[name.strip().lower()] = txt.strip()
    return secs


def cpp_compatible(code, slug):
    """Keep embedded C function signatures, adapting language differences."""
    replacements = {
        "implement-memmove": [("unsigned char *d = dst;", "auto *d = static_cast<unsigned char *>(dst);"),
                             ("const unsigned char *s = src;", "auto *s = static_cast<const unsigned char *>(src);")],
        "implement-memcpy": [("unsigned char *d = dst;", "auto *d = static_cast<unsigned char *>(dst);"),
                            ("const unsigned char *s = src;", "auto *s = static_cast<const unsigned char *>(src);"),
                            ("/* void * converts implicitly in C */", "/* explicit conversion in C++ */")],
        "implement-memset": [("unsigned char *b=p;", "auto *b=static_cast<unsigned char *>(p);")],
        "memory-pool": [("block_t *b = p;", "auto *b = static_cast<block_t *>(p);")],
        "aligned-malloc": [("uint8_t *p = aligned_alloc_x(aligns[i], 100);",
                            "auto *p = static_cast<uint8_t *>(aligned_alloc_x(aligns[i], 100));")],
        "remove-duplicates-hash": [("slot_t *tab = calloc(cap, sizeof *tab);",
                                    "auto *tab = static_cast<slot_t *>(calloc(cap, sizeof(slot_t)));")],
        "sorted-array-frequencies": [("(struct frequency){a[i],j-i}", "frequency{a[i],j-i}")],
    }
    for old, new in replacements.get(slug, []):
        code = code.replace(old, new)
    if slug == "ring-buffer":
        code = code.replace("#include <stdbool.h>", "#include <atomic>")
        code = code.replace("volatile uint32_t head;", "std::atomic<uint32_t> head;")
        code = code.replace("volatile uint32_t tail;", "std::atomic<uint32_t> tail;")
        code = code.replace('#define COMPILER_BARRIER() __asm__ volatile("" ::: "memory")\n\n', "")
        code = code.replace("r->head = r->tail = 0;", "r->head.store(0); r->tail.store(0);")
        code = code.replace("return r->head - r->tail;", "return r->head.load() - r->tail.load();")
        code = code.replace("uint32_t h = r->head;", "uint32_t h = r->head.load(std::memory_order_relaxed);")
        code = code.replace("h - r->tail == RB_SIZE", "h - r->tail.load(std::memory_order_acquire) == RB_SIZE")
        code = code.replace("uint32_t t = r->tail;", "uint32_t t = r->tail.load(std::memory_order_relaxed);")
        code = code.replace("r->head == t", "r->head.load(std::memory_order_acquire) == t")
        code = re.sub(r"^ *COMPILER_BARRIER\(\);[^\n]*\n", "", code, flags=re.M)
        code = code.replace("r->head = h + 1u;", "r->head.store(h + 1u, std::memory_order_release);")
        code = code.replace("r->tail = t + 1u;", "r->tail.store(t + 1u, std::memory_order_release);")
        code = code.replace("r.head = r.tail = 0xFFFFFFFEu;", "r.head.store(0xFFFFFFFEu); r.tail.store(0xFFFFFFFEu);")
    # C++ standard-library headers and qualified names, without changing the
    # low-level problem interfaces or requiring heavyweight STL abstractions.
    headers = {
        "stdio.h": "cstdio", "stdint.h": "cstdint", "stddef.h": "cstddef",
        "stdlib.h": "cstdlib", "string.h": "cstring", "limits.h": "climits",
    }
    code = re.sub(r"(?m)^#include <stdbool\.h>\n", "", code)
    code = re.sub(r"(?m)^#include <([^>]+)>", lambda m:
                  "#include <" + headers.get(m.group(1), m.group(1)) + ">", code)
    # Skip comments and string/character literals, so expected output stays intact.
    tokens = re.compile(r'''//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|(?<![:\w])(?:u?int(?:8|16|32|64|ptr|max)_t|size_t|ptrdiff_t|printf|puts|malloc|calloc|realloc|free|memcmp|memset|memcpy|memmove|strcmp|strlen|NULL)\b''')
    def qualify(m):
        word = m.group(0)
        if word.startswith(("/", '"', "'")):
            return word
        return "nullptr" if word == "NULL" else "std::" + word
    code = tokens.sub(qualify, code)
    code = re.sub(r"\b([A-Za-z_]\w*)\(void\)", r"\1()", code)
    return code


def problem_sources(p):
    """Return editable starter, test harness and reference solution for each language."""
    s = section_body(p["body"])
    def fenced(section, lang):
        fence = chr(96) * 3
        m = re.search(r"^" + re.escape(fence + lang) + r"\n(.*?)" + fence, s.get(section, ""), re.S | re.M)
        return m.group(1) if m else ""
    def split(starter, sol):
        ti = starter.find(TEST_MARK)
        return ((starter[:ti] if ti >= 0 else starter).rstrip() + "\n",
                starter[ti:] if ti >= 0 else "", sol.rstrip() + "\n")
    starter, sol = fenced("starter code", "c"), fenced("solution", "c")
    cpp_starter = fenced("starter code c++", "cpp") or cpp_compatible(starter, p["slug"])
    cpp_sol = fenced("solution c++", "cpp") or cpp_compatible(sol, p["slug"])
    return {"c": split(starter, sol), "cpp": split(cpp_starter, cpp_sol)}


def solution_guide_html(guide, slug, frames):
    """Render a problem-specific algorithm, example, trace and complexity."""
    def items(values):
        return "".join(f"<li>{html.escape(v)}</li>" for v in values)
    return f"""
<div class="solution-guide">
<h2>Approach and algorithm</h2>
<ol>{items(guide["steps"])}</ol>
<h2>Worked example</h2>
<p class="solution-example">{html.escape(guide["example"])}</p>
<h2>Step-by-step dry run</h2>
{render_visual_trace(slug, frames)}
<h3>Written walkthrough</h3>
<ol class="solution-trace">{items(guide["dryrun"])}</ol>
<h2>Time and space complexity</h2>
<p class="solution-complexity">{html.escape(guide["complexity"])}</p>
</div>"""


from visual_trace import render_visual_trace, validate_traces


PROBLEM_TOPICS = (
    "Bit Manipulation", "Arrays, Sorting & Searching", "Strings", "Linked Lists",
    "Stacks & Queues", "Ring Buffers", "Pointers & Memory Management",
    "Trees, Heaps & Caches", "Drivers & Peripherals", "Protocols & Parsing",
    "Concurrency & RTOS", "Startup & Boot", "Signal Processing",
    "Virtualization & Systems Programming",
)
PRIORITY_LABEL = {3: "Most important", 2: "Important", 1: "Lower priority"}


def priority_stars(p, labels=PRIORITY_LABEL):
    rank = int(p["priority"])
    label = f"{rank} of 3 stars: {labels[rank]}"
    return (f'<span class="problem-stars priority-{rank}" role="img" aria-label="{label}" title="{label}">'
            f'<span aria-hidden="true">{"★" * rank}<span class="star-empty">{"☆" * (3-rank)}</span></span></span>')


def ai_practice_origin():
    with open(os.path.join(CONTENT, "ai-practice-config.json"), encoding="utf-8") as f:
        return html.escape(json.load(f).get("api", ""), quote=True)


def coding_starter_challenges(problems):
    # Keep the links tied to the real coding bank; the exercises have tested
    # solutions and interactive dry runs already, so do not create duplicate pages.
    recommendations = [
        ("count-set-bits", "Clear the lowest set bit without scanning every bit."),
        ("swap-nibbles-endian", "Reverse byte order and explain why host endianness matters."),
        ("register-field", "Extract or replace selected register bits without corrupting other fields."),
        ("reverse-bits-32", "Reverse a fixed-width bit pattern and reason about unsigned shifts."),
    ]
    by_slug = {p["slug"]: p for p in problems}
    cards = "".join(
        f'<li><a href="{url(slug + "/")}">{html.escape(by_slug[slug]["title"])}</a> — {html.escape(description)}</li>'
        for slug, description in recommendations if slug in by_slug
    )
    if not cards:
        return ""
    return ('<section class="prose seo-intro" id="coding-starter-challenges">'
            '<h2>Start with these embedded coding interview questions</h2>'
            '<p>Each challenge tests a different low-level C/C++ skill. Try the problem before reading the solution.</p>'
            f'<ul>{cards}</ul></section>')


def build_problems(problems):
    ai_api = ai_practice_origin()
    with open(os.path.join(CONTENT, "solution_guides.json"), encoding="utf-8") as guide_file:
        guides = json.load(guide_file)
    expected = {p["slug"] for p in problems}
    with open(os.path.join(CONTENT, "visual_traces.json"), encoding="utf-8") as trace_file:
        traces = json.load(trace_file)
    validate_traces(traces, expected)
    if expected != set(guides):
        raise ValueError(f"Solution guide coverage mismatch: missing={expected - set(guides)}, extra={set(guides) - expected}")
    for slug, guide in guides.items():
        if len(guide["steps"]) < 2 or len(guide["dryrun"]) < 2 or not guide["example"] or not guide["complexity"]:
            raise ValueError(f"Incomplete solution guide: {slug}")
    if any(p.get("priority") not in ("1", "2", "3") or p.get("category") not in PROBLEM_TOPICS for p in problems):
        raise ValueError("Every coding problem requires a valid topic and interview priority")
    # Number the final displayed order; stable slugs keep links and progress intact.
    problems = sorted(problems, key=lambda p: (PROBLEM_TOPICS.index(p["category"]), -int(p["priority"]), int(p["order"])))
    display_numbers = {p["slug"]: i for i, p in enumerate(problems, 1)}
    cats = [c for c in PROBLEM_TOPICS if any(p["category"] == c for p in problems)]
    rows = []
    for cat in cats:
        topic_id = slugify(cat)
        items = [p for p in problems if p["category"] == cat]
        group = [f'<tr class="practice-group-heading"><th colspan="5" scope="rowgroup"><div class="practice-group-title"><h2>{html.escape(cat)}</h2><span class="practice-group-count" data-group-count>{len(items)} questions</span></div></th></tr>']
        for p in items:
            group.append(f'<tr data-d="{p["difficulty"]}" data-t="{topic_id}" data-priority="{p["priority"]}" data-id="p/{p["slug"]}"><td class="st"></td><td class="n">{display_numbers[p["slug"]]}</td>'
                         f'<td class="practice-problem-name"><a href="{url(p["slug"] + "/")}">{html.escape(p["title"])}</a></td><td class="practice-priority">{priority_stars(p)}</td><td class="practice-difficulty">{badge(p["difficulty"])}</td></tr>')
        rows.append(f'<tbody data-practice-topic="{topic_id}">{"".join(group)}</tbody>')
    opts = "".join(f'<option value="{slugify(c)}">{html.escape(c)} ({sum(p["category"] == c for p in problems)})</option>' for c in cats)
    topic_buttons = "".join(
        f'<button type="button" data-bank-topic="{slugify(c)}" aria-pressed="false" aria-controls="bank">'
        f'<span>{html.escape(c)}</span><small>{sum(p["category"] == c for p in problems)}</small></button>'
        for c in cats
    )
    priority_opts = "".join(f'<option value="{rank}">{"★" * rank} — {PRIORITY_LABEL[rank]} ({sum(int(p["priority"]) == rank for p in problems)})</option>' for rank in (3, 2, 1))
    starter_challenges = coding_starter_challenges(problems)
    body = f"""
<section class="wrap pagehead practice-head"><div class="practice-hero"><div><p class="practice-kicker">EMBEDDED INTERVIEW / PRACTICE</p><h1>Embedded C and C++ Coding Interview Questions</h1><p class="lead">Build real embedded engineering skills, one problem at a time. Practice bit manipulation, memory, drivers, buffers, algorithms and RTOS patterns in an interactive C/C++ workspace.</p><a class="btn" id="continuePractice" href="{url(problems[0]['slug'] + '/')}">Start practicing →</a></div><aside class="practice-progress"><span>Your progress</span><strong id="practiceSolved">0 / {len(problems)}</strong><progress id="practiceProgress" max="{len(problems)}" value="0"></progress><div class="practice-levels"><span class="level-e">Easy · <b id="practiceE">0</b> / {sum(p['difficulty'] == 'E' for p in problems)}</span><span class="level-m">Medium · <b id="practiceM">0</b> / {sum(p['difficulty'] == 'M' for p in problems)}</span><span class="level-h">Hard · <b id="practiceH">0</b> / {sum(p['difficulty'] == 'H' for p in problems)}</span></div><small>Sign in to sync progress across devices.</small></aside></div>
<p>Practise embedded C interview coding questions with tested C and C++ solutions, step-by-step explanations and interactive animated dry runs. For theory rounds, use the <a href="../{url('topics/embedded-c/')}">Embedded C interview questions and answers</a> or the <a href="../{url('questions/')}">embedded systems interview question bank</a>.</p>
{starter_challenges}
<div class="practice-list-title"><h2>Problems by topic</h2><span>{len(cats)} topics · {len(problems)} questions · C &amp; C++</span></div>
<p class="practice-priority-help"><span class="problem-stars" aria-hidden="true">★★★</span> Most important · <span class="problem-stars" aria-hidden="true">★★</span> Important · <span class="problem-stars" aria-hidden="true">★</span> Lower priority. Ratings are recommended interview preparation priorities, not measured company question frequency. Difficulty is separate.</p>
<div class="filters bank practice-filters"><input id="bankQ" type="search" aria-label="Search coding problems" placeholder="Filter problems…"><select id="bankT" aria-label="Filter by topic"><option value="">All topics</option>{opts}</select>
<select id="bankP" aria-label="Filter by interview priority"><option value="">All star ratings</option>{priority_opts}</select>
<select id="bankD" aria-label="Filter by difficulty"><option value="">All levels</option><option value="E">Easy</option><option value="M">Medium</option><option value="H">Hard</option></select>
<label class="chk"><input type="checkbox" id="bankTodo"> Hide solved</label><button type="button" class="ghost sm" id="bankReset">Clear filters</button><span class="count" id="bankCount" role="status" aria-live="polite"></span></div></section>
<section class="wrap practice-list">
<aside class="practice-topics" aria-label="Filter coding problems by topic">
<h2>Topics</h2>
<button type="button" data-bank-topic="" aria-pressed="true" aria-controls="bank"><span>All</span><small>{len(problems)}</small></button>
{topic_buttons}
</aside>
<div class="practice-table"><table class="tbl practice-grouped" id="bank"><thead><tr><th aria-label="Status">Status</th><th>#</th><th>Problem</th><th>Priority</th><th>Difficulty</th></tr></thead>{''.join(rows)}</table><p id="practiceEmpty" hidden>No matching problems. Try changing your filters.</p></div></section>"""
    write("problems/index.html", page("problems/index.html", "Embedded C and C++ Coding Interview Questions", body,
          f"{len(problems)} embedded C and C++ coding interview questions with online tests, solutions, animated dry runs, bit manipulation, arrays, drivers and RTOS.", "problems/", {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Embedded C and C++ Coding Interview Questions", "url": SITE_URL + "/problems/"}))

    # Keep the previous combined exercise URL usable for existing bookmarks.
    legacy_links = "".join(f'<li><a href="../{url(slug + "/")}">{title}</a></li>'
                           for slug, title in [("set-bit", "Set a Bit"), ("clear-bit", "Clear a Bit"),
                                               ("check-bit", "Check if a Bit Is Set"), ("toggle-bit", "Toggle a Bit")])
    legacy_body = f'<section class="wrap narrow single"><h1>Bit manipulation practice</h1><p>This combined exercise is now four separate problems.</p><ol>{legacy_links}</ol><p><a href="../{url("")}">All coding problems</a></p><div id="legacyBitDraft" hidden><h2>Previous saved code</h2><p>Your old combined exercise draft is available below for copying.</p><div id="legacyBitDrafts"></div></div></section>'
    write("problems/set-clear-toggle-bits/index.html", page("problems/set-clear-toggle-bits/index.html", "Bit manipulation practice", legacy_body, "Practice setting, clearing, checking and toggling bits in four separate exercises.", "problems/"))

    for i, p in enumerate(problems):
        s = section_body(p["body"])
        sources = problem_sources(p)
        user_code, tests, sol_user = sources["c"]
        cpp_user, cpp_tests, cpp_sol = sources["cpp"]
        c_solution_html = md(chr(96)*3 + "c\n" + sol_user + chr(96)*3)
        cpp_solution_html = md(chr(96)*3 + "cpp\n" + cpp_sol + chr(96)*3)
        guide_html = solution_guide_html(guides[p["slug"]], p["slug"], traces[p["slug"]])
        cpp_note = ("<p>In C++, atomic indices use acquire/release ordering to publish data safely between producer and consumer.</p>"
                    if p["slug"] == "ring-buffer" else "")
        nxt = problems[i + 1] if i + 1 < len(problems) else None
        prv = problems[i - 1] if i > 0 else None
        pn = '<div class="pn">' + (f'<a href="../{url(prv["slug"] + "/")}">← {html.escape(prv["title"])}</a>' if prv else "<span></span>") + \
             (f'<a class="r" href="../{url(nxt["slug"] + "/")}">{html.escape(nxt["title"])} →</a>' if nxt else "<span></span>") + "</div>"
        body = f"""
<div class="ide practice-ide">
<section class="ide-left">
<div class="workspace-label"><span>▤ &nbsp; Description</span><span>Problem {display_numbers[p["slug"]]} / {len(problems)}</span></div>
<div class="crumbs"><a href="../{url('')}">← All problems</a> · <a href="../{url('')}?topic={slugify(p['category'])}">{html.escape(p['category'])}</a></div>
<h1>{display_numbers[p["slug"]]}. {html.escape(p['title'])}</h1>
<div class="meta">{badge(p['difficulty'])}{priority_stars(p)}<span class="problem-priority-label">{PRIORITY_LABEL[int(p["priority"])]}</span><button class="mark" data-id="p/{p['slug']}">Mark as solved</button></div>
<div class="tabs" role="tablist">
<button class="tab on" data-tab="t-problem">Problem</button><button class="tab" data-tab="t-hint">Hint</button><button class="tab" data-tab="t-sol">Solution</button><button class="tab" data-tab="t-exp">Explanation</button><button class="tab" data-tab="t-ai">AI Evaluation</button>
</div>
<div class="tabpane prose on" id="t-problem">{md(s.get('problem',''))}</div>
<div class="tabpane prose" id="t-hint">{md(s.get('hint','Think about the constraints first.'))}</div>
<div class="tabpane prose" id="t-sol">
<h2>Reference solution</h2>
<div class="solution-toolbar"><label for="solutionLang">Solution language</label><select id="solutionLang" aria-label="Reference solution language"><option value="c">C</option><option value="cpp">C++</option></select><button class="ghost sm" id="copySol">Copy solution</button></div>
<p class="solution-language-note">Choose a language independently of the editor. Both implementations use the same tested interface and embedded-friendly algorithm.</p>
<div id="solution-c">{c_solution_html}</div><div id="solution-cpp" hidden>{cpp_note}{cpp_solution_html}</div>
<p><button class="btn" id="loadSol">Load selected solution into editor &amp; run tests</button></p>
{guide_html}
<h2>Explanation and trade-offs</h2>
{md(s.get('explanation',''))}
</div>
<div class="tabpane prose" id="t-exp">{guide_html}<h2>Explanation and trade-offs</h2>{md(s.get('explanation',''))}</div>
<div class="tabpane prose" id="t-ai">
<link rel="stylesheet" href="../../static/ai-practice.css?v={ASSET_V}">
<div class="ai-panel" id="ai-code-panel" data-item="p/{p['slug']}" data-api="{ai_api}" data-title="{html.escape(p["title"])}">
<h2>AI Code Evaluation</h2>
<div hidden>
<p class="ai-muted">Quick feedback and a suggested solution. Tests are optional; AI feedback is advisory.</p>
<details id="ai-run"><summary>Compiler and tests</summary><pre id="ai-current">Run tests to see results for this code.</pre><button class="ghost sm" id="ai-run-btn" type="button">Run tests</button></details>
<div id="ai-access">
<button type="button" class="btn" id="ai-site-login">Sign in or create account</button><p>Unlimited free code reviews for guests and signed-in users. Sign in to save your review history.</p>
<details><summary>Beta invite</summary><form id="ai-login"><label>Beta invite code<input id="ai-code-invite" type="password" maxlength="200" autocomplete="off" required></label>
<button class="btn" id="ai-unlock" disabled>Use invite code</button></form></details>
</div>
<div id="ai-account" hidden><div class="ai-actions"><b id="ai-user"></b><button id="ai-logout" class="ghost sm">Sign out</button></div>

<details id="ai-history"><summary>Review history <span id="ai-count"></span></summary><div id="ai-list"></div><button class="ghost sm" id="ai-clear">Delete review history</button></details>
</div>
<p class="ai-muted" id="ai-quota"></p>
</div>
<form id="ai-code-form">
<p hidden class="ai-muted" id="ai-review-notice">By clicking AI review, you send your code, problem and test observations to OpenAI for evaluation. <span id="ai-save-note">Guest submissions are not saved in review history.</span> Do not submit confidential code. <a href="../../privacy/">Privacy policy</a>.</p>
<button class="btn" id="ai-code-submit" type="submit" disabled>AI review</button></form>
<p id="ai-code-status" role="status" aria-live="polite">Checking AI availability…</p>
<div id="ai-code-result" hidden>
<div class="ai-quick-score"><strong id="ai-code-total"></strong><span>AI score</span><span>Time: <b id="ai-code-time"></b> · Space: <b id="ai-code-space"></b></span></div>
<details><summary>Score breakdown</summary><div class="ai-scores"><div class="ai-score-row"><span>Correctness (40%)</span><progress id="ai-bar-correctness" max="100" value="0" aria-label="Correctness"></progress><strong id="ai-val-correctness">—</strong></div>
<div class="ai-score-row"><span>Complexity (20%)</span><progress id="ai-bar-complexity" max="100" value="0" aria-label="Complexity"></progress><strong id="ai-val-complexity">—</strong></div>
<div class="ai-score-row"><span>Edge cases (20%)</span><progress id="ai-bar-edge_cases" max="100" value="0" aria-label="Edge cases"></progress><strong id="ai-val-edge_cases">—</strong></div>
<div class="ai-score-row"><span>Code quality (20%)</span><progress id="ai-bar-code_quality" max="100" value="0" aria-label="Code quality"></progress><strong id="ai-val-code_quality">—</strong></div></div>
</details>
<div class="ai-quick-feedback"><p><b>Good:</b> <span id="ai-code-strengths"></span></p><p><b>Issue:</b> <span id="ai-code-issues"></span></p><p><b>Fix:</b> <span id="ai-code-improvements"></span></p></div>
<div id="ai-corrected" hidden><div class="ai-actions ai-corrected-heading"><h3>Suggested code</h3><button class="ghost sm" id="ai-copy-corrected" type="button">Copy code</button></div><pre class="ai-corrected-code"><code id="ai-corrected-code"></code></pre><p class="ai-muted">AI suggestion — run tests to verify.</p></div>
<details><summary id="ai-reviewed-title">Reviewed submission</summary><pre id="ai-snapshot"></pre><b>Test observations</b><pre id="ai-code-test"></pre></details>
</div></div></div>
<script src="../../static/ai-code.js?v={ASSET_V}" defer></script>
{pn}
</section>
<section class="ide-right">
<div class="workspace-label code-label"><span>&lt;/&gt; &nbsp; Code</span><span id="editorSaved">Saved locally</span></div>
<div class="edtop"><select id="codeLang" aria-label="Programming language" title="Select programming language"><option value="c">C (GCC)</option><option value="cpp">C++ (G++)</option></select><span class="file" id="codeFile">solution.c</span>
<span class="sp"></span><button class="ghost sm" id="resetCode" title="Restore the starter code">Reset</button><button class="ghost sm" id="copyCode">Copy</button><button class="btn run" id="runCode">▶ Run tests</button><button class="btn ai-review-primary" id="ai-code-open" type="button" aria-describedby="ai-toolbar-notice" title="Review sends your code to OpenAI">AI review</button></div>
<p class="ai-toolbar-notice" id="ai-toolbar-notice">AI review sends code to OpenAI. Reviews are saved for signed-in users for up to 30 days. <span id="rank-note" role="status"></span> Do not submit confidential code. <a href="../../privacy/">Privacy</a></p>
<div class="edwrap"><pre class="gutter" id="gutter" aria-hidden="true">1</pre><div class="code-layer"><pre id="codeHighlight" aria-hidden="true"></pre><textarea id="code" aria-label="Solution code editor" wrap="off" spellcheck="false" autocapitalize="off" autocomplete="off">{html.escape(user_code)}</textarea></div></div>
<div class="editor-footer"><span id="editorPosition">Ln 1, Col 1</span><span>Spaces: 4 · Ctrl / ⌘ + Space: suggest · Ctrl / ⌘ + Enter: run</span></div>
<div class="test-panel">
<div class="workspace-label test-label"><span>✓ &nbsp; Test cases</span><span id="testCount">Hidden checks</span></div>
<div class="test-intro">All test cases are hidden. Run tests to see aggregate results.</div>
<div id="testCases" class="case-list" hidden aria-hidden="true"></div>
<p id="hiddenCaseNote" class="hidden-case-note" aria-live="polite" hidden></p>
<div class="out" id="out"><div class="outhead"><span>Test result / Console</span><span class="muted" id="outStatus" role="status" aria-live="polite">Press Run tests to compile and execute.</span></div><pre id="outText"></pre></div>
</div>
<textarea id="starter" hidden>{html.escape(user_code)}</textarea><textarea id="tests" hidden>{html.escape(tests)}</textarea><textarea id="solsrc" hidden>{html.escape(sol_user)}</textarea>
<textarea id="starter-cpp" hidden>{html.escape(cpp_user)}</textarea><textarea id="tests-cpp" hidden>{html.escape(cpp_tests)}</textarea><textarea id="solsrc-cpp" hidden>{html.escape(cpp_sol)}</textarea>
</section>
</div>"""
        write(f"problems/{p['slug']}/index.html", page(f"problems/{p['slug']}/index.html", p["title"], body,
              plain(s.get("problem", "")), "problems/"))


def build_articles(articles):
    cards = "".join(f"""<a class="card art" href="{url(a['slug'] + '/')}"><span class="tag">{html.escape(a.get('tag',''))}</span><h3>{html.escape(a['title'])}</h3><p>{html.escape(a.get('desc',''))}</p><div class="cardfoot"><span>{reading_time(a['body'])} min read</span></div></a>""" for a in articles)
    write("articles/index.html", page("articles/index.html", "Articles", f"""
<section class="wrap pagehead"><h1>Articles</h1><p class="lead">Longer explanations of the ideas interviewers love to dig into.</p></section>
<section class="wrap grid cards">{cards}</section>""", "In-depth embedded systems articles: volatile, memory layout, Linux drivers, protocols, interrupts.", "articles/"))
    for a in articles:
        toc = "".join(f'<a href="#{slugify(h)}">{html.escape(h)}</a>' for h in re.findall(r"^## (.+)$", a["body"], re.M))
        body_html = md(a["body"])
        body_html = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{slugify(m.group(1))}">{m.group(1)}</h2>', body_html)
        schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a.get("desc", ""),
                  "datePublished": a.get("date", TODAY), "author": AUTHOR}
        write(f"articles/{a['slug']}/index.html", page(f"articles/{a['slug']}/index.html", a["title"], f"""
<article class="wrap narrow single">
<div class="crumbs"><a href="../{url('')}">Articles</a> / {html.escape(a.get('tag',''))}</div>
<h1>{html.escape(a['title'])}</h1>
<div class="meta"><button class="mark" data-id="article/{a['slug']}">Mark as read</button><span>{reading_time(a['body'])} min read</span><span>{a.get('date','')}</span></div>
<p class="byline">By <a href="../../{url('about/')}">Brijesh Pratap Singh</a> · Embedded software engineer</p>
{f'<nav class="toc"><b>On this page</b>{toc}</nav>' if toc else ''}
<div class="prose">{body_html}</div>
</article>""", a.get("desc", ""), "articles/", schema))


def reading_time(t):
    return max(1, round(len(t.split()) / 200))


def build_quiz():
    data = json.load(open(os.path.join(CONTENT, "quiz.json"), encoding="utf-8"))
    cats = sorted({q["cat"] for q in data})
    opts = "".join(f'<option>{html.escape(c)}</option>' for c in cats)
    body = f"""
<section class="wrap narrow pagehead"><h1>MCQ Quiz</h1><p class="lead">{len(data)} multiple-choice questions. Pick a category, answer 10 random questions, and read the explanation after each one.</p>
<div class="filters bank"><select id="quizCat"><option value="">All categories</option>{opts}</select><button class="btn" id="quizStart">Start quiz</button><span class="count" id="quizBest"></span></div></section>
<section class="wrap narrow"><div id="quiz" class="quiz"></div></section>
<script id="quizData" type="application/json">{json.dumps(data)}</script>"""
    write("quiz/index.html", page("quiz/index.html", "Embedded Systems MCQ Quiz", body,
          "Embedded C, RTOS, protocols and Linux kernel multiple-choice quiz with explanations.", "quiz/"))
    return len(data)


SYSTEMS_TITLE = "Embedded Systems Explained with Examples"
SYSTEMS_DESC = "Learn how embedded systems combine hardware and firmware. Follow a sensor reading from ADC to fan control and compare bare metal, RTOS and Linux."


def build_systems_guide():
    body = f"""
<article class="wrap narrow single">
<h1>What are embedded systems?</h1>
<div class="prose">
<p>An embedded system is a computer built into a product to perform a specific job. A washing machine controller reads sensors and drives a motor. A router forwards packets. Both combine hardware with software designed around the product’s timing, power and memory limits.</p>
<h2>How does an embedded system work?</h2>
<p>Consider a cooling fan that should speed up as a board gets hot. Follow one measurement through the system.</p>
<ol>
<li><strong>Input.</strong> A temperature sensor produces a voltage. A timer triggers the microcontroller’s analog-to-digital converter (ADC) every 100 ms.</li>
<li><strong>Processing.</strong> Firmware uses the sensor’s calibration curve to convert the sampled value to degrees Celsius. It checks for an invalid reading before making a decision.</li>
<li><strong>Decision.</strong> The controller switches to high speed at 60 °C and back to low speed at 55 °C. In between, it keeps the previous speed. This gap, called hysteresis, prevents rapid switching near a single threshold.</li>
<li><strong>Output.</strong> A timer generates a pulse-width modulation (PWM) signal for the fan controller. A tachometer signal lets the firmware check whether the fan is actually turning.</li>
</ol>
<h2>What happens at 58 °C?</h2>
<p>Start at low speed. Readings of 57, 61, 58 and 54 °C produce low, high, high and low speed. At 58 °C the answer depends on the earlier reading. Test both directions across the thresholds, then test a disconnected sensor and a stalled fan.</p>
<h2>Bare metal, RTOS or embedded Linux?</h2>
<ul>
<li><strong>Bare metal.</strong> For a small controller, a timer and a main loop may be enough. Check that the longest operation in the loop cannot delay the next sample.</li>
<li><strong>RTOS.</strong> If the controller also handles a display and communications, split the work into tasks. Give the control loop a deadline and measure the time it spends waiting for shared resources. Study <a href="../{url('topics/rtos/')}">RTOS scheduling</a>.</li>
<li><strong>Embedded Linux.</strong> A networked gateway might need a filesystem, networking and a rich user interface. A separate microcontroller can still handle the fan loop. Explore <a href="../{url('topics/embedded-linux/')}">Linux boot and board support</a>.</li>
</ul>
<h2>When would you use embedded AI?</h2>
<p>A threshold is enough to choose a fan speed. Detecting a worn bearing from vibration patterns is a different task. Compare a simple signal threshold with a trained classifier, then measure missed faults, false alarms and power consumption. Learn <a href="../{url('topics/embedded-ai/what-is-embedded-ai-explain-in-brief/')}">how embedded AI works</a>.</p>
<h2>Embedded systems interview preparation</h2>
<p>Try explaining the fan controller in one minute. Describe the inputs, timing, state and failure handling. Then practise <a href="../{url('topics/embedded-c/')}">Embedded C interview questions</a>, browse <a href="../{url('questions/')}">embedded systems interview questions</a> or follow the <a href="../{url('roadmap/')}">embedded interview preparation roadmap</a>.</p>
</div></article>"""
    write("embedded-systems/index.html", page("embedded-systems/index.html", SYSTEMS_TITLE, body, SYSTEMS_DESC))


def simple_page(path, title, mdtext, desc, active=""):
    schema = {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": AUTHOR} if path == "about/index.html" else None
    if path == "roadmap/index.html":
        title = "Embedded Systems Interview Preparation Roadmap"
        desc = "Follow a weekly embedded interview preparation plan for C, ARM, RTOS, Linux drivers, coding and embedded AI."
    plan = '<div id="learnHub"></div>' if path == "roadmap/index.html" else ""
    write(path, page(path, title, f'<article class="wrap narrow single"><h1>{html.escape(title)}</h1>{plan}<div class="prose">{md(mdtext)}</div></article>', desc, active, schema))


def build_dashboard(topics, problems, articles):
    # Only the public catalog is built into the page. Account data stays runtime-only.
    groups = [{"name": t["title"], "type": "Theory",
               "items": [[t["slug"] + "/" + q["slug"], q["q"], q["d"]] for q in t["qs"]]}
              for t in topics if t["qs"]]
    for cat in PROBLEM_TOPICS:
        items = sorted((p for p in problems if p["category"] == cat),
                       key=lambda p: (-int(p["priority"]), int(p["order"])))
        if items:
            groups.append({"name": cat, "type": "Coding",
                           "items": [["p/" + p["slug"], p["title"], p["difficulty"], int(p["priority"])] for p in items]})
    groups.append({"name": "Articles", "type": "Reading", "items": [
        ["article/" + a["slug"], a["title"], "R"] for a in articles]})
    write("static/study-catalog.json", json.dumps({
        "coding": ["p/" + p["slug"] for p in problems],
        "titles": {"p/" + p["slug"]: p["title"] for p in problems},
        "articles": ["article/" + a["slug"] for a in articles],
        "theory": [item[0] for g in groups if g["type"] == "Theory" for item in g["items"]],
        "posts": PUBLISHED
    }, ensure_ascii=True))
    data = json.dumps(groups, separators=(",", ":")).replace("<", r"\u003c")
    write("static/learning-path.json", data)
    body = f"""
<link rel="stylesheet" href="../static/dashboard.css?v={ASSET_V}">
<div class="wrap study" id="study">
<script type="application/json" id="studyData">{data}</script>
<div class="study-top"><h1>My dashboard</h1><button id="studyAccount" class="ghost" type="button">Sign in to sync</button></div>
<noscript>Enable JavaScript to view your progress.</noscript>
<section class="study-hero" aria-label="Preparation progress">
<div class="study-ring" id="studyRing"><div><strong id="studyPct">—</strong><span>All content</span></div></div>
<div class="study-next"><small id="nextLabel">UP NEXT</small><h2 id="nextTitle">Your next question</h2>
<p id="nextMeta"></p><a class="btn" id="nextLink" href="../{url('questions/')}">Start learning →</a></div>
</section>
<div class="study-stats">
<a href="../{url('questions/')}"><span>Theory questions</span><strong id="theoryTotal">—</strong><small>Question bank ↗</small></a>
<a href="../{url('problems/')}"><span>Coding problems</span><strong id="codingTotal">—</strong><small>Practice C/C++ ↗</small></a>
<a href="../{url('quiz/')}"><span>Best quiz score</span><strong id="quizTotal">—</strong><small>Take a quiz ↗</small></a>
<a href="../{url('mock-interview/')}"><span>Best AI mock score</span><strong id="mockTotal">— / 100</strong><small>Start an interview ↗</small></a>
</div>
<div id="learnHub"></div>
<div class="study-grid">
<section class="study-panel">
<div class="study-top"><h2>Topic progress</h2><div class="study-switch" role="group" aria-label="Practice type">
<button type="button" aria-pressed="true">Theory</button><button type="button" aria-pressed="false">Coding</button></div></div>
<div class="study-controls"><input id="studyQuery" type="search" placeholder="Find a topic…" aria-label="Find a topic">
<select id="studyFilter" aria-label="Filter progress"><option value="all">All topics</option><option value="started">In progress</option><option value="new">Not started</option><option value="done">Completed</option></select></div>
<div id="studyRows"></div><button type="button" class="ghost" id="studyMore">Show all topics</button>
</section>
<aside class="study-side">
<section class="study-panel"><h2>Bookmarks <span id="savedCount"></span></h2><div id="studySaved"></div></section>
<section class="study-panel"><div class="study-top"><h2>Recently viewed</h2><button type="button" id="clearRecent">Clear</button></div><div id="studyRecent"></div></section>
<p class="muted" id="studyNote"></p>
<a href="../{url('roadmap/')}">View the preparation roadmap →</a>
</aside></div></div>"""
    write("dashboard/index.html", page("dashboard/index.html", "My Dashboard", body,
          "Continue studying, review bookmarks and track your interview preparation.", "dashboard/"))


def build_home(topics, problems, articles, nquiz):
    total = sum(len(t["qs"]) for t in topics)
    cards = topic_cards(topics, "")
    featured = [p for p in problems][:6]
    prob = "".join(f'<a class="row" href="{url("problems/" + p["slug"] + "/")}"><span>{html.escape(p["title"])}</span><span class="tt">{html.escape(p["category"])}</span>{badge(p["difficulty"])}</a>' for p in featured)
    arts = "".join(f'<a class="row" href="{url("articles/" + a["slug"] + "/")}"><span>{html.escape(a["title"])}</span><span class="tt">{html.escape(a.get("tag",""))}</span></a>' for a in articles[:6])
    body = f"""
<link rel="stylesheet" href="static/home-tour.css?v={ASSET_V}">
<section class="home-hero">
  <div class="wrap home-hero-grid">
    <div class="home-hero-copy">
      <p class="home-kicker"><span class="home-live"></span> FREE INTERVIEW PREPARATION</p>
      <h1>Embedded Systems <span>Interview Preparation</span></h1>
      <p class="home-intro">Prepare with {total:,} embedded interview questions and answers covering Embedded C, ARM, RTOS and Linux device drivers. Practice C/C++ coding with AI code review or take a free 5- or 10-minute AI mock interview without signing up.</p>
      <div class="home-actions">
        <a class="home-primary" href="{url('questions/')}">Browse interview questions <span aria-hidden="true">→</span></a>
        <a class="home-secondary" href="{url('problems/')}"><span aria-hidden="true">&lt;/&gt;</span> Practice C/C++</a>
        <a class="home-ai-primary" href="{url('mock-interview/')}">Free AI Mock Interview <span aria-hidden="true">→</span></a>
      </div>
      <div class="home-metrics" aria-label="Learning resources">
        <div><strong>{total:,}</strong><span>Interview questions</span></div>
        <div><strong>{len(problems)}</strong><span>Coding problems</span></div>
        <div><strong>{len(topics)}</strong><span>Technical topics</span></div>
        <div><strong>{nquiz}</strong><span>Quiz questions</span></div>
      </div>
    </div>
<aside class="tour" aria-label="Practice features" aria-roledescription="carousel">
<div class="tourtop"><svg class="signal" width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M3 9v4M7 6v10M11 3v16M15 7v8M19 9v4"/></svg><strong id="tourTitle">AI Mock Interview</strong><span id="count">01 / 03</span><button id="expand" aria-label="Expand screenshot"><svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 8V3h5m4 0h5v5m0 4v5h-5m-4 0H3v-5"/></svg></button></div>
<button class="pictures" aria-label="Open full screenshot">
<span class="slide active"><img src="static/tour/interview.webp" alt="Alex asks a Linux ioctl interview question"></span>
<span class="slide report"><span class="resultTop"><span class="ring"><img src="static/tour/report-score.webp" alt="34 out of 100"></span><span><b>Senior Embedded Linux Engineer</b><small>10 min · 6 questions · 2 follow-ups</small></span></span>
<span class="breakdown"><span class="bars"><span>Technical knowledge <b>38</b></span><i style="--v:38%"></i><span>Problem-solving <b>27</b></span><i style="--v:27%"></i><span>Communication <b>43</b></span><i style="--v:43%"></i><span>Depth of understanding <b>30</b></span><i style="--v:30%"></i></span>
<span class="feedback"><em>What went well</em>Byte order and pointer lifetime<em>Areas for improvement</em>IRQ latency and reset sequence<em>7-day study plan</em>Boot ROM, I²C and DMA debugging</span></span></span>
<span class="slide"><img src="static/tour/code-review.webp" alt="AI score of 100 with a C solution and code feedback"></span>
</button>
<div class="tourBottom"><p id="tourText">Answer by voice or text and get follow-up questions.</p>
<div class="tourControls"><button id="pause" aria-label="Pause slideshow">Ⅱ</button>
<div class="steps"><button aria-label="AI Mock Interview"></button><button aria-label="Interview Report"></button><button aria-label="AI Code Review"></button></div>
<button id="back" aria-label="Previous slide">‹</button><button id="forward" aria-label="Next slide">›</button></div></div>
</aside>
<dialog id="viewer"><div class="viewTop"><strong></strong><button aria-label="Close" id="closeView">×</button></div>
<div id="zoom"><div></div><div class="fullReport"><img src="static/tour/report-score.webp" alt="Interview score and assessment"><img src="static/tour/report-feedback.webp" alt="Strengths and areas for improvement"><img src="static/tour/report-plan.webp" alt="DMA feedback and seven-day study plan"></div><div></div></div></dialog>
<script src="static/home-tour.js?v={ASSET_V}" defer></script>
  </div>
</section>
<div class="wrap home-entry-wrap">
  <nav class="home-entry" aria-label="Start learning">
    <a href="{url('questions/')}"><span class="home-entry-icon" aria-hidden="true">Q&amp;A</span><span><strong>Interview questions</strong><small>Browse by topic and difficulty</small></span><span class="home-entry-arrow" aria-hidden="true">→</span></a>
    <a href="{url('problems/')}"><span class="home-entry-icon home-entry-code" aria-hidden="true">&lt;/&gt;</span><span><strong>Practice questions</strong><small>Run C and C++ code online</small></span><span class="home-entry-arrow" aria-hidden="true">→</span></a>
    <a href="{url('quiz/')}"><span class="home-entry-icon" aria-hidden="true">MCQ</span><span><strong>Quick quizzes</strong><small>Test your technical knowledge</small></span><span class="home-entry-arrow" aria-hidden="true">→</span></a>
    <a href="{url('companies/')}"><span class="home-entry-icon" aria-hidden="true">Co.</span><span><strong>Company guides</strong><small>Prepare for interview rounds</small></span><span class="home-entry-arrow" aria-hidden="true">→</span></a>
  </nav>
</div>
<section class="wrap home-top" id="learn"><div class="sechead"><h2>Embedded interview questions by topic</h2><a href="{url('topics/')}">All topics →</a></div><p class="home-section-intro">New to <a href="{url('embedded-systems/')}">embedded systems</a>? Start with a fan controller or explore <a href="{url('topics/embedded-ai/what-is-embedded-ai-explain-in-brief/')}">embedded AI</a> for fault detection. Try three <a href="{url('questions/')}#scenarios">embedded software interview questions</a> on UART timing, ARM address translation and C++ resource management.</p><div class="home-topic-links" aria-label="Popular topics"><a href="{url('topics/c-programming/')}">C programming</a><a href="{url('topics/embedded-c/')}">Embedded C interview questions</a><a href="{url('topics/cpp-embedded/')}">Embedded C++ interview questions</a><a href="{url('topics/microcontrollers-arm/')}">ARM Cortex-M</a><a href="{url('topics/rtos/')}">RTOS interview questions</a><a href="{url('topics/linux-device-drivers/')}">Linux device driver interview questions</a><a href="{url('topics/embedded-linux/')}">Embedded Linux interview questions</a></div><div class="grid cards">{cards}</div></section>
<section class="wrap home-why" aria-labelledby="home-why-title">
<div class="home-why-inner">
<div><p class="home-small-label">YOUR INTERVIEW PREPARATION ROADMAP</p><h2 id="home-why-title">Prepare for embedded systems interviews with theory and practical coding</h2>
<p>Choose a resource that covers both the fundamentals and real embedded engineering problems. EmbeddedInterview.com brings together {total:,} technical questions and answers, {len(problems)} coding exercises and {len(topics)} topics in one free platform for freshers and experienced engineers.</p>
<a class="btn" href="{url('roadmap/')}">Embedded interview preparation →</a></div>
<div class="home-why-links">
<a href="{url('topics/embedded-c/')}"><strong>Embedded C interview questions</strong><span>Volatile, pointers, interrupts, startup and registers.</span></a>
<a href="{url('problems/')}"><strong>C/C++ coding interview practice</strong><span>Browser editor, visible and hidden tests, C/C++ solutions and animated dry runs.</span></a>
<a href="{url('topics/arm-architecture/')}"><strong>ARM architecture interview questions</strong><span>Exceptions, memory barriers, MMU and caches.</span></a><a href="{url('topics/rtos/')}"><strong>RTOS interview questions</strong><span>Scheduling, synchronization and real-time concepts.</span></a>
<a href="{url('topics/linux-device-drivers/')}"><strong>Linux device driver interview questions</strong><span>Kernel, BSP, device tree, memory and driver fundamentals.</span></a>
<a href="{url('companies/')}"><strong>Company interview preparation</strong><span>Company guides and <span>community interview experiences</span>.</span></a>
</div></div></section>
<section class="wrap home-author"><div class="home-author-mark" aria-hidden="true">BP</div><div><p class="home-small-label">ABOUT THE FOUNDER</p><h2>Built from embedded engineering experience</h2><p>Created by <a href="{url('about/')}">Brijesh Pratap Singh</a>, an embedded software engineer with about 8 years of industry experience spanning Qualcomm, Intel, Boeing and Cyient, including firmware, Linux device drivers, graphics and virtualization. This is an independent learning resource, not affiliated with or endorsed by these companies.</p><a href="{url('about/')}">About the author and editorial approach →</a></div></section>
<section class="wrap two">
<div class="panel"><div class="sechead"><h2>Practice problems</h2><a href="{url('problems/')}">See all →</a></div>{prob}</div>
<div class="panel"><div class="sechead"><h2>Latest articles</h2><a href="{url('articles/')}">See all →</a></div>{arts}</div>
</section>
<section class="wrap"><div class="banner"><div><h2>Test yourself in 5 minutes</h2><p>10 random MCQs with explanations. Track your best score.</p></div><a class="btn big" href="{url('quiz/')}">Take the quiz</a></div></section>
<section class="wrap about-home"><h2>Free embedded systems interview preparation for freshers and experienced engineers</h2>
<p>EmbeddedInterview has {total} embedded interview questions with detailed answers, written the way you would answer in a real interview: the short answer first, then the detail, the common mistakes and the follow-up questions interviewers ask next. The questions cover what firmware, embedded software, BSP and Linux driver interviews actually test: <a href="{url('topics/c-programming/')}">C programming</a>, <a href="{url('topics/pointers-memory/')}">pointers and memory</a>, <a href="{url('topics/embedded-c/')}">Embedded C</a> (volatile, interrupts, linker scripts), <a href="{url('topics/bit-manipulation/')}">bit manipulation</a>, <a href="{url('topics/microcontrollers-arm/')}">ARM Cortex-M microcontrollers</a>, <a href="{url('topics/rtos/')}">RTOS</a>, <a href="{url('topics/communication-protocols/')}">I2C, SPI, UART and CAN</a>, and <a href="{url('topics/linux-device-drivers/')}">Linux kernel and device drivers</a>.</p>
<p>Use the <a href="{url('questions/')}">full list of embedded systems interview questions</a> to filter by topic and difficulty, practise the {len(problems)} <a href="{url('problems/')}">embedded C and C++ coding interview questions</a> with a browser-based editor and test cases, or follow the <a href="{url('roadmap/')}">preparation roadmap</a> from fresher to senior level.</p>
</section>
<section class="wrap how"><h2>How to use this site</h2><div class="grid three">
<div><b>1. Read</b><p>Work through a topic. Each answer is written the way you would say it in an interview: the short version first, then the detail.</p></div>
<div><b>2. Code</b><p>Solve the practice problems in the built-in editor. Press Run and hidden tests check your code instantly; then compare with the reference solution.</p></div>
<div><b>3. Track</b><p>Mark questions done. Sign in to sync completed questions, solved problems and your best quiz score across devices.</p></div></div></section>"""
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": SITE_NAME, "alternateName": "Embedded Interview", "url": SITE_URL, "inLanguage": "en"},
        {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL, "logo": SITE_URL + "/static/og.png", "founder": AUTHOR}]}
    write("index.html", page("index.html", SITE_NAME, body, f"{total} embedded interview questions and answers, {len(problems)} C/C++ coding problems, animated dry runs and free AI-powered mock interviews. Embedded C, ARM, RTOS and Linux preparation.", "", schema))


def build_search(topics, problems, articles, companies=()):
    idx = [{"t": "Coding Solutions", "s": "Topics", "u": url(SOLUTION_PATH), "x": "Worked coding interview answers"},
           {"t": SYSTEMS_TITLE, "s": "Guide", "u": url("embedded-systems/"), "x": SYSTEMS_DESC},
           {"t": "Embedded Systems Interview Preparation Roadmap", "s": "Guide", "u": url("roadmap/"), "x": "Embedded interview prep, study plan and practice"}]
    for c in companies:
        idx.append({"t": f"{c['title']} embedded interview guide", "s": "Company guide", "u": url(f"companies/{c['slug']}/"), "x": c.get("desc", "")})
    for t in topics:
        for q in t["qs"]:
            idx.append({"t": q["q"], "s": t["title"], "u": url(f"topics/{t['slug']}/{q['slug']}/"), "x": plain(q["md"], 300)})
    for p in problems:
        idx.append({"t": p["title"], "s": "Practice · " + p["category"], "u": url(f"problems/{p['slug']}/"), "x": plain(p["body"], 300)})
    for a in articles:
        idx.append({"t": a["title"], "s": "Article", "u": url(f"articles/{a['slug']}/"), "x": a.get("desc", "")})
    write("static/search.json", json.dumps(idx, separators=(",", ":")))


def build_sitemap():
    urls = []
    for dp, _, files in os.walk(OUT):
        for f in files:
            if f == "index.html":
                rel = os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")
                rel = rel[: -len("index.html")]
                if rel in ("dashboard/", "problems/set-clear-toggle-bits/", "admin/"):
                    continue
                urls.append(f"<url><loc>{SITE_URL}/{rel}</loc></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(sorted(urls)) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write("CNAME", "embeddedinterview.com\n")
    shutil.copy(os.path.join(BASE, "static", "favicon.ico"), os.path.join(OUT, "favicon.ico"))
    write(".nojekyll", "")
    return len(urls)


# ---------------------------------------------------------------- forum (GitHub Discussions)
GH_REPO = "Brijeshpratap716/embeddedinterview"
GH_DISC = f"https://github.com/{GH_REPO}/discussions"
FORM_FIELDS = ["Company", "Role", "Location", "Experience level", "Outcome", "Difficulty"]
OUTCOME_CLS = {"Offer": "ok", "Rejected": "no", "Pending": "wait", "Withdrew": "wait"}


def parse_form(body):
    """GitHub discussion forms render as '### Label\n\nvalue' blocks."""
    fields = {}
    for m in re.finditer(r"^### (.+?)\s*\n+(.*?)(?=^### |\Z)", body or "", re.S | re.M):
        v = re.sub(r"<!--.*?-->", "", m.group(2), flags=re.S).strip()
        if v and v != "_No response_":
            fields[m.group(1).strip()] = v
    return fields


PUBLISHED = {}
BYLINE = re.compile(r"EI author ([^<>\r\n]{1,100}?) · ref ([0-9a-f]{24})")


def clean_byline(body):
    return re.sub(r"<p>" + BYLINE.pattern + r"</p>", "", body)


def byline(post):
    # Only a new, explicit public byline can supply the name. Never show GitHub logins.
    m = BYLINE.search(post.get("body", "") or post.get("bodyHTML", ""))
    if m:
        name = html.unescape(m[1]).strip()
        if name and len(name) <= 36 and all(c.isalnum() or c in " .-'" for c in name):
            return name, m[2]
    return "Anonymous", ""


def avatar(post):
    name = byline(post)[0]
    return '<span class="who">' + html.escape(name) + '</span>'


def when(iso):
    return f'<time data-t="{html.escape(iso)}" datetime="{html.escape(iso)}">{iso[:10]}</time>'


def build_forum():
    path = os.path.join(CONTENT, "forum.json")
    data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"discussions": [], "categories": []}
    posts = data.get("discussions", [])
    new_btns = ('<button class="btn" data-open="exp">+ Share interview experience</button>'
                '<button class="btn ghost" data-open="ask" data-cat="q-a">Ask a question</button>'
                '<button class="btn ghost" data-open="ask" data-cat="general">Start a discussion</button>')
    rows, companies = [], set()
    for d in posts:
        f = parse_form(BYLINE.sub("", d.get("body", "")))
        comp = f.get("Company", "")
        if comp:
            companies.add(comp)
        slug = f'{d["number"]}-{slugify(d["title"], 60)}'
        d["_slug"], d["_fields"] = slug, f
        name, ref = byline(d)
        if ref:
            PUBLISHED[ref] = [slug, d["title"], d["createdAt"][:10]]
        preview = f.get("Rounds and questions") or BYLINE.sub("", re.sub(r"^### .*$", "", d.get("body", ""), flags=re.M))
        chips = ""
        if comp:
            chips += f'<span class="fchip co">{html.escape(comp)}</span>'
        if f.get("Role"):
            chips += f'<span class="fchip">{html.escape(f["Role"])}</span>'
        if f.get("Outcome"):
            chips += f'<span class="fchip fo-{OUTCOME_CLS.get(f["Outcome"], "wait")}">{html.escape(f["Outcome"])}</span>'
        if f.get("Difficulty") in ("Easy", "Medium", "Hard"):
            chips += badge(f["Difficulty"][0])
        ncom = d["comments"]["totalCount"] + sum(len(c["replies"]["nodes"]) for c in d["comments"]["nodes"])
        rows.append(f"""<a class="fpost" href="{url(slug + '/')}" data-cat="{html.escape(d['category']['slug'])}" data-co="{html.escape(comp)}" data-out="{html.escape(f.get('Outcome',''))}" data-votes="{ncom}" data-time="{html.escape(d['createdAt'])}">
<div class="votes"><b>{ncom}</b><span>{'reply' if ncom == 1 else 'replies'}</span></div>
<div class="fbody"><h3>{html.escape(d['title'])}</h3><div class="fchips">{chips}</div>
<p>{html.escape(plain(preview, 180))}</p>
<div class="fmeta">{avatar(d)}{when(d['createdAt'])}<span class="cat">{html.escape(d['category']['name'])}</span></div></div></a>""")
        build_thread(d, f, ncom)

    curated = json.load(open(os.path.join(CONTENT, "curated.json"), encoding="utf-8")) if os.path.exists(os.path.join(CONTENT, "curated.json")) else []
    by_co = {}
    for c in curated:
        by_co.setdefault(c["company"], []).append(c)
    mixed = []
    while any(by_co.values()):
        for co in list(by_co):
            if by_co[co]:
                mixed.append(by_co[co].pop(0))
    curated = mixed
    for c in curated:
        companies.add(c["company"])
        chips = f'<span class="fchip co">{html.escape(c["company"])}</span><span class="fchip">{html.escape(c["role"])}</span>'
        if c.get("outcome"):
            chips += f'<span class="fchip fo-{OUTCOME_CLS.get(c["outcome"], "wait")}">{html.escape(c["outcome"])}</span>'
        if c.get("difficulty") in ("Easy", "Medium", "Hard"):
            chips += badge(c["difficulty"][0])
        place = f' · {html.escape(c["location"])}' if c.get("location") else ""
        when_txt = f'<span>{html.escape(c["when"])}</span>' if c.get("when") else ""
        title = f'{c["company"]} {c["role"]}{" (" + c["location"] + ")" if c.get("location") else ""}: interview experience'
        rows.append(f"""<a class="fpost curated" href="{url('c-' + c['id'] + '/')}" data-cat="interview-experience" data-co="{html.escape(c['company'])}" data-out="{html.escape(c.get('outcome',''))}" data-votes="0" data-time="0000">
<div class="votes src"><b>★</b><span>Curated</span></div>
<div class="fbody"><h3>{html.escape(title)}</h3><div class="fchips">{chips}</div>
<p>{html.escape(plain(c['summary'], 180))}</p>
<div class="fmeta"><span class="cur">Curated</span>{when_txt}<span class="cat">Interview Experience</span></div></div></a>""")
        build_curated(c, title)
    posts_total = len(posts) + len(curated)

    keep = {"interview-experience": "Interview Experience", "q-a": "Q&A", "general": "General", "announcements": "Announcements"}
    have = {c["slug"] for c in data.get("categories", [])}
    cats = [("all", "All")] + [(k, v) for k, v in keep.items() if k in have and (k != "announcements" or any(d["category"]["slug"] == k for d in posts))]
    if len(cats) == 1:
        cats += [("interview-experience", "Interview Experience"), ("q-a", "Q&A"), ("general", "General")]
    tabs = "".join(f'<button class="f{" on" if s == "all" else ""}" data-cat="{html.escape(s)}">{html.escape(n)}</button>' for s, n in cats)
    co_opts = "".join(f'<option>{html.escape(c)}</option>' for c in sorted(companies, key=str.lower))
    empty = f"""<div class="fempty"><h2>No posts yet. Be the first!</h2>
<p>Share how your last embedded interview went: the company, the rounds, the questions they asked, and what you would prepare differently. It helps everyone preparing for the same roles.</p>
<div class="cta">{new_btns}</div></div>"""
    body = f"""
<section class="wrap pagehead"><h1>Community Forum</h1>
<p class="lead">Real embedded interview experiences, questions and discussions from engineers preparing for firmware, embedded software and Linux driver roles. Use a display name or post anonymously. No account needed.</p>
<div class="cta fnew">{new_btns}</div>
<p class="fnote" style="margin:4px 0 0">Preparing for a specific company? Read the <a href="{url('../companies/')}">company interview guides</a>.</p>
<div class="filters ftabs">{tabs}</div>
<div class="filters bank"><input id="fq" type="search" placeholder="Search posts…"><select id="fco"><option value="">All companies</option>{co_opts}</select>
<select id="fout"><option value="">Any outcome</option><option>Offer</option><option>Rejected</option><option>Pending</option><option>Withdrew</option></select>
<select id="fsort"><option value="new">Newest</option><option value="top">Most replies</option></select><span class="count" id="fcount">{posts_total} {"discussion" if posts_total == 1 else "discussions"}</span></div>
</section>
<section class="wrap"><div id="flist" class="flist">{''.join(rows) if rows else empty}</div>
<p class="fnote">Posts appear here about a minute after you submit. Please keep it respectful and don't share confidential or NDA-protected material.</p></section>
{forum_forms()}"""
    write("forum/index.html", page("forum/index.html", "Embedded Interview Experiences & Community Forum", body,
          "Real embedded interview experiences and discussions: firmware, embedded C and Linux driver interviews at Qualcomm, NXP, Bosch, TI and more.", "forum/"))


def build_curated(c, title):
    meta = "".join(f'<div><dt>{k}</dt><dd>{html.escape(c[v])}</dd></div>' for k, v in
                   [("Company", "company"), ("Role", "role"), ("Location", "location"), ("When", "when"), ("Outcome", "outcome"), ("Difficulty", "difficulty")] if c.get(v))
    qs = "".join(f"<li>{inline(q)}</li>" for q in c.get("questions", []))
    guide = slugify(c["company"]) if c["company"] != "NXP" else "nxp"
    guide_link = f'<a href="../../companies/{url(guide + "/")}">{html.escape(c["company"])} interview guide</a>' if os.path.exists(os.path.join(CONTENT, "companies", guide + ".md")) else ""
    body = f"""
<article class="wrap narrow single thread">
<div class="crumbs"><a href="../{url('')}">Forum</a> / Interview Experience</div>
<h1>{html.escape(title)}</h1>
<div class="meta"><span class="fchip src-badge">Curated</span></div>
<dl class="finfo">{meta}</dl>
<div class="prose"><h3>What happened</h3><p>{inline(c['summary'])}</p>
{f'<h3>Questions reported</h3><ul>{qs}</ul>' if qs else ''}</div>
{f'<div class="tactions">See also: {guide_link}</div>' if guide_link else ''}
<div class="ccta"><div><b>Interviewed at {html.escape(c['company'])} recently?</b><p>Share your own experience and help the next candidate.</p></div><a class="btn ghost" href="../../forum/#share">Share your experience</a></div>
<p class="srcline">Source: summarised from a candidate's public report on <a rel="nofollow noopener" href="{html.escape(c['url'])}">{html.escape(c['source'])}</a>.</p>
</article>"""
    write(f"forum/c-{c['id']}/index.html", page(f"forum/c-{c['id']}/index.html", title, body, plain(c["summary"], 155), "forum/"))


def forum_config():
    p = os.path.join(CONTENT, "forum-config.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"api": "", "turnstile_sitekey": ""}


def forum_scripts():
    cfg = forum_config()
    ts = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>' if cfg.get("turnstile_sitekey") else ""
    return f'<div id="forumCfg" data-api="{html.escape(cfg.get("api", ""))}" data-sitekey="{html.escape(cfg.get("turnstile_sitekey", ""))}" hidden></div>{ts}'


def human_check():
    key = forum_config().get("turnstile_sitekey", "")
    return f'<div class="cf-turnstile" data-sitekey="{html.escape(key)}" data-theme="auto"></div>' if key else ""


def reply_form(number):
    return f"""<form class="fform reply-form" data-kind="reply" data-number="{number}">
<h3>Write a reply</h3>
<textarea name="body" rows="5" maxlength="4000" required placeholder="Share an answer, a follow-up question or what helped you…"></textarea>
<label>Public display name (optional)<input class="forum-name" maxlength="36" autocomplete="off" placeholder="Leave blank for Anonymous"></label>
<p class="fhint">Leave blank to post anonymously. Names are public and self-reported. Only named discussion posts made while signed in count toward forum rankings.</p>
{human_check()}
<div class="frow"><button class="btn" type="submit">Post reply</button><span class="fmsg" role="status"></span></div>
<p class="fhint">Replies appear here about a minute after posting.</p>
</form>"""


def forum_forms():
    lv = "".join(f"<option>{x}</option>" for x in ["Intern / Fresher", "1-3 years", "3-6 years", "6-10 years", "10+ years"])
    return f"""
<dialog class="fdialog" id="dlg-exp"><form class="fform" data-kind="exp">
<div class="fhead"><h2>Share your interview experience</h2><button type="button" class="ghost fclose" aria-label="Close">✕</button></div>
<p class="fhint">Please don't share confidential or NDA-protected material, such as exact take-home tasks.</p>
<div class="fgrid">
<label>Company *<input name="company" required maxlength="120" placeholder="e.g. Qualcomm"></label>
<label>Role *<input name="role" required maxlength="120" placeholder="e.g. Embedded Software Engineer"></label>
<label>Location<input name="location" maxlength="120" placeholder="e.g. Bengaluru"></label>
<label>Experience level *<select name="experience" required><option value="">Choose…</option>{lv}</select></label>
<label>Outcome *<select name="outcome" required><option value="">Choose…</option><option>Offer</option><option>Rejected</option><option>Pending</option><option>Withdrew</option></select></label>
<label>Difficulty *<select name="difficulty" required><option value="">Choose…</option><option>Easy</option><option>Medium</option><option>Hard</option></select></label>
</div>
<label>Rounds and questions *<textarea name="rounds" required rows="7" maxlength="8000" placeholder="Round 1 (online test): C output questions, bit manipulation…&#10;Round 2 (technical): volatile, ISR rules, write a ring buffer…"></textarea></label>
<label>Tips for others<textarea name="tips" rows="3" maxlength="8000" placeholder="What would you prepare differently?"></textarea></label>
<label class="chk"><input type="checkbox" name="nda" required> This post contains no confidential or NDA-protected information.</label>
<label>Public display name (optional)<input class="forum-name" maxlength="36" autocomplete="off" placeholder="Leave blank for Anonymous"></label>
<p class="fhint">Leave blank to post anonymously. Names are public and self-reported. Only named discussion posts made while signed in count toward forum rankings.</p>
{human_check()}
<div class="frow"><button class="btn" type="submit">Publish post</button><span class="fmsg" role="status"></span></div>
</form></dialog>
<dialog class="fdialog" id="dlg-ask"><form class="fform" data-kind="ask">
<div class="fhead"><h2>Start a discussion</h2><button type="button" class="ghost fclose" aria-label="Close">✕</button></div>
<label>Category<select name="category"><option value="q-a">Q&amp;A: ask a question</option><option value="general">General discussion</option></select></label>
<label>Title *<input name="title" required minlength="5" maxlength="140" placeholder="e.g. How should I prepare for a Linux driver interview in 3 weeks?"></label>
<label>Details *<textarea name="body" required rows="8" maxlength="8000"></textarea></label>
<label>Public display name (optional)<input class="forum-name" maxlength="36" autocomplete="off" placeholder="Leave blank for Anonymous"></label>
<p class="fhint">Leave blank to post anonymously. Names are public and self-reported. Only named discussion posts made while signed in count toward forum rankings.</p>
{human_check()}
<div class="frow"><button class="btn" type="submit">Publish post</button><span class="fmsg" role="status"></span></div>
<p class="fhint">Your post appears on the forum about a minute after posting.</p>
</form></dialog>
{forum_scripts()}"""


def build_thread(d, f, ncom):
    meta = "".join(f'<div><dt>{html.escape(k)}</dt><dd>{html.escape(f[k])}</dd></div>' for k in FORM_FIELDS if f.get(k))
    body_html = clean_byline(d.get("bodyHTML", ""))
    if meta:  # drop the field blocks GitHub rendered, they are shown in the info box
        for k in FORM_FIELDS + ["Confirmation"]:
            body_html = re.sub(r"<h3[^>]*>\s*" + re.escape(html.escape(k, quote=False)) + r"\s*</h3>\s*(<p[^>]*>.*?</p>|<ul.*?</ul>)", "", body_html, flags=re.S)
    comments = []
    for c in d["comments"]["nodes"]:
        reps = "".join(f'<div class="reply"><div class="chead">{avatar(r)}{when(r["createdAt"])}</div><div class="prose cbody">{clean_byline(r["bodyHTML"])}</div></div>' for r in c["replies"]["nodes"])
        ans = '<span class="fchip fo-ok">✓ Answer</span>' if c.get("isAnswer") else ""
        comments.append(f'<div class="comment"><div class="chead">{avatar(c)}{when(c["createdAt"])}{ans}</div><div class="prose cbody">{clean_byline(c["bodyHTML"])}</div>{reps}</div>')
    schema = {"@context": "https://schema.org", "@type": "DiscussionForumPosting", "headline": d["title"],
              "url": f'{SITE_URL}/forum/{d["_slug"]}/', "datePublished": d["createdAt"],
              "author": {"@type": "Person", "name": byline(d)[0]},
              "interactionStatistic": [{"@type": "InteractionCounter", "interactionType": "https://schema.org/CommentAction", "userInteractionCount": ncom}]}
    body = f"""
<article class="wrap narrow single thread">
<div class="crumbs"><a href="../{url('')}">Forum</a> / {html.escape(d['category']['name'])}</div>
<h1>{html.escape(d['title'])}</h1>
<div class="meta">{avatar(d)}{when(d['createdAt'])}<span>💬 {ncom} {'reply' if ncom == 1 else 'replies'}</span></div>
{f'<dl class="finfo">{meta}</dl>' if meta else ''}
<div class="prose">{body_html}</div>
<h2 class="sec">{ncom} {'reply' if ncom == 1 else 'replies'}</h2>
{''.join(comments) or '<p class="muted">No replies yet. Be the first to answer.</p>'}
{'' if d.get('locked') else reply_form(d['number'])}
</article>
{forum_scripts()}"""
    desc = plain(f.get("Rounds and questions") or BYLINE.sub("", d.get("body", "")), 155)
    write(f"forum/{d['_slug']}/index.html", page(f"forum/{d['_slug']}/index.html", d["title"], body, desc, "forum/", schema))


# ---------------------------------------------------------------- company interview guides
RESEARCHED = "November 2026"


def build_companies():
    items = load_dir("companies")
    cards = []
    for c in items:
        focus = "".join(f'<span class="fchip">{html.escape(x.strip())}</span>' for x in c.get("focus", "").split(","))
        cards.append(f"""<a class="card" href="{url(c['slug'] + '/')}"><h3>{html.escape(c['title'])}</h3>
<p>{html.escape(c.get('roles',''))}</p><div class="fchips">{focus}</div>
<div class="cardfoot"><span>{html.escape(c.get('hubs',''))}</span></div></a>""")
        intro = f"""<p class="muted cnote2">Processes differ by team, level and country, so treat this as a typical picture, not a guarantee. Last updated: {RESEARCHED}.</p>"""
        srcs = [x.split("|", 1) for x in c.get("sources", "").split(" ; ") if "|" in x]
        nums = " ".join(f'<a rel="nofollow noopener" href="{html.escape(u)}">[{i}]</a>' for i, (_, u) in enumerate(srcs, 1))
        names = ", ".join(dict.fromkeys(n for n, _ in srcs))
        srcline = f'<p class="srcline">Sources: summarised from candidates\' public interview reports on {html.escape(names)} {nums}</p>' if srcs else ""
        meta = f"""<dl class="finfo"><div><dt>Roles</dt><dd>{html.escape(c.get('roles',''))}</dd></div><div><dt>Hiring hubs</dt><dd>{html.escape(c.get('hubs',''))}</dd></div><div><dt>Focus</dt><dd>{html.escape(c.get('focus',''))}</dd></div></dl>"""
        cta = f"""<div class="ccta"><div><b>Interviewed at {html.escape(c['title'])}?</b><p>Share your experience on the forum and help the next candidate.</p></div><a class="btn" href="../../forum/#share">Share your experience</a></div>"""
        body_html = md(c["body"]).replace('<a href="http', '<a rel="nofollow noopener" href="http')
        schema = {"@context": "https://schema.org", "@type": "Article", "headline": f"{c['title']} Embedded Interview Guide",
                  "description": c.get("desc", ""), "dateModified": TODAY, "author": {"@type": "Organization", "name": SITE_NAME}}
        body = f"""
<article class="wrap narrow single">
<div class="crumbs"><a href="../{url('')}">Company guides</a> / {html.escape(c['title'])}</div>
<h1>{html.escape(c['title'])} Embedded Interview Questions and Preparation Guide</h1>
{meta}{intro}
<div class="prose">{body_html}</div>
{cta}
{srcline}
</article>"""
        write(f"companies/{c['slug']}/index.html", page(f"companies/{c['slug']}/index.html",
              f"{c['title']} Embedded Software Interview Questions & Process", body, c.get("desc", ""), "companies/", schema))
    body = f"""
<section class="wrap pagehead"><h1>Company Interview Guides</h1>
<p class="lead">How embedded, firmware and Linux driver interviews usually run at {len(items)} top semiconductor and tech companies: the rounds, the topics that come up most, example questions candidates reported, practice questions and how to prepare.</p></section>
<section class="wrap grid cards">{''.join(cards)}</section>
<section class="wrap"><div class="ccta"><div><b>Don't see your company?</b><p>Share your interview experience on the forum. Popular companies get their own guide.</p></div><a class="btn" href="{url('../forum/')}">Go to the forum</a></div></section>"""
    write("companies/index.html", page("companies/index.html", "Embedded Interview Guides by Company: Qualcomm, NVIDIA, Intel and more", body,
          "Embedded and firmware interview process and questions at Qualcomm, NVIDIA, Intel, Samsung, AMD, Arm, Apple, Microsoft, Boeing, NXP, TI and Bosch.", "companies/"))
    return items


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(BASE, "static"), os.path.join(OUT, "static"))
    with open(os.path.join(OUT, "static", "code.css"), "w") as f:
        f.write(HtmlFormatter(style="github-dark").get_style_defs(".hl"))
    topics = load_topics()
    problems = load_problems()
    articles = load_dir("articles")
    build_topics(topics)
    build_question_bank(topics)
    build_problems(problems)
    build_articles(articles)
    nquiz = build_quiz()
    build_home(topics, problems, articles, nquiz)
    build_systems_guide()
    build_forum()
    build_dashboard(topics, problems, articles)
    with open(os.path.join(BASE, "ai_practice_api", "domains.json"), encoding="utf-8") as f:
        domains = json.load(f)
    options = []
    for group, choices in domains.items():
        options.append(f'<optgroup label="{html.escape(group)}">')
        for key, (name, hint) in choices.items():
            options.append(f'<option value="{html.escape(key)}" data-hint="{html.escape(hint)}">{html.escape(name)}</option>')
        options.append('</optgroup>')
    with open(os.path.join(BASE, "ai_practice_api", "companies.json"), encoding="utf-8") as f:
        company_groups = json.load(f)
    company_options = []
    for group, profiles in company_groups.items():
        company_options.append(f'<optgroup label="{html.escape(group)}">')
        for name, profile in profiles.items():
            hint = html.escape(", ".join(profile["topics"]))
            label = html.escape(name)
            company_options.append(f'<option value="{label}" data-hint="{hint}">{label}</option>')
        company_options.append("</optgroup>")
    with open(os.path.join(CONTENT, "pages", "ai-mock-interview.html"), encoding="utf-8") as f:
        interview_body = f.read().replace("__AI_API__", ai_practice_origin())
    interview_body = interview_body.replace("__COMPANY_OPTIONS__", "".join(company_options))
    interview_body = interview_body.replace("__DOMAIN_OPTIONS__", "".join(options)).replace("__ASSET_V__", ASSET_V)
    write("mock-interview/index.html", page("mock-interview/index.html", "AI Mock Interview", interview_body,
          "Try a free 5- or 10-minute embedded AI mock interview without registration, with browser voice, adaptive questions and feedback.", "mock-interview/"))
    with open(os.path.join(CONTENT, "pages", "interview-admin.html"), encoding="utf-8") as f:
        admin_body = f.read().replace("__AI_API__", ai_practice_origin()).replace("__ASSET_V__", ASSET_V)
    write("admin/index.html", admin_body)
    companies = build_companies()
    for name in ["roadmap", "about", "contact", "privacy", "terms"]:
        meta, body = front_matter(open(os.path.join(CONTENT, "pages", name + ".md"), encoding="utf-8").read())
        simple_page(f"{name}/index.html", meta.get("title", name.title()), body, meta.get("desc", ""), f"{name}/" if name == "roadmap" else "")
    write("404.html", page("404.html", "Page not found", '<section class="wrap narrow single"><h1>404: segmentation fault</h1><p class="lead">This address does not map to any page. <a href="/">Go home</a> or use search.</p></section>'))
    build_search(topics, problems, articles, companies)
    n = build_sitemap()
    print(f"Built {n} pages: {len(topics)} topics, {sum(len(t['qs']) for t in topics)} questions, "
          f"{len(problems)} problems, {len(articles)} articles, {nquiz} MCQs -> {OUT}")


if __name__ == "__main__":
    main()
