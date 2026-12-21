"""Theory rotation, coding tasks and report contract for mock interviews."""
import json
from pathlib import Path
import secrets
import re

with Path(__file__).with_name("companies.json").open(encoding="utf-8") as source:
    COMPANIES = {name: profile for group in json.load(source).values() for name, profile in group.items()}

with Path(__file__).with_name("domain_topics.json").open(encoding="utf-8") as source:
    DOMAIN_TOPICS = {key: tuple(topics) for key, topics in json.load(source).items()}

BIG_TECH = frozenset(("Apple", "Google", "Microsoft", "Amazon", "Meta"))
CODING_ROUND_DOMAINS = frozenset(("mixed", "embedded-c", "coding"))

# Count primary theory questions only. Probes stay with their parent.
CYCLE = ("common", "resume", "common", "scenario", "common",
         "resume", "common", "scenario", "common", "resume")
CORE = (
    "volatile in C and limits of atomicity and thread safety",
    "ARM exception levels EL0 through EL3",
    "interrupt entry, ISR and deferred work", "DMA ownership and cache coherency",
    "Linux ioctl dispatch and user pointer validation", "mutex vs semaphore vs spinlock", "C memory layout: text, data, BSS, stack and heap",
    "context switching and scheduling", "reset, Boot ROM, bootloader, kernel and application startup",
    "MMU, caches and memory barriers", "I2C addressing, ACK/NACK, arbitration and clock stretching",
    "SPI CPOL, CPHA and chip select", "UART framing, parity and baud rate",
    "static, const, extern and register in C",
)
FUNDAMENTALS = CORE + (
    "stack vs heap lifetime", "structure padding, alignment and packing", "structures vs unions",
    "dangling, wild, null and void pointers", "macros vs inline and ordinary functions",
    "endianness", "memory leaks, corruption, stack overflow and fragmentation",
    "process vs thread vs task", "race conditions, critical sections and atomics",
    "deadlock, livelock and starvation", "priority inversion, inheritance and ceiling",
    "Device Tree and Linux driver matching", "MMIO access", "watchdogs", "circular buffers",
    "callback functions", "IOMMU isolation", "timer rollover",
)
INTRO_QUESTIONS = {
    "volatile in C and limits of atomicity and thread safety":
        "What is the volatile keyword in C, and when would you use it in embedded systems?",
    "static, const, extern and register in C":
        "What are the storage classes in C, and how do static, extern, auto and register differ?",
    "structure padding, alignment and packing":
        "What is structure padding in C, and why does memory alignment matter?",
}
# Prioritize the first three common slots without changing the ten-question mix.
INTRO_OFFSETS = (0, 2, 4, 1, 3, 5, 6, 7, 8, 9)
PROJECTS = (
    "personal contribution to a specific project", "a design choice and its alternative",
    "how a result was validated", "a difficult bug and its root cause",
    "a resource constraint", "integration with another component",
    "a performance measurement", "a test that caught a regression",
    "a reliability improvement", "a requirement that changed",
    "a review finding", "what the candidate would redesign",
)
SCENARIOS = (
    "isolate a random crash, hang or reboot", "debug a missing interrupt",
    "diagnose an I2C, SPI or UART failure with a scope or logic analyzer",
    "trace stale data after DMA", "locate a missed deadline under load",
    "diagnose a boot failure after an update", "isolate a concurrency failure",
    "investigate a power regression", "debug a corrupted buffer", "recover from a timeout",
)
EXPERIENCES = ("auto", "junior", "mid", "senior")
TASKS = (
    "In C, implement int lowest_set_bit(uint32_t x). Return the zero-based index of its lowest set bit, or -1 for zero.",
    "In C, implement size_t remove_value(int *a, size_t n, int value). Remove every occurrence in place, preserve order, and return the new length. The array may be empty.",
    "In C, reverse a singly linked list in groups of k nodes in place. Leave a final incomplete group unchanged. For k <= 1 return the original head. Use constant auxiliary space.",
)
CATEGORIES = ("Technical knowledge", "Problem-solving", "Resume and project knowledge", "Communication", "Depth of understanding")


def theme_words(text):
    stop = {"and", "the", "with", "from", "through", "into", "versus", "for",
            "device", "system", "embedded", "data", "control", "handling",
            "configuration", "operation", "diagnosis", "debugging", "diagnose"}
    return {word.rstrip("s") for word in re.findall(r"[a-z0-9]+", text.lower())
            if len(word) >= 3 and word not in stop}


def company_topic_score(company, topic):
    if company == "all":
        return 0
    words = theme_words(topic)
    return max((len(words & theme_words(t)) for t in COMPANIES[company]["topics"]), default=0)


def rotation(company="all", experience="auto", domain="mixed"):
    rng = secrets.SystemRandom()
    if domain in DOMAIN_TOPICS:
        topics = list(DOMAIN_TOPICS[domain])
        rng.shuffle(topics)
        # Company relevance ranks only topics already inside this domain.
        topics.sort(key=lambda t: company_topic_score(company, t), reverse=True)
        return {"common": topics, "scenario": [], "resume": [],
                "experience": experience, "company": company, "domain": domain}
    # Alternate high-priority fundamentals with broader coverage.
    core = rng.sample(CORE, len(CORE))
    other = [t for t in FUNDAMENTALS if t not in CORE]
    rng.shuffle(other)
    common = []
    scenarios = rng.sample(SCENARIOS, len(SCENARIOS))
    if company != "all":
        topics = COMPANIES[company]["topics"]
        target = rng.sample(topics, len(topics))
        scenarios = target[1::2] + scenarios
        core = [t for t in core if t not in target]
        other = [t for t in other if t not in target]
    else:
        target = []
    common.extend(target)
    while core or other:
        for pool in (core, other, core, other, core):
            if pool:
                common.append(pool.pop(0))
    return {"common": common, "scenario": scenarios, "resume": rng.sample(PROJECTS, len(PROJECTS)),
            "snippets": rng.sample([key for key, _ in SNIPPETS], len(SNIPPETS)),
            "experience": experience, "company": company, "domain": domain}


def coding_tasks(company):
    if company == "all":
        return TASKS
    records = COMPANIES[company]["records"]
    first = f"A driver produces {records}. In C, return the index of the lowest set bit in its uint32_t pending mask, or -1 if empty."
    second = f"An array holds integer IDs from {records}. In C, compact consecutive duplicate IDs in place, preserving order. Return the new length; handle empty input."
    third = f"A singly linked queue holds {records}. In C, reverse its nodes in groups of k using constant extra space. Leave incomplete groups unchanged and handle k <= 1."
    if company in BIG_TECH:
        first = "In C, implement a fixed-capacity LRU cache with O(1) lookup and eviction. Explain collisions, capacity-zero behavior and memory ownership."
        second = "In C, find the shortest contiguous subarray whose sum is at least a positive target. Inputs may be negative. Avoid overflow and explain complexity."
    if company == "Qualcomm":
        second = "In C, find the length of the shortest contiguous run of display DMA transfers whose total bytes reach a given positive target. Sizes are positive uint32_t values. Handle no match and avoid overflow. Aim for O(n) time."
    return first, second, third


def theory_slot(order, index):
    cycle, offset = divmod(index, len(CYCLE))
    domain = order.get("domain", "mixed")
    intro = order.get("intro") and index < 3
    variant = 0
    if domain in DOMAIN_TOPICS:
        kind = "common" if intro or index % 3 != 2 else "scenario"
        topics = order["common"]
        variant, position = divmod(index, len(topics))
        topic = topics[position]
    else:
        if cycle == 0 and order.get("intro"):
            offset = INTRO_OFFSETS[offset]
        kind = CYCLE[offset]
        position = cycle * CYCLE.count(kind) + CYCLE[:offset].count(kind)
        topics = order[kind]
        topic = topics[position % len(topics)]
    return {"kind": kind, "topic": topic, "domain": domain, "variant": variant,
            "locked": domain in DOMAIN_TOPICS,
            "difficulty": LEVELS[index % 10]}



# Each turn, including a follow-up, consumes one difficulty slot.
LEVELS = ("easy", "medium", "medium", "hard", "easy",
          "medium", "medium", "easy", "hard", "medium")
SNIPPETS = (
    ("integer promotions", "Assume 32-bit int and 8-bit uint8_t.\nuint8_t x = 255;\nprintf(\"%d\", x + 1);\nWhat prints and why?"),
    ("static storage", "int next(void) { static int n; return ++n; }\nint main(void) { int a = next(); int b = next(); }\nWhat values do a and b get, and why?"),
    ("array decay", "On a target with 8-byte pointers and 4-byte int:\nsize_t count(int a[10]) { return sizeof a / sizeof a[0]; }\nWhat does this return and why?"),
    ("timer rollover", "Both timestamps are uint32_t milliseconds.\nif (now >= start + 100u) timeout();\nWhat goes wrong near wraparound, and how would you fix it?"),
    ("atomicity", "On a single core, both main and an ISR run this line on a shared volatile unsigned counter:\ncount++;\nShow an interleaving that loses an update."),
    ("shift width", "Assume a 32-bit int.\nuint32_t mask = 1 << 31;\nWhat is wrong with this C expression and how would you fix it?"),
    ("buffer bounds", "void clear(uint8_t *p, size_t n) {\n  for (size_t i = 0; i <= n; ++i) p[i] = 0;\n}\nWhat fails for a buffer of exactly n bytes?"),
    ("pointer lifetime", "int *read_sample(void) { int v = 42; return &v; }\nWhy is dereferencing the result unsafe even if it appears to work?"),
    ("macro precedence", "#define SQR(x) x*x\nint n = SQR(2 + 3);\nWhat value does n get and why?"),
    ("register semantics", "STATUS is a volatile write-one-to-clear register.\nSTATUS |= 1u;\nWhy might this lose another pending event?"),
)
FAMILIES = (
    ("dma", r"\bdma\b|direct memory access"),
    ("interrupt", r"interrupt|\bisr\b|\birq\b"),
    ("locking", r"mutex|spinlock|semaphore"),
    ("arm exceptions", r"exception level|\bel[0-3]\b"),
    ("storage", r"\bstatic\b|storage class"),
    ("volatile", r"\bvolatile\b"),
    ("ioctl", r"ioctl"),
    ("xr", r"\b[xva]r\b|smart glasses|microled|headset"),
    ("i2c", r"\bi2c\b"), ("spi", r"\bspi\b"), ("uart", r"uart"),
)


def family(topic):
    text = topic.casefold()
    return next((key for key, pattern in FAMILIES if re.search(pattern, text)),
                " ".join(re.findall(r"\w+", text.split(": ")[0])))


def project_list(items):
    # Keep project evidence in memory only. Never use a resume title as a DB topic.
    projects = []
    for item in items[:16]:
        name, facts = item["name"].strip()[:90], item["facts"].strip()[:500]
        words = theme_words(name) - {"project", "development", "implementation"}
        if not name or not facts or any(
                family(name) == family(p["name"]) or
                (words and len(words & theme_words(p["name"])) >= .75 * len(words | theme_words(p["name"])))
                for p in projects):
            continue
        projects.append({"name": name, "facts": facts, "area": item["area"][:80] or name})
    return projects


def next_slot(order, history):
    """Plan from delivered turns so even early exits respect the resume ceiling."""
    n = len(history)
    primary = sum(not t.get("probe") for t in history)
    slot = theory_slot(order, primary)
    slot["difficulty"] = LEVELS[n % 10]
    counts = {}
    for t in history:
        key = t.get("family", family(t["topic"]))
        counts[key] = counts.get(key, 0) + 1

    def select(topics):
        return next((t for limit in (0, 1) for t in topics if counts.get(family(t), 0) == limit), None)

    domain = order["domain"]
    if domain in DOMAIN_TOPICS:
        topics = order["common"]
        topic = select(topics[primary % len(topics):] + topics[:primary % len(topics)])
        if topic is None:
            return None
        slot.update(topic=topic, family=family(topic), variant=counts.get(family(topic), 0))
        return slot

    intro = order.get("intro") and primary < 3
    projects = order.get("projects", [])
    used = [t["project"] for t in history if "project" in t]
    wants_project = n % 2 == 1 if domain == "resume" else slot["kind"] == "resume"
    if projects and not intro and wants_project and 2 * (len(used) + 1) <= n + 1:
        for times in (0, 1):
            for i, project in enumerate(projects):
                area = family(project["area"])
                if used.count(i) == times and counts.get(area, 0) < 2:
                    slot.update(kind="resume", topic=order["resume"][len(used) % len(PROJECTS)],
                                project=i, family=area, locked=False)
                    return slot

    if not intro and n % 10 == (4 if order.get("intro") else 2):
        name = select(order["snippets"])
        if name:
            slot.update(kind="common", topic=name, family=family(name), snippet=True)
            return slot
    if domain == "mixed":
        kind = "scenario" if slot["kind"] != "common" else "common"
    else:
        kind = "scenario" if not intro and n % 10 in (3, 6, 8) else "common"
    pool = order[kind] + order["common"] + order["scenario"]
    topic = order["common"][primary] if intro else select(pool)
    if not topic:
        return None
    slot.update(kind=kind, topic=topic, family=family(topic))
    return slot


def question_for_slot(slot, probe=False, attempt=0):
    """Server-owned question text: an AI cannot substitute an unrelated topic."""
    topic = slot["topic"]
    if slot.get("snippet") and not probe:
        return dict(SNIPPETS)[topic]
    if topic == "static, const, extern and register in C":
        topic = "C storage classes, storage duration and linkage"
    if slot.get("domain") == "behavioral":
        variants = (
            f"Tell me about a specific example of {topic}. What was the outcome?",
            f"Describe a time involving {topic}. What would you do differently now?",
            f"Give an example of {topic}. How did you measure the result?",
        )
    elif probe:
        variants = (
            f"Can you give a concrete example that supports your answer about {topic}?",
            f"What edge case or limitation is important when reasoning about {topic}?",
            f"How would you verify your reasoning about {topic} in practice?",
        )
    elif slot.get("domain") == "coding":
        variants = (
            f"How would you implement {topic} in C? Explain your algorithm and complexity.",
            f"Design a C solution for {topic}. Cover edge cases and memory constraints.",
            f"For {topic}, explain an efficient C algorithm and how you would test it.",
        )
    elif slot["difficulty"] == "hard":
        variants = (
            f"Explain {topic} in depth. Describe a subtle failure or edge case and how to diagnose or prevent it.",
            f"What implementation trade-offs arise with {topic}? Justify your choice under realistic constraints.",
            f"How would you verify correctness and limitations of {topic} in a challenging case?",
        )
    elif slot["kind"] == "scenario":
        variants = (
            f"Consider a failure involving {topic}. What would you check first and why?",
            f"How would you isolate and resolve a practical issue involving {topic}?",
            f"What test would you use to validate {topic}, and what failure would it reveal?",
        )
    elif slot["difficulty"] == "medium":
        variants = (
            f"Explain {topic} using a concrete technical example.",
            f"How would you apply {topic} in practice, and what common mistake would you avoid?",
            f"Describe the implementation considerations for {topic}.",
        )
    else:
        variants = (
            f"Explain {topic}.",
            f"What is the purpose of {topic}?",
            f"Describe the basic concept of {topic} using a simple example.",
        )
    return variants[(slot.get("variant", 0) + attempt) % len(variants)]


def coding_slot(company, index):
    difficulty = (("medium", "hard", "hard")[min(index, 2)] if company in BIG_TECH
                  else "hard" if index >= 2 else "medium" if index == 1 and company == "Qualcomm" else "easy")
    return {"kind": "coding", "topic": f"C coding task {index + 1}", "difficulty": difficulty}


def record(properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


STRING = {"type": "string"}
LIST = {"type": "array", "items": STRING}
PROFILE = record({"level": {"type": "string", "enum": ["junior", "mid", "senior", "auto"]},
                  "projects": {"type": "array", "items": record({"name": STRING, "area": STRING, "facts": STRING})}})
TURN = record({"follow_up": {"type": "boolean"}, "question": STRING})
REPORT = record({"summary": STRING, "scores": record({key: {"type": ["integer", "null"], "minimum": 0, "maximum": 100}
                                                       for key in CATEGORIES}),
                 "strengths": LIST, "gaps": LIST, "study_plan": LIST, "coding_review": LIST})
