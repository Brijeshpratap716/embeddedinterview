#!/usr/bin/env python3
"""Execute every reference solution with the actual browser-instrumented harness."""
import concurrent.futures
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import load_problems, problem_sources


def browser_check(inputs):
    result = subprocess.run(
        ["node", "scripts/check_browser_harness.js"], cwd=ROOT,
        input=json.dumps(inputs), capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)


def execute(item):
    entry, generated = item
    lang = entry["lang"]
    compiler, standard, ext = ("gcc", "gnu11", ".c") if lang == "c" else ("g++", "gnu++17", ".cpp")
    with tempfile.TemporaryDirectory() as tmp:
        source = pathlib.Path(tmp) / ("solution" + ext)
        exe = pathlib.Path(tmp) / "solution"
        source.write_text(entry["solution"] + "\n" + generated["instrumented"], encoding="utf-8")
        try:
            result = subprocess.run([compiler, "-O1", "-pthread", "-std=" + standard, str(source), "-o", str(exe)], capture_output=True, text=True, timeout=20)
            if result.returncode:
                return entry, generated, "", result.stderr
            result = subprocess.run([str(exe)], capture_output=True, text=True, timeout=8)
            output = result.stdout
            counts = {int(line): (int(ok), int(bad)) for line, ok, bad in re.findall(r"^EI_RESULT (\d+) (\d+) (\d+)$", output, re.M)}
            missing = set(generated["lines"]) - counts.keys()
            if result.returncode or "All tests passed" not in output or missing or any(not ok or bad for ok, bad in counts.values()):
                return entry, generated, output, f"Missing checks: {sorted(missing)}\n" + output + result.stderr
            return entry, generated, output, ""
        except subprocess.TimeoutExpired:
            return entry, generated, "", "Timed out"


def main():
    entries = [{"slug": p["slug"], "lang": lang, "tests": tests, "solution": sol}
               for p in load_problems() for lang, (_, tests, sol) in problem_sources(p).items()]
    generated = browser_check(entries)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(execute, zip(entries, generated)))
    failures = [(entry, error) for entry, _, _, error in results if error]
    for entry, error in failures:
        print(f"{entry['slug']} ({entry['lang']}):\n{error}")
    successes = [{**entry, "stdout": stdout} for entry, _, stdout, error in results if not error]
    browser_check(successes)
    visible = sum(min(3, len(g["lines"])) for g in generated)
    hidden = sum(max(0, len(g["lines"]) - 3) for g in generated)
    print(f"{len(entries) - len(failures)}/{len(entries)} reference solutions passed.")
    print(f"{visible} visible and {hidden} hidden assertion lines checked across both languages.")
    print(f"{len(entries)} browser visibility regression checks passed; {len(successes)} actual output parsing checks passed.")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
