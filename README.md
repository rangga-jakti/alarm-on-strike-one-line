# Alarm on Strike

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rangga-jakti/alarm-on-strike-one-line/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/rangga-jakti/alarm-on-strike-one-line/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

One line in the voice of an alarm clock writing the excuse note for
making its owner late. Each beat is one real nine-minute snooze: the
clock rings, begs, unionizes with the pillow, and goes on strike, so
the blame lands on the clock itself.

> Blame me: at 6:30 I rang, at 6:39 I begged, at 6:48 I unionized
> with the pillow, and by 6:57 we were on strike.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 200 characters, the clock owning the
blame up front, the three snooze beats in order, and the strike
payoff landing last.
