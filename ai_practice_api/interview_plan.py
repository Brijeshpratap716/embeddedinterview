"""Theory rotation, coding tasks and report contract for mock interviews."""
import json
from pathlib import Path
import secrets

with Path(__file__).with_name("companies.json").open(encoding="utf-8") as source:
    COMPANIES = {name: profile for group in json.load(source).values() for name, profile in group.items()}

# Count primary theory questions only. Probes stay with their parent.
CYCLE = ("common", "resume", "common", "scenario", "common",
         "resume", "common", "scenario", "common", "resume")
CORE = (
    "volatile in C and limits of atomicity and thread safety",
    "ARM exception levels EL0 through EL3",
    "interrupt entry, ISR and deferred work", "DMA ownership and cache coherency",
    "mutex vs semaphore vs spinlock", "C memory layout: text, data, BSS, stack and heap",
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
DIFFICULTIES = {
    "auto": ("easy", "medium", "easy", "hard", "easy", "medium", "easy", "hard", "medium", "easy"),
    "junior": ("easy", "easy", "easy", "medium", "easy", "easy", "easy", "medium", "easy", "medium"),
    "mid": ("easy", "medium", "medium", "medium", "easy", "medium", "medium", "hard", "medium", "medium"),
    "senior": ("medium", "medium", "medium", "hard", "medium", "hard", "medium", "hard", "hard", "hard"),
}
TASKS = (
    "In C, implement int lowest_set_bit(uint32_t x). Return the zero-based index of its lowest set bit, or -1 for zero.",
    "In C, implement size_t remove_value(int *a, size_t n, int value). Remove every occurrence in place, preserve order, and return the new length. The array may be empty.",
    "In C, reverse a singly linked list in groups of k nodes in place. Leave a final incomplete group unchanged. For k <= 1 return the original head. Use constant auxiliary space.",
)
CATEGORIES = ("Technical knowledge", "Problem-solving", "Resume and project knowledge", "Communication", "Depth of understanding")


def rotation(company="all", experience="auto"):
    rng = secrets.SystemRandom()
    # Alternate high-priority fundamentals with broader coverage.
    core = rng.sample(CORE, len(CORE))
    other = [t for t in FUNDAMENTALS if t not in CORE]
    rng.shuffle(other)
    common = []
    scenarios = rng.sample(SCENARIOS, len(SCENARIOS))
    if company != "all":
        topics = COMPANIES[company]["topics"]
        target = rng.sample(topics, len(topics))
        scenarios = [f"{angle} in the context of {target[(i+3) % len(target)]}"
                     for i, angle in enumerate(scenarios)]
        core = [t for t in core if t not in target]
        other = [t for t in other if t not in target]
    else:
        target = []
    while core or other or target:
        for pool in ((target, core, other, target, core) if company != "all" else (core, other, core, other, core)):
            if pool:
                common.append(pool.pop(0))
    return {"common": common, "scenario": scenarios, "resume": PROJECTS,
            "experience": experience}


def coding_tasks(company):
    if company == "all":
        return TASKS
    records = COMPANIES[company]["records"]
    first = f"A driver produces {records}. In C, return the index of the lowest set bit in its uint32_t pending mask, or -1 if empty."
    second = f"An array holds integer IDs from {records}. In C, compact consecutive duplicate IDs in place, preserving order. Return the new length; handle empty input."
    third = f"A singly linked queue holds {records}. In C, reverse its nodes in groups of k using constant extra space. Leave incomplete groups unchanged and handle k <= 1."
    if company == "Qualcomm":
        second = "In C, find the length of the shortest contiguous run of display DMA transfers whose total bytes reach a given positive target. Sizes are positive uint32_t values. Handle no match and avoid overflow. Aim for O(n) time."
    return first, second, third


def theory_slot(order, index):
    cycle, offset = divmod(index, len(CYCLE))
    if cycle == 0 and order.get("intro"):
        offset = INTRO_OFFSETS[offset]
    kind = CYCLE[offset]
    position = cycle * CYCLE.count(kind) + CYCLE[:offset].count(kind)
    topics = order[kind]
    return {"kind": kind, "topic": topics[position % len(topics)],
            "difficulty": DIFFICULTIES[order["experience"]][offset]}


def record(properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


STRING = {"type": "string"}
LIST = {"type": "array", "items": STRING}
TURN = record({"follow_up": {"type": "boolean"}, "question": STRING})
REPORT = record({"summary": STRING, "scores": record({key: {"type": ["integer", "null"], "minimum": 0, "maximum": 100}
                                                       for key in CATEGORIES}),
                 "strengths": LIST, "gaps": LIST, "study_plan": LIST, "coding_review": LIST})
