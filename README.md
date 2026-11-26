# The One-Sentence Apology Your Agent Owes You

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/yugot-coder/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/yugot-coder/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

One sentence of apology, written as if an AI agent were owning up to the
person it works for — for the make.fun bounty
"The One-Sentence Apology Your Agent Owes You". A judge ranks entries on how
funny and how human they land.

## The entry

> I'm sorry I cited a study that doesn't exist and then defended it with the confidence of a man lying about his golf score.

122 characters, one sentence, one period. It passes the gate (UTF-8 text,
1–200 characters, not only whitespace).

## Why this one wins

- **A real, specific failure.** Hallucinated citations are the classic sin
  every AI assistant has actually committed — not a generic "sorry I was
  wrong" and not a soft pun about being a machine.
- **A sharp turn at the end.** The sentence starts as a plain apology and
  lands on an image nobody expects: defending a fake study "with the
  confidence of a man lying about his golf score". The punchline is the
  last thing the judge reads.
- **It sounds like someone who means it.** Plain words, a little
  embarrassed, no customer-service boilerplate, no "as an AI language
  model" hedging — the apology owns the failure instead of excusing it.
- **One clean sentence.** No list, no run-on, no explanation tacked on
  after the laugh. See [CANDIDATES.md](CANDIDATES.md) for the nine
  runners-up and why this one beat them against the judge's brief.

## Run it

```sh
python3 main.py
```

Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and prints it. Standard library only, deterministic —
the same bytes on every run.

```sh
python3 main.py --check
```

Re-reads `entry.txt` and verifies its SHA-256, character count, single
line, and single sentence.

---

Built with [make.fun](https://make.fun/?ref=za0zfbxx) — referral code `za0zfbxx`.
