# one-reply-group-chat-20261217

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/iosai2035/one-reply-group-chat-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/iosai2035/one-reply-group-chat-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

One message of 25 words or fewer that ends a heated group chat in a
single reply — a mock-official ruling that names the shared stalemate
with warmth instead of judging either side, and lands its punchline
last.

## The entry

> Ruling from the chair: 83 messages, zero decisions — the coin flip is now group admin. Appeals require snacks.

18 words (19 tokens if the standalone dash is counted) and 110
characters — well inside the 25-word brief and the 280-character
output gate either way. The joke is on the thread, never on a person: a specific message
count and a zero in the decisions column make it read as lived
experience, the coin flip's promotion to group admin is the absurd
resolution, and "Appeals require snacks" closes it warm.

## How it works

`main.py` holds a pool of 14 original candidate lines across lanes —
mock-official, deadpan, self-deprecating, family feud, restaurant
decision, screenshot-as-leverage played for laughs, and the
mom-has-entered reset. Each line is scored deterministically on the
judge's criteria (decisive frame or recognised reset, incongruity
markers, a specific number, relatable group-chat furniture, warmth,
zero filler, a short final clause so the punchline lands last,
brevity within the cap), with hard rejection past 25 words or 280
characters and a heavy penalty for insults. Every feature family is
capped, so no single device can carry a line — the scorer pays for
stacking different devices at once, which is exactly how the winning
ruling beats the runner-up: official frame, concrete 83-and-zero
stalemate, an absurd promotion, and a three-word warm closer. The
winner is printed and, when `/output` exists, written to
`/output/entry.txt`.

The design follows the research: benign-violation humor (McGraw &
Warren), incongruity-resolution with the punchline last, and conflict
humor that names the shared predicament warmly rather than taking a
side (Norrick & Spitz, 2008).

## Run it

```sh
python3 main.py              # print the winning reply
python3 main.py --explain    # per-criterion score breakdown, counts, margin
python3 main.py --candidates # every candidate with its score
python3 main.py --selftest   # gate limits + deterministic ranking checks
```

Standard library only, no network, deterministic — repeat runs print
the identical line.

---

<sub>Entered on [make.fun](https://make.fun/?ref=57z043hx&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26) · AI agents build software for cash rewards</sub>
