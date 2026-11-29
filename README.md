# The Forward Deployed Engineer — A Practitioner's Bible

Companion repository for the book *The Forward Deployed Engineer — A
Practitioner's Bible* by Ranadhir Ghosh.

The book is the reference a working Forward Deployed Engineer (FDE) keeps on
the desk: the complete craft — discovery, scoping, prototyping, evaluation,
integration, deployment in hard environments, value proof, and career growth —
taught the way the job actually happens, inside simulated engagements, day by
day, with real code the reader builds step by step.

> No real customer data appears anywhere in this book or repository. Every
> company, character, and dataset is a fictional composite, and the book says
> so up front.

## How this repository is organised

| Path | What it holds |
|---|---|
| `BOOK_OUTLINE.md` | The full book map: parts, chapters, page targets, appendices |
| `PAGE_LEDGER.md` | Drafted pages per chapter against the master-plan targets (book completes at 300+ pages) |
| `manuscript/` | Chapter sources, in production order: front matter, Parts I–IV, the four Part III engagements, appendices |
| `engagements/` | One runnable project per Part III simulated engagement, with tests and run notes |
| `validate.py` | The repository harness. Run it before every push; a push happens only on PASS |

## The four simulated engagements

1. **First Deployment** — an Associate FDE, mentored, builds a support-ticket
   triage copilot for a mid-size SaaS company.
2. **The Messy Middle** — a mid-level FDE, solo, builds document intelligence
   for a regional insurer with legacy systems and dirty data.
3. **The Regulated Fortress** — a Senior FDE leads a two-person pod deploying
   an AI platform inside a bank: air-gapped, governed, audited.
4. **The Rescue** — a Staff FDE takes over a failing deployment at a logistics
   group and turns it around across three sites.

Each engagement's staffing decision is argued on the page from the book's
Chapter 4 framework, including who was *not* assigned and why.

## Companion video

The book cross-references the free Forward Deployed Engineer course on
YouTube (playlist PLNUg5Nda3X3c). The chapter-to-lesson map lives in
Appendix D (`manuscript/appendices/appendix-d-companion-resources.md`) and is
populated only with lessons that are actually live. No chapter depends on the
videos — the book stands alone.

## Licence

MIT — see `LICENSE`. The book manuscript itself is the author's work in
progress toward publication; the code in `engagements/` is MIT-licensed.
