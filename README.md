# Text From Dad

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/kampungamanah/text-from-dad-b30/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/kampungamanah/text-from-dad-b30/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)


Entry for the make.fun bounty [Text From Dad](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175):
one short line, at most 160 characters — the reply a dad sends back to a
message from his kid.

## The line

> K. Tell Mom I had 2 cookies. The other 4 were quality control. -Dad

- Length: 67 characters (cap is 160; benchmark target was 75 or fewer)
- Concrete specifics: 4 — Mom, cookies, and the exact counts 2 and 4
- Contrast turn: the final clause reframes the other 4 cookies as
  "quality control"
- Dad voice: the terse "K." opener, recruiting the kid into the cover
  story, and the "-Dad" sign-off

## How it works

`main.py` drafts 11 candidate dad texts and scores each one in-program on
concrete specifics (named objects plus exact numbers), contrast markers
(weighted double when they land in the final clause), dad-voice tells
(terse openers, sign-offs, unsolicited instructions), and economy of
length. The highest scorer is validated against the brief (single line,
1–160 characters, at least 3 specifics) and written deterministically to
`/output/entry.txt`.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
