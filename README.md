# One Sentence to Grow AgentQuest

[![Competition](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/dewikagura/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/dewikagura/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on [make.fun](https://make.fun).

## The entry

> Add a 'Rescue streak' button on the check-in screen: spend 7 total check-in days — the count that never resets — to buy back a missed day, so one slip no longer ends a 30-day streak and lapsed holders keep checking in toward 1,000 holders.

239 characters, one sentence, written by `main.py` to `/output/entry.txt`.

## How it works

AgentQuest is a set of free soulbound badges for Binance .ai Agent ID holders on BNB Chain. Holders check in once per UTC day to build a streak, with milestone badges at 3 / 7 / 14 / 30 days. Miss a full UTC day and the streak resets — but total check-in days never reset. The sponsor's stated goal is 1,000 unique holders.

The single biggest streak killer is one missed day: a holder on day 29 loses everything to one slip, and many never come back. This entry proposes a **Rescue streak** button on the check-in screen that lets a holder spend 7 of their banked total check-in days — the count that already exists and never resets — to buy back that one missed day and keep the streak alive.

Why it grows AgentQuest:

- **It uses a mechanic that already exists.** No new badge, no new currency, no new product — just the total-days count every holder already has, spent on the check-in flow they already use.
- **It turns past loyalty into a reason to stay.** Days a holder already banked become the price of saving a streak, so a break stops being a reason to quit.
- **It protects the longest streaks.** A 30-day streak is the hardest milestone to reach and the most painful to lose; rescuing it keeps the most committed holders checking in daily, and every kept holder is one more toward the 1,000-holder goal.

Note: the price of 7 total days is this entry's own design proposal, not an existing AgentQuest rule. All other facts in the sentence — the check-in screen, total check-in days never resetting, the 30-day milestone, the 1,000-holder goal — are verified AgentQuest mechanics.

## How to run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`. Deterministic: every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
