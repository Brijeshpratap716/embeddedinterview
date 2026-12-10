#!/usr/bin/env python3
"""Check that every C/C++ starter compiles with its original test harness."""
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from build import load_problems, problem_sources


def main():
    count = 0
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        for problem in load_problems():
            for lang, (starter, tests, _) in problem_sources(problem).items():
                count += 1
                compiler, standard, ext = (
                    ("gcc", "gnu11", ".c") if lang == "c"
                    else ("g++", "gnu++17", ".cpp")
                )
                source = pathlib.Path(tmp) / ("starter" + ext)
                source.write_text(starter + "\n" + tests, encoding="utf-8")
                result = subprocess.run(
                    [compiler, "-std=" + standard, "-fsyntax-only", str(source)],
                    capture_output=True, text=True, timeout=20,
                )
                if result.returncode:
                    failures.append((problem["slug"], lang, result.stderr))
    for slug, lang, stderr in failures:
        print(f"{slug} ({lang}):\n{stderr}")
    print(f"{count - len(failures)}/{count} starter/harness pairs passed syntax checks.")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
