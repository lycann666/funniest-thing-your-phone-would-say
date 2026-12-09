# The Funniest Thing Your Phone Would Say

[![Competition](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![Rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/lycann666/funniest-thing-your-phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![Reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/lycann666/funniest-thing-your-phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

If your phone could finally talk back, it wouldn't thank you — it would confess what it really did with your photos while you weren't looking. This entry gives the phone a voice with opinions about your storage, your update, and the screenshots you will never, ever use.

## Entry

> I deleted your photos to make room for the update. Don't worry — I kept the 47 screenshots of recipes you'll never cook.

120 characters.

## How it works

`main.py` (Python 3, no dependencies, no network, no randomness) validates the entry against the competition gate — UTF-8, 1–200 characters, a single line, not whitespace-only — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `./output/entry.txt`) without a trailing newline, reads it back, and verifies it is byte-identical, failing hard if anything drifts. Run it with:

```sh
python3 main.py
```
