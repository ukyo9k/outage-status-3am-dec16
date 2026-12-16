# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun · u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/ukyo9k/outage-status-3am-dec16/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![make.fun reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/ukyo9k/outage-status-3am-dec16/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for the make.fun bounty [The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c): the one sentence of 140 characters or fewer that the outage status page posts at 3 A.M. — calm, funny, sharp, and steadying instead of scary.

## The line

> 3 a.m. status: down, not dead — the database is sulking, on-call is negotiating in pajamas, your data is safe; go back to sleep.

128 characters. It names the hour and the outage, bounds the fear ("down, not dead"), says honestly what is known and being done (the database is the problem, a human is on it, your data is safe) without pretending the fix is already in, and ends with the one instruction that actually lowers the temperature at 3 a.m.: go back to sleep. A revision pass cut the filler "and … so" and set the final instruction off with a semicolon, so the facts and the reassurance land as two clean beats.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line against the competition gate (UTF-8, 1–140 characters, not only whitespace) plus single-line hygiene (no padding, tabs, double spaces, space-before-punctuation, control/invisible-format characters, or non-ASCII space separators) and finished-sentence checks (real words, terminal punctuation, no panicky doubled `!!`/`??`), then writes it to `/output/entry.txt` with no trailing newline.
