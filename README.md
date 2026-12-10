# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![GitHub](https://img.shields.io/github/last-commit/freehrdians-commits/3am-refactor-commit-message)](https://github.com/freehrdians-commits/3am-refactor-commit-message)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/freehrdians-commits/3am-refactor-commit-message/blob/main/LICENSE)

Entry for the [make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line"](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15).

## What it does

`main.py` (Python 3.13, standard library only) writes one funny commit
message — a single sentence in the voice of an AI agent after a 3 a.m.
refactor nobody asked for — to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, or `/output` by default).

## The line

> Refactored the error messages at 3 a.m. because nobody asked, rewrote them all as encouragement, and now the app fails with the warmth of a supportive friend.

## Run it

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py  # writes /tmp/out/entry.txt
```
