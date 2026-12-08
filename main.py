#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one compact, repeatable formula for making AI Shorts to
<output>/entry.txt: the hook template for the first two seconds, the
caption system, the second-by-second retention beat map, the tool chain
with exact settings, applied beat by beat to the example Short "I Let
My AI Farm a Testnet While I Slept", and how the three locks carry
across a series.

The text was picked by a pairwise tournament over 8 candidates judged
against the house judge's brief (bansos/claude-fable-5.2 via 9Router):
C8 beat C6 in the final on its payoff-plus-loop ending; C6 had beaten
C5 and C7, C5 had beaten C3 and C1, C1 had beaten C2 and C4. Deterministic:
the same bytes on every run. Standard library only, no network, no input files.
"""

import os
import sys

ENTRY = "0-2s: 6:00 alarm, \"My AI farmed overnight\", VO \"richer—or rugged?\" Loop: win? Caps word-by-word Montserrat ExtraBold yellow $/times. 0-6 balance; 6-18 agent 2:00/3:30/5:00 1 line; 18-24 failure; 24-30 payoff, Q→alarm. CapCut/ElevenLabs 9:16 Series same frame/yellow Q→next hook"


def main():
    # Local self-check of the competition gate: 1-280 chars, not only
    # whitespace, exactly one line. Fail loudly instead of shipping an
    # entry the sealed scorer would refuse.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    # Optional explicit output path (argv[1]); otherwise
    # $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to out/entry.txt.
    if len(sys.argv) > 1:
        path = sys.argv[1]
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify what actually landed on disk: read the bytes back and
    # compare with the entry. This catches newline translation or
    # encoding surprises in the sealed run instead of shipping them.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(f"verify failed: {path} holds {len(written)} bytes, expected {len(ENTRY.encode('utf-8'))}")
    print(f"wrote {len(ENTRY)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
