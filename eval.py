"""Run the reviewer on every buggy case and check whether the fixed code passes its asserts.

Usage:  python eval.py
Needs GEMINI_API_KEY. Writes results.md, which you can paste into your README.
"""
import subprocess
import sys
import time

from cases import CASES
from reviewer import make_client, review_code


def passes(code, checks):
    """Run code + asserts in a separate process so bad code cannot crash this script."""
    try:
        proc = subprocess.run(
            [sys.executable, "-c", code + "\n" + checks],
            capture_output=True, text=True, timeout=5,
        )
        return proc.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def main():
    client = make_client()
    rows = []
    fixed_count = 0

    for case in CASES:
        print(f"Testing: {case['name']} ...", flush=True)
        try:
            result = review_code(client, case["code"], "Python")
            found = len(result["bugs"]) > 0
            fixed = passes(result["fixed_code"], case["checks"])
        except Exception as e:
            print(f"  error: {e}")
            found, fixed = False, False
        fixed_count += fixed
        rows.append((case["name"], "yes" if found else "no", "PASS" if fixed else "FAIL"))
        time.sleep(3)  # stay under free-tier rate limits

    lines = [
        f"**Result: {fixed_count}/{len(CASES)} buggy snippets fixed correctly (fix verified by running asserts).**",
        "",
        "| Case | Bug detected | Fixed code passes tests |",
        "|---|---|---|",
    ]
    lines += [f"| {n} | {f} | {p} |" for n, f, p in rows]
    report = "\n".join(lines)
    print("\n" + report)
    with open("results.md", "w", encoding="utf-8") as fh:
        fh.write(report + "\n")


if __name__ == "__main__":
    main()
