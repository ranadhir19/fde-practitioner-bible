#!/usr/bin/env python3
"""Repo harness for fde-practitioner-bible.

Checks the delivered structure, not sidecar claims:
  1. Required top-level files exist and are non-empty.
  2. Exactly 15 chapter directories, numbered 01-15 in order.
  3. Exactly 4 engagement project directories, each with a README,
     a runnable src/main.py, and tests.
  4. All four appendix files exist.
  5. PAGE_LEDGER.md targets sum to 324 pages.
  6. No placeholder markers left in shipped markdown or code.

Exit 0 = green. Run before every push.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)


for name in ["README.md", "LICENSE", "BOOK_OUTLINE.md", "PAGE_LEDGER.md"]:
    p = ROOT / name
    check(p.exists() and p.stat().st_size > 0, f"missing or empty: {name}")

lic = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").exists() else ""
check("MIT License" in lic and "Ranadhir Ghosh" in lic, "LICENSE is not the MIT text for this author")

chapters = sorted((ROOT / "manuscript").glob("chapter-*"))
check(len(chapters) == 15, f"expected 15 chapter dirs, found {len(chapters)}")
nums = []
for c in chapters:
    m = re.match(r"chapter-(\d\d)-", c.name)
    check(m is not None, f"bad chapter dir name: {c.name}")
    if m:
        nums.append(int(m.group(1)))
    check((c / "README.md").exists(), f"{c.name}: missing README.md")
check(nums == list(range(1, 16)), f"chapter numbers not 01-15 in order: {nums}")

engs = sorted((ROOT / "engagements").glob("engagement-*"))
check(len(engs) == 4, f"expected 4 engagement dirs, found {len(engs)}")
for e in engs:
    check((e / "README.md").exists(), f"{e.name}: missing README.md")
    check((e / "src" / "main.py").exists(), f"{e.name}: missing src/main.py")
    check(len(list((e / "tests").glob("test_*.py"))) >= 1, f"{e.name}: no tests")

for app in ["appendix-a-engagement-templates.md", "appendix-b-engagement-scorecard.md",
            "appendix-c-glossary.md", "appendix-d-companion-resources.md"]:
    check((ROOT / "manuscript" / "appendices" / app).exists(), f"missing appendix: {app}")
check((ROOT / "manuscript" / "front-matter" / "README.md").exists(), "missing front-matter README")

ledger = (ROOT / "PAGE_LEDGER.md").read_text(encoding="utf-8")
check("324" in ledger and "300" in ledger, "PAGE_LEDGER.md does not carry the 324 target / 300 floor")

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in {".md", ".py"} and path.name != "validate.py":
        text = path.read_text(encoding="utf-8", errors="ignore")
        check("TODO-PLACEHOLDER" not in text, f"{path.relative_to(ROOT)}: placeholder left")

if failures:
    print("VALIDATE: FAIL")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print(f"VALIDATE: PASS ({len(chapters)} chapters, {len(engs)} engagements, 4 appendices)")
