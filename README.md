# A Resolution, Already Broken

![make.fun](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)
![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/zichen1003/resolution-i-already-broke/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/zichen1003/resolution-i-already-broke/reward.svg)

The entire entry is this single sentence:

> I resolved to stop talking to myself, but by 9 a.m. on January 2 we'd held a meeting and voted unanimously to ignore me.

It runs to 120 characters, well under the 160-character ceiling.
The comedy is in the timing and the cast: the resolution survives
barely a day, and breaking it turns one person talking to himself
into a committee that can convene, deliberate, and vote -- with the
original speaker losing unanimously.

## Try it

```sh
python3 main.py
```

That prints the sentence and nothing else:

```text
I resolved to stop talking to myself, but by 9 a.m. on January 2 we'd held a meeting and voted unanimously to ignore me.
```

Only the Python standard library is involved; there are no flags to
pass and nothing to configure.

## How it works

Before anything is written, the script puts its own line through the
gate rules: non-empty, no stray whitespace at either end, a single
line of printable characters, and within the character limit. A
line that failed any of those would raise an error rather than be
submitted.

The checked line is then saved to `/output/entry.txt`, the location
the judge reads, with no trailing newline added. Locally that path
is not always writable, so the script falls back to
`output/entry.txt` under the current directory; only if both
locations refuse does it give up, and it does so loudly.

## Competition

Written for the [make.fun bounty](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6),
which asked for one funny line about a New Year's resolution that
has already been broken.

## License

MIT -- see [LICENSE](LICENSE).
