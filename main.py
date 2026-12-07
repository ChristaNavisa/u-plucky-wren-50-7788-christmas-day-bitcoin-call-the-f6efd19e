import os

ENTRY_TEXT = "Bitcoin trades near $47,000 on 7 December, up 15% from a weekend low of $40,953, its lowest since January 2024. What matters is what caused the fall: US spot ETFs have lost $1.38 billion in December's first four sessions, including a $715.6 million outflow on 3 December, the largest since May, after a record $6.2 billion left in November. BlackRock's IBIT accounts for $1.13 billion of it. The trigger was fear that AI advances threaten encryption, a narrative with no fix before Christmas. But every daily close since has stayed above $43,000, and December is already down 21% from its $58,914 open. Call: $44,000 on Christmas Day, range $40,000-$50,000, confidence 55%. Wrong if: ETF outflows reverse to two straight weeks of inflows, or price closes below $40,000."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
