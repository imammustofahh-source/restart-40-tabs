"""Restart Required: write the honest popup line to entry.txt.

The joke is timing plus confession: the popup admits it chose the worst
moment (40 unsaved tabs, a form at 98%) and promises to do it again in
10 minutes, so the turn lands in the final clause.
"""
import os
from pathlib import Path

ENTRY = (
    "Restart required to install updates. Yes, now, with your 40 unsaved "
    "tabs and that form at 98%. We waited all week for a moment this "
    "inconvenient, and we'll do it again in 10 minutes."
)

assert len(ENTRY) <= 199, len(ENTRY)
assert "\n" not in ENTRY  # one popup line, no paragraphs

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
