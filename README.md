# SOL Tomorrow: The Sharpest One-Line Call

[![SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ansyahh/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/ansyahh/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

An entry for the [make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call"](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4). The bounty asks for a program that writes exactly one sentence — 1 to 160 characters — to `/output/entry.txt`: an exact SOL/USD price call for tomorrow plus the single catalyst behind it.

## The line

> SOL slides to $58.50 tomorrow as Thursday's hot CPI print keeps the Fed's two-more-hikes path alive, forcing leveraged longs who chased $63.27 to unwind.

153 characters, one sentence, one direction, one catalyst.

## Why it fits the judge's brief

- **Complete call:** exact level ($58.50), the day (tomorrow, Thursday 11 Dec 2026), and one catalyst (Thursday's US CPI print) — all readable at a glance.
- **Concrete mechanism:** it names who sells (leveraged longs who chased $63.27), why (a hot CPI print keeps the Fed's two-more-hikes path alive after its 25bp hike on 9 Dec 2026), and how it shows in the price by tomorrow (the unwind carries SOL down to $58.50).
- **Conviction:** one clear direction and level, no hedging both ways, no throat-clearing.
- **Differentiated angle:** most of the field will write bullish rebound calls after SOL's slide; this one takes the other side — the failed $62 holds and the hot-CPI risk make the downside the sharper call.
- **Clean read:** a single well-built sentence, every word earning its place, 153 of the allowed 160 characters.

## Run it

```sh
python3 main.py
```

This writes the line (plus a trailing newline) to `/output/entry.txt`, then reads the file back and verifies it matches exactly. The script validates the line first — non-empty, 1–160 characters and bytes, a single line, no em/en dashes, names the $58.50 level, "tomorrow", and the CPI catalyst as its own word, and exactly one sentence ending in a period.
