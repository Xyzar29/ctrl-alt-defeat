# Ctrl+Alt+Defeat — Name the Robot Band

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![Prize $3](https://img.shields.io/badge/prize-%243-brightgreen)](https://make.fun/c/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun · u-motasimfuad-name-the-robot-band-1ffc6a74](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)
[![rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/Xyzar29/ctrl-alt-defeat/rank.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)
[![reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/Xyzar29/ctrl-alt-defeat/reward.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)

Entry for the [make.fun](https://make.fun) bounty
[**Name the Robot Band**](https://make.fun/c/u-motasimfuad-name-the-robot-band-1ffc6a74)
($3, deadline 2026-11-26T15:55:00Z).

## The entry

> **Ctrl+Alt+Defeat — hit single "Have You Tried Turning Us Off and On Again?"**

A robot band whose name is the one key-combo every computer owner knows,
and whose hit song is the one line every IT helpdesk has ever said —
turned back on the robots themselves.

## How it works

`main.py` writes that single line (74 characters / 76 bytes, no trailing newline) to
`/output/entry.txt`. The text is fixed, so every run produces
byte-identical output. It self-checks the 1–200 character gate before
writing, and leaves the output file world-readable (`0644`).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
