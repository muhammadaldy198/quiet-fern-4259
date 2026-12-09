# quiet-fern-4259

[![make.fun · The Funniest Thing Your Phone Would Say](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/muhammadaldy198/quiet-fern-4259/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/muhammadaldy198/quiet-fern-4259/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

A deterministic program that writes one line — what your phone would say if it could talk — to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Test

```sh
pytest test_main.py -v
```

Asserts the gate (UTF-8, one line, 1-200 chars, not whitespace-only), determinism, phone voice, and difference from r4/Mira/Bimo/parked texts. Generation, cull and duel vs r4 + latest counts-r5 texts are in `evidence.md`.

## Final line

`My owner Andra left a "we need to talk" text to his brother unsent for 214 days. I got tired of watching it age, so I sent it at lunch. His brother replied: "Finally."`

Cutting register, deadpan delivery: the phone stops witnessing the owner's cowardice and ends it; the brother's one-word reply is the verdict. Pivot word last, nothing after it.


One clear idea: the phone ends the cowardice its owner kept drafting.
