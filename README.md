# The Fridge Texts at 3AM

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/competitions/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/israeladewumi/fridge-texts-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/israeladewumi/fridge-texts-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

A make.fun entry: one line, the text a fridge would send its owner
at 3am — dry, slightly needy, and oddly observant about what goes
on in the kitchen after midnight.

> It's 3am. u up? The cheese and I agreed to pretend this is your
> first visit tonight.

## Why this line

- **Unmistakably a 3am text:** the timestamp plus "u up?" puts it in
  text-message register instantly, needy in exactly the way the
  brief asks for.
- **Funny first:** the fridge and the cheese have formed a small
  conspiracy to protect the owner's dignity — the appliance is
  keeping count and choosing mercy.
- **Relatable:** everyone has made the repeat late-night trip and
  acted like it was the first; the cheese is the witness.
- **Fresh angle:** no stock "close the door / I'm cold / stop
  opening me" line — the joke is collusion, not complaint.
- **Tight:** 84 characters, well under the 160 cap, and it never
  explains itself.

Fourteen candidate mechanisms were drafted and scored against the
judge brief (fridge-text-at-3am, funny, relatable, fresh, tight,
plus held-out checks for text voice, no-stock-line and specific
detail); the cheese-conspiracy line won and was then revised to add
the "u up?" text voice while keeping the explicit 3am anchor.

Revision rationale: earlier drafts leaned on the fridge complaining
(cold, light, door left open), which read as appliance gripes rather
than texts. The winning revision flipped the fridge from accuser to
accomplice — it knows exactly how many visits there have been, the
cheese knows too, and both have agreed to lie about it. That mercy
is what makes it needy instead of nagging: the fridge wants the
owner back, so it covers for them. The final pass tightened the
wording to "pretend this is your first visit tonight", because
"first visit" carries the count without ever stating a number, and
"tonight" quietly admits there will be more visits before morning.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing: UTF-8 encodable,
1–160 characters, exactly one line, not only whitespace, no
leading or trailing space, no control or non-printable characters,
and single spaces only, so the line always reads as a plain text
message. It creates `/output` if needed and writes the line with a
trailing newline.

## Bounty

- Competition: https://make.fun/competitions/u-jackxyz72-the-fridge-texts-at-3am-9738c6be
- Gate: `/output/entry.txt`, UTF-8, 1–160 characters, one line.
- Licence: MIT (see `LICENSE`).
