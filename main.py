#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing one growth idea for AgentQuest:
let holders spend banked total check-in days to rescue a missed day
and save their streak.
"""

ENTRY = (
    "Add a 'Rescue streak' button on the check-in screen: spend 7 total "
    "check-in days \u2014 the count that never resets \u2014 to buy back a "
    "missed day, so one slip no longer ends a 30-day streak and lapsed "
    "holders keep checking in toward 1,000 holders."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
