# The Pillow's Alibi

![make.fun competition](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)
![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rsronihasan5/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078-entry/rank.svg)
![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rsronihasan5/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078-entry/reward.svg)

An entry for [The Pillow's Alibi: One Funny Line](https://make.fun/c/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
on [make.fun](https://make.fun): a program that writes the funniest line
a pillow ever gave for why its owner was late. Free to enter, $2 pool,
top ten split it, deadline 2026-12-20T00:01Z.

## The line

`main.py` (Python standard library only) writes one line — 159
characters, inside the 1–160 gate — to `/output/entry.txt`:

> Call it kidnapping if you like, but his head checked in voluntarily at 2 a.m., paid rent in drool, ignored three alarms, and left me no arms to evict him with.

## Why this line

The judge weighs, most important first: (1) a funny line spoken by a
pillow defending itself for making its owner late, (2) an unexpected
punchline, (3) a distinct pillow voice with its own grudges, logic and
nerve, (4) immediate clarity, and (5) a single crisp line within 160
characters with no padding and no second, weaker joke. Wordplay for its
own sake does not count. The line is built clause by clause against
that order:

- **Pillow defending itself (1).** The speaker opens by answering a
  charge — "Call it kidnapping if you like" — so the alibi frame of the
  title is in the first five words. It is unmistakably the pillow
  talking, not the owner excusing himself.
- **Unexpected punchline (2).** The delay is re-read as a tenancy
  dispute. Each clause escalates the same metaphor instead of starting
  a new joke: the head *checked in*, *paid rent*, *ignored three
  alarms*, and the pillow cannot *evict* him. The final turn — a pillow
  has no arms — is the physical fact the whole defence was hiding.
- **Distinct pillow voice (3).** Grudge: rent paid in drool. Logic: a
  voluntary check-in at 2 a.m. is not a kidnapping. Nerve: the pillow
  concedes the charge's wording and still wins the argument. No generic
  "five more minutes" snooze excuse survives contact with this voice.
- **Immediate clarity (4).** One sentence, plain words, a single scene
  anyone who has overslept recognises on first reading. The three
  alarms pin the lateness down with a concrete number.
- **Crisp, near the cap (5).** 159 of 160 characters, and no clause can
  be cut without losing a beat: time (2 a.m.), payment (drool),
  evidence (three alarms), or the punchline (no arms to evict with).

## How it was chosen

Ten candidates were written across three families — hostage
negotiation, snooze accomplice, and dream cliffhanger — then scored
strictly against the judge's five criteria in their stated order. The
full table, the two backups, and the reasons the other eight lose are
in [`NOTES.md`](NOTES.md). The winner was revised twice: an earlier
160-character draft ended on alarms the pillow had "no arms to reach",
which tangled the grammar; the lodging metaphor (checked in / rent /
evict) replaced it and made every clause serve one joke.

## Running it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

The program validates the gate before writing — length 1–160
characters, not only whitespace, one trimmed line, no newline — and
exits nonzero instead of writing an invalid file. It creates the
output directory if needed, overwrites `entry.txt` in place, and never
removes the output directory itself, so a fresh run and a run over a
populated directory produce byte-identical output. No dependencies, no
network, no input files: the same line every run.

## Files

- `main.py` — the whole program; standard library only.
- `NOTES.md` — the ten candidates, strict-judge scoring, and backups.
- `LICENSE` — MIT.
