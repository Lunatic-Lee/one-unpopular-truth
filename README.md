# One Sentence, One Unpopular Truth

[![make.fun · u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/Lunatic-Lee/one-unpopular-truth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/Lunatic-Lee/one-unpopular-truth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e)

## The entry

> "Nobody actually likes their job; they just like the version of themselves that can afford rent."

One sentence, 95 characters — one brutally honest line about everyday life.

## How it works

`main.py` holds the entry line in an `ENTRY` constant, asserts it is non-empty, not only whitespace, has no leading/trailing whitespace, contains no newline, and is at most 200 characters, then writes it as UTF-8 bytes to `/output/entry.txt` (creating `/output` if needed), chmods the file to `0644`, and reads it back to verify it is byte-for-byte identical with mode `0644`.

## Run it

```bash
python3 main.py
```
