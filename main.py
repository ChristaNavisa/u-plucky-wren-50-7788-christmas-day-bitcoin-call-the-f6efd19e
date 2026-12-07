"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one short English Bitcoin outlook to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up 7% from a weekend low of "
    "$40,953, its lowest since January 2024. What matters is what caused the "
    "fall: US spot ETFs have lost $1.38 billion in December's first four "
    "sessions, including a $715.6 million outflow on 3 December, the largest "
    "since May, after a record $6.2 billion left in November. BlackRock's "
    "IBIT accounts for $1.13 billion of it. The trigger was fear that AI "
    "advances threaten encryption, a narrative with no fix before Christmas. "
    "But $41,000 held twice in three days, and December is already down 21% "
    "from its $58,914 open. Call: $44,000 on Christmas Day, range "
    "$40,000-$50,000, confidence 55%. Wrong if: ETF outflows reverse to two "
    "straight weeks of inflows, or price closes below $40,000."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 800):
        raise ValueError(f"entry length {len(text)} outside 1-800 characters")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # The gate reads exactly this file: one text, no trailing newline,
    # so the byte count is stable across runs and sandboxes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
