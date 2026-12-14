# Wellness Intervention at the Door

[![make.fun bounty](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/berkahmuse/makefun-0711a-zesty-bm/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/berkahmuse/makefun-0711a-zesty-bm/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A tiny deterministic program that writes one single-sentence excuse for
being late: a smart lock so devoted to its owner's wellbeing that it
stages an intervention and keeps the door shut.

Entry for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).

## Run

```sh
python3 main.py
```

Writes the excuse, followed by a newline, to `/output/entry.txt`
(falling back to `./entry.txt` when `/output` is not writable).
Standard library only, no network, same output on every run.
