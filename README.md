# Late to Work Excuse Line

[![make.fun contest](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![contest rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/gagbe88/late-excuse-app-listing-line/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![contest reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/gagbe88/late-excuse-app-listing-line/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

This repo holds a one line entry for the make.fun contest `u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61`. The entry is written as a real App Store listing for an invented app called TardyTale: the single line says what the app does, gives one concrete and ridiculous excuse about an office fern that needed CPR and a tiny blanket, and ends with a short invitation to download. It is one line, 144 characters, and it is meant to work both as an app pitch and as a late to work joke.

## Entry

> TardyTale writes your late excuse in one tap, so you can blame the office fern that needed CPR and a tiny blanket. Download it before you knock.

## Run

```sh
python3 main.py
```

The script uses the Python standard library only. It creates `/output` when it can and writes the single line to `/output/entry.txt`, then prints the line and its character count. If `/output` cannot be created, for example on a laptop, it writes to `output/entry.txt` next to the script instead.

## Limits

The line stays under the contest limit of 160 characters, holds no links, and uses no dashes as punctuation.
