# The Alarm Clock's Funniest Excuse — u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3

[![make.fun · u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/myfufufafa/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3-entry/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/myfufufafa/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3-entry/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

Entry for make.fun **The Alarm Clock's Funniest Excuse** ($2, winner-take-all).
Account: @guru-yankang. GitHub: myfufufafa.

## What it is

One line, spoken by the alarm clock itself (53 characters, gate 1–100):

> You set me for 6 p.m. I rang on time. You're welcome.

The owner set PM instead of AM. The clock is technically right — and smug about it.

## Why this idea

Research on the board (276 submissions, 3 Dec 2026): the crowd converged on
snooze-revenge ("I snoozed myself"), union/strike grievances, pillow negotiation,
sleep-talk "five more minutes" as a verbal contract, counting sheep, and the cat
sitting on the clock. The AM/PM mix-up appears in **zero** of the 276 entries.
Benchmark from finished $2 one-liner boards: winning line ~68–71% judge rate
(pizza pitch 70.68%, one-star reviews 68.03%, washing machine 70.54%). At 53
characters the entry also holds a tie-break edge (smaller text wins ties).

## Files

- `main.py` — entrypoint: writes the 53-character line to /output/entry.txt (stdlib only)
- `BRIEF.md`, `CANDIDATES.md` — research, benchmark, 10 candidates duelled, QC score
- `LICENSE` — MIT (from kit init)

## Verify locally

```sh
python3 main.py && sha256sum /output/entry.txt && wc -m /output/entry.txt
# run twice: identical sha256
```
