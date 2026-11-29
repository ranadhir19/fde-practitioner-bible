#!/usr/bin/env python3
"""Engagement 2 starter — The Messy Middle.

A runnable skeleton. The chapter builds the real system step by step on top
of this entry point; every step's output is verified before it is printed.
"""
import json
import sys

ENGAGEMENT = 2
TITLE = "The Messy Middle"


def summarise() -> dict:
    return {"engagement": ENGAGEMENT, "title": TITLE, "status": "skeleton-ready"}


def main(argv=None) -> int:
    print(json.dumps(summarise(), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
