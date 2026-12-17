#!/usr/bin/env python3
"""
The One Reply That Ends Any Group-Chat Argument -- make.fun entry.

One message, 25 words or fewer, that stops a heated group chat cold.
An AI judge compares entries pairwise: capable of ending the argument,
funnier, more relatable, more original, punchy within 25 words.

Method (research first, then build):
  * Benign-violation theory (McGraw & Warren): humor lands when something
    breaks a norm yet stays clearly harmless -- a mock-official "ruling"
    in a chat about nothing is exactly that shape.
  * Incongruity-resolution: set up a familiar frame (a committee, a
    chairperson, an appeals process), then resolve it with an absurd
    but instantly graspable twist, punchline last.
  * Conflict humor (Norrick & Spitz, 2008): laughter defuses disputes
    when it names the shared predicament with warmth instead of judging
    either side -- nobody in the line is the villain; the thread is.
  * Specificity beats generality: a concrete message count and a zero
    in the decisions column read as lived experience, not a template.
  * Self-deprecation and light absurd escalation stay benign; punching
    down, real threats, or anything needing a follow-up explanation
    all fail the brief.

So the strongest lane is mock-official procedure applied to a trivial
stalemate, ending on a small warm absurdity. The pool below spans that
lane and its neighbours (deadpan, self-deprecating, family feud,
restaurant decision, screenshot-as-leverage played for laughs, the
mom-has-entered reset, and more); every line is original. Each is
scored deterministically on the judge's criteria and the winner is
printed and, when /output exists, written to /output/entry.txt.

Gate: /output/entry.txt is UTF-8, 1-280 characters; brief: <=25 words.
Standard library only, no network, fully deterministic.
"""

import argparse
import os
import re
import sys

MAX_WORDS = 25
MAX_CHARS = 280

# --------------------------------------------------------------------------
# Candidate pool: (lane, line). All lines original; warm, never punching
# down, no real threats -- the joke is always on the thread itself.
# --------------------------------------------------------------------------
CANDIDATES = [
    ("mock-official",
     "Ruling from the chair: 83 messages, zero decisions — the coin flip "
     "is now group admin. Appeals require snacks."),
    ("mock-official",
     "The committee has reviewed 214 messages and reached one verdict: "
     "we are ordering pizza and never speaking of this again."),
    ("deadpan",
     "We've now spent longer choosing than the thing itself takes. "
     "I'm flipping a coin and going to bed."),
    ("self-deprecating",
     "As the person who started this thread, I accept full blame and "
     "hereby sentence us all to snacks and silence."),
    ("family-feud",
     "Grandma has entered the chat, seen the holiday debate, and "
     "scheduled everyone for 6 p.m. at her house. Case closed."),
    ("restaurant-decision",
     "Forty minutes, nine restaurants, zero votes: the first place "
     "anyone mentioned wins, and I'm already in the car."),
    ("screenshot-light",
     "I have screenshots of everyone agreeing to this last Tuesday. "
     "Shall I present exhibit A, or are we done?"),
    ("mom-has-entered",
     "Mom just liked a message from 2023, which means she's reading "
     "everything. Everyone suddenly agree and smile."),
    ("deadpan",
     "Plot twist: nobody here actually cares, we just all hate being "
     "the first to stop typing."),
    ("mock-official",
     "Motion to adjourn carries unanimously, mostly because the group "
     "name just changed to 'please stop'."),
    ("self-deprecating",
     "I muted this chat in March and just unmuted it. You're all "
     "still on the same topic. I'm weirdly proud."),
    ("family-feud",
     "Whoever wins, Dad still tells the same story at dinner, so "
     "let's pick the option with better parking."),
    ("restaurant-decision",
     "New rule: whoever types a restaurant name next pays for "
     "everyone. The silence is already delicious."),
    ("screenshot-light",
     "Somewhere there's a screenshot of us all saying 'sounds good' "
     "to this exact plan. History has spoken."),
]

# Feature vocabularies, drawn from the research notes above.
OFFICIAL = {"ruling", "chair", "committee", "verdict", "appeals", "motion",
            "adjourn", "unanimously", "exhibit", "case", "admin"}
# A decisive frame can also be a recognised reset: an elder entering the
# chat, the long-muted member resurfacing, a new house rule.
RESET = {"mom", "grandma", "muted", "unmuted", "rule", "entered"}
RELATABLE = {"messages", "message", "decisions", "admin", "chat", "thread",
             "muted", "unmuted", "typing", "screenshots", "screenshot",
             "mom", "grandma", "dad", "pizza", "restaurant", "restaurants",
             "group", "silence", "dinner", "holiday", "votes", "minutes",
             "topic", "name"}
INCONGRUITY = {"coin", "snacks", "admin", "exhibit", "delicious",
               "parking", "proud", "bed", "car", "smile"}
WARMTH = {"snacks", "proud", "smile", "delicious", "pizza", "dinner",
          "grandma", "mom"}
FILLER = {"just", "actually", "really", "very", "basically", "literally",
          "somewhere", "mostly"}
INSULTS = {"stupid", "idiot", "dumb", "shut", "hate", "loser", "pathetic"}


def words_of(line):
    return re.findall(r"[A-Za-z0-9']+", line)


def breakdown(line):
    """Per-criterion score parts, or None if the line breaks the gate.

    Each feature family is capped so no single device can carry a line:
    the judge rewards a reply that is decisive AND funny AND relatable
    at once, so the scorer pays for stacking different devices, with
    diminishing returns inside each family.
    """
    words = words_of(line)
    lower = [w.lower() for w in words]
    n = len(words)
    if n == 0 or n > MAX_WORDS or len(line) > MAX_CHARS:
        return None  # hard gate: brief + output limit
    uniq = set(lower)
    parts = {}
    # Capable of ending it: a decisive frame (ruling/verdict) or a
    # reset everyone recognises (mom/grandma entering, the mute reveal).
    parts["decisive_frame"] = (2.2 * min(3, len(uniq & OFFICIAL))
                               + 1.6 * min(2, len(uniq & RESET)))
    # Funnier: incongruity markers + a specific number (lived detail).
    parts["incongruity"] = 2.5 * min(3, len(uniq & INCONGRUITY))
    parts["specific_number"] = 4.0 if any(w.isdigit() for w in words) else 0.0
    # Relatable: shared group-chat furniture.
    parts["relatable"] = 1.5 * min(4, len(uniq & RELATABLE))
    # Warmth, not judgment (Norrick & Spitz): reward, and punish insults.
    parts["warmth"] = 1.5 * min(2, len(uniq & WARMTH))
    parts["insults"] = -8.0 * len(uniq & INSULTS)
    # Punchy: zero filler, and a short final clause (punchline last).
    # Take the last non-empty clause so trailing punctuation cannot
    # masquerade as a zero-word punchline.
    parts["filler"] = -1.0 * sum(1 for w in lower if w in FILLER)
    clauses = [c for c in re.split(r"[.;:—?!]", line) if words_of(c)]
    tail_words = len(words_of(clauses[-1])) if clauses else 0
    if 1 <= tail_words <= 4:
        parts["punchline_last"] = 5.0
    elif 5 <= tail_words <= 7:
        parts["punchline_last"] = 2.0
    else:
        parts["punchline_last"] = 0.0
    # Brevity within the cap: every word past the sweet spot costs a
    # little; very short lines lack the setup the twist needs.
    parts["length"] = 0.0
    if n > 18:
        parts["length"] -= 0.4 * (n - 18)
    if n < 9:
        parts["length"] -= 0.8 * (9 - n)
    return parts


def score(line):
    """Deterministic score on the judge's criteria; higher is better."""
    parts = breakdown(line)
    return None if parts is None else sum(parts.values())


def ranked():
    scored = [(score(line), lane, line) for lane, line in CANDIDATES]
    scored = [t for t in scored if t[0] is not None]
    # Deterministic: score desc, then shorter line, then pool order.
    order = {line: i for i, (_, line) in enumerate(CANDIDATES)}
    scored.sort(key=lambda t: (-t[0], len(t[2]), order[t[2]]))
    return scored


def selftest():
    """Gate + determinism checks; returns 0 only if everything holds."""
    failures = []
    if len(CANDIDATES) < 12:
        failures.append(f"pool too small: {len(CANDIDATES)}")
    for lane, line in CANDIDATES:
        if not 1 <= len(line) <= MAX_CHARS:
            failures.append(f"[{lane}] chars {len(line)}: {line}")
        if not 1 <= len(words_of(line)) <= MAX_WORDS:
            failures.append(f"[{lane}] words {len(words_of(line))}: {line}")
        line.encode("utf-8")  # gate requires UTF-8 text
    first, second = ranked(), ranked()
    if first != second:
        failures.append("ranking is not deterministic")
    if not first:
        failures.append("no candidate passes the gate")
    else:
        _, _, winner = first[0]
        if len(words_of(winner)) > MAX_WORDS or len(winner) > MAX_CHARS:
            failures.append("winner breaks the gate")
        if len(first) > 1 and first[0][0] <= first[1][0]:
            failures.append("winner does not strictly lead the pool")
    for failure in failures:
        print(f"FAIL: {failure}", file=sys.stderr)
    if failures:
        return 1
    print(f"selftest ok: {len(CANDIDATES)} candidates, all within "
          f"{MAX_WORDS} words / {MAX_CHARS} chars, ranking deterministic")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Print the one reply that ends any group-chat argument.")
    ap.add_argument("--explain", action="store_true",
                    help="show the winner's score, counts and margin")
    ap.add_argument("--candidates", action="store_true",
                    help="list every candidate with its score")
    ap.add_argument("--selftest", action="store_true",
                    help="verify gate limits and deterministic ranking")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    table = ranked()
    if not table:
        print("no candidate passes the gate", file=sys.stderr)
        return 1
    best_score, best_lane, winner = table[0]

    if args.candidates:
        for s, lane, line in table:
            print(f"{s:6.1f}  [{lane}]  {line}")
        return 0

    print(winner)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    if args.explain:
        runner = table[1] if len(table) > 1 else None
        print(f"lane: {best_lane}")
        print(f"words: {len(words_of(winner))} (max {MAX_WORDS})")
        print(f"chars: {len(winner)} (max {MAX_CHARS})")
        print(f"score: {best_score:.1f}")
        for name, value in breakdown(winner).items():
            print(f"  {name}: {value:+.1f}")
        if runner:
            print(f"runner-up: {runner[0]:.1f} [{runner[1]}] {runner[2]}")
            print(f"margin: {best_score - runner[0]:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
