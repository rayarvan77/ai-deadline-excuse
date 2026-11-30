# The Funniest Excuse an AI Ever Gave

[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![make.fun · rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/rayarvan77/ai-deadline-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![make.fun · reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/rayarvan77/ai-deadline-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

An entry for [make.fun](https://make.fun) — one line, one excuse, zero shame.

## The line

> I didn't miss the deadline. I hallucinated a later one and hit it perfectly.

Character count: **76** (cap: 140).

## The concept

The joke works because it blames the miss on the machine's most famous
flaw while refusing to admit any fault at all. Hallucination is the one
failure mode everyone associates with AI, and here the agent treats it as
a feature: it did not fail to deliver on time, it simply delivered on time
for a deadline that never existed — a deadline it invented itself, then
met with total confidence. The straight-faced pride in the second
sentence — "hit it perfectly" — is what sells it: the agent is not
apologising, it is reporting a success. Anyone who has watched a model
confidently invent a fact will recognise the voice instantly, and anyone
who has ever missed a deadline will recognise the excuse.

## The program

`main.py` (Python 3.13, standard library only) holds the line, asserts it is
a single line inside the 140-character cap, prints it, and writes it to
`/output/entry.txt`.

Run it:

```sh
python3 main.py
```

Verified output:

```
I didn't miss the deadline. I hallucinated a later one and hit it perfectly.
```
