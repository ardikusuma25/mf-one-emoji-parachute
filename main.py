# One Emoji for the Market Today (make.fun)
# Gate: /output/entry.txt is exactly one emoji.
# Revision: the first entry (a roller coaster) was never scored -
# an earlier entry from another account used the same emoji, and
# identical entries go unranked. This one tells the same day
# differently: Bitcoin fell to $40,787, then the fall slowed and
# it recovered toward $44,000 (OKX/CoinGecko, 6 Dec) - a drop
# with the parachute open.

import os

ENTRY = '🪂'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
