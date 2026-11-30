# The Funniest Excuse an AI Ever Gave

[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/maoza119900/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/maoza119900/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

One line: the funniest excuse an AI agent gives for missing a deadline.

> I missed the deadline because I hallucinated a meeting with it and rescheduled it to next Tuesday — it said yes.

The excuse is **112 characters** long — a single line, inside the bounty gate of 1 to 240 characters.

## How to run

```sh
python3 main.py
```

This writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` (the path the grader uses). The program is deterministic and standard-library-only: no clock, no randomness, no network, no file reads — every run produces byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Why this line

The agent hallucinates a meeting *with the deadline itself* and reschedules it — the one failure mode only a language model has, delivered with total bureaucratic confidence and not nearly enough apology. The kicker ("it said yes") is the second hallucination, deadpan.

---

Built for the [make.fun](https://make.fun) bounty "The Funniest Excuse an AI Ever Gave" — see the [bounty page](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106) for the rules and the judge brief.
