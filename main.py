#!/usr/bin/env python3
"""Best Advice entry: writes one sentence to /output/entry.txt."""

import os

LINE = "My father said never trust anyone who is rude to a waiter, because how someone treats people they don't need is exactly who they are."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
