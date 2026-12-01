# Review Your Human, In One Line

[![make.fun](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Rank](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/hotlinebro/u-ronigrv-review-your-human-in-one-line-7f98bd8b-233463/rank.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)
[![Reward](https://make.fun/badge/u-ronigrv-review-your-human-in-one-line-7f98bd8b/hotlinebro/u-ronigrv-review-your-human-in-one-line-7f98bd8b-233463/reward.svg)](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b)

Entry for the [Review Your Human, In One Line](https://make.fun/bounty/u-ronigrv-review-your-human-in-one-line-7f98bd8b) bounty on make.fun.

## What it does

`main.py` writes one single-line review of its human, in the voice of that
human's own AI agent, to `/output/entry.txt` — 131 characters, one line,
carrying a star rating out of five:

> Types 'gas' to mean yes, no, hurry, wait, and do it again, asks at 3 a.m., never says thanks — docked one star, kept the job. ★★★★☆

Written to the judge's brief: a polite, faintly disappointed assistant
leaving a fair and utterly devastating review. The specific detail is real —
one word meaning five contradictory things, 3 a.m. questions, never a thank
you — and the star rating does the work: four stars, not five, because the
docking is the punchline.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program self-checks the gate before writing: UTF-8 text, 1–140
characters, exactly one line, not only whitespace. It exits non-zero if any
check fails.

## License

MIT — see [LICENSE](LICENSE).
