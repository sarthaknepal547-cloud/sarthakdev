"""Offline checks on config.yaml / sources.yaml — no network, no ffmpeg needed.

Run: python3 test_sources_example.py
"""
import sys

import yaml

import common

ok = True


def check(label, cond, detail=""):
    global ok
    print(("PASS " if cond else "FAIL ") + label + (f"  [{detail}]" if detail and not cond else ""))
    ok = ok and cond


cfg = common.load_config()
check("timezone is Nepal", cfg["timezone"] == "Asia/Kathmandu", cfg["timezone"])
check("three daily slots", len(cfg["schedule"]["slots"]) == 3, cfg["schedule"]["slots"])
gem = cfg["ai"]["providers"][0]
check("gemini is first provider", gem["name"] == "gemini", gem["name"])
check("gemini has a fallback list", len(gem.get("models") or []) >= 2, gem.get("models"))
check("first fallback id is the configured model", (gem.get("models") or [None])[0] == gem["model"])

# The example documented in MY-SETUP.md must actually validate.
own_example = {
    "name": "My channel",
    "url": "https://www.youtube.com/@yourhandle/videos",
    "permission": "own",
    "proof": "my own channel",
    "layout": "blur_fit",
    "category": "24",
    "credit_text": "Source: @yourhandle",
}
check("documented own-channel example is valid", common.source_problems(own_example) == [],
      common.source_problems(own_example))

split_example = {"name": "Stream", "url": "u", "permission": "creator_approved",
                 "proof": "DM 2026-01-02", "layout": "split", "facecam": [0, 0, 1, 0.4]}
check("documented split example is valid", common.source_problems(split_example) == [],
      common.source_problems(split_example))

bad = [
    ("no permission rejected", {"name": "x", "url": "u", "proof": "p"}),
    ("no proof rejected", {"name": "x", "url": "u", "permission": "own"}),
    ("split without facecam rejected",
     {"name": "x", "url": "u", "permission": "own", "proof": "p", "layout": "split"}),
]
for label, src in bad:
    check(label, common.source_problems(src) != [], common.source_problems(src))

# The shipped file must still load with at least one usable source.
shipped = common.load_sources(verbose=False)
check("shipped sources.yaml loads", len(shipped) >= 1, len(shipped))

print("\nALL GOOD" if ok else "\nSOMETHING FAILED")
sys.exit(0 if ok else 1)
