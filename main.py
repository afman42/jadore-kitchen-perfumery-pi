import os
from pathlib import Path

ENTRY_TEXT = """J'adore, Inspired — 50 g eau de parfum (20% concentrate)
Cosmetic-grade fragrance materials only; gloves; follow each supplier's skin-use limit; 0.01 g scale.
Base: musk 1.2 g, vanilla 0.9 g, cedar 0.5 g, blackberry 0.4 g. Heart: jasmine 1.4 g, lily-of-the-valley 0.9 g, tuberose 0.8 g, rose 0.7 g, freesia 0.6 g, orchid 0.5 g, plum 0.4 g, violet 0.4 g. Top: pear 0.4 g, magnolia 0.3 g, melon 0.2 g, peach 0.2 g, mandarin 0.1 g, bergamot 0.1 g. Concentrate 10.0 g + perfumer's alcohol 40.0 g.
Mixing: weigh base into a clean glass bottle, swirl; add heart, swirl again. Add top last, pour in alcohol, cap, shake 1 minute until clear; rest 1 hour, shake again if cloudy.
Macerate 3 weeks cool and dark, shaking daily in week 1, then twice weekly; cure 1 more week undisturbed, then decant to a spray bottle.
Patch test: one spray on inner elbow, wait 24 hours; do not use if it burns, itches or reddens. Avoid eyes/broken skin; flammable, keep from flame/children, never ingest. Inspired-by only."""


def write_entry():
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError(f"entry text length {len(ENTRY_TEXT)} outside 1..1000")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
