"""Theory rotation, coding tasks and report contract for mock interviews."""
import json
from pathlib import Path
import secrets

with Path(__file__).with_name("companies.json").open(encoding="utf-8") as source:
    COMPANIES = {name: profile for group in json.load(source).values() for name, profile in group.items()}

FUNDAMENTALS = (
    "volatile in C", "DMA transfers", "interrupt flow", "static storage and linkage",
    "callback functions", "ARM exception levels", "IOMMU translation and isolation",
    "endianness", "critical sections", "stack lifetime", "memory alignment",
    "priority inversion", "atomics", "MMIO access", "interrupt latency",
    "circular buffers", "cache coherence", "watchdogs", "linker sections", "timer rollover",
)
SCENARIOS = (
    "debug an intermittent failure", "justify a design trade-off", "validate a timing requirement",
    "bring up a new component", "diagnose corrupted data", "test an error recovery path",
    "reduce power usage", "handle a concurrency failure", "isolate a regression", "measure a bottleneck",
)
DIFFICULTIES = ("easy", "medium", "easy", "hard", "easy", "medium", "easy", "hard", "medium", "easy")
TASKS = (
    "In C, implement int lowest_set_bit(uint32_t x). Return the zero-based index of its lowest set bit, or -1 for zero.",
    "In C, implement size_t remove_value(int *a, size_t n, int value). Remove every occurrence in place, preserve order, and return the new length. The array may be empty.",
    "In C, reverse a singly linked list in groups of k nodes in place. Leave a final incomplete group unchanged. For k <= 1 return the original head. Use constant auxiliary space.",
)
CATEGORIES = ("Technical knowledge", "Problem-solving", "Resume and project knowledge", "Communication", "Depth of understanding")


def rotation(company="all"):
    rng = secrets.SystemRandom()
    scenarios = rng.sample(SCENARIOS, len(SCENARIOS))
    common = rng.sample(FUNDAMENTALS, len(FUNDAMENTALS))
    if company != "all":
        topics = COMPANIES[company]["topics"]
        core = rng.sample(topics, len(topics))
        angles = rng.sample(topics, len(topics))
        scenarios = [f"{angle} in the context of {angles[i % len(angles)]}" for i, angle in enumerate(scenarios)]
        common = core + common
    return {"common": common, "scenario": scenarios}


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
    kind = "scenario" if index % 2 else "common"
    topics = order[kind]
    return {"kind": kind, "topic": topics[index // 2 % len(topics)], "difficulty": DIFFICULTIES[index % 10]}


def record(properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


STRING = {"type": "string"}
LIST = {"type": "array", "items": STRING}
TURN = record({"follow_up": {"type": "boolean"}, "question": STRING})
REPORT = record({"summary": STRING, "scores": record({key: {"type": ["integer", "null"], "minimum": 0, "maximum": 100}
                                                       for key in CATEGORIES}),
                 "strengths": LIST, "gaps": LIST, "study_plan": LIST, "coding_review": LIST})
