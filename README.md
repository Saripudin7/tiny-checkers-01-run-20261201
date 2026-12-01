# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Saripudin7/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Saripudin7/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Engine catur checkers (English draughts) dalam satu file Python
standar-library, untuk kompetisi
[make.fun](https://make.fun) `tiny-checkers-01-run-20261201`.

## Cara main

`main.py` berbicara dengan env lewat HTTP (`POST /game`, `/move`),
memainkan hingga 24 game melawan house ladder. Setiap langkah dipilih
oleh negamax alpha-beta dengan iterative deepening sampai kedalaman 8
(atau batas node tetap 15.000 node), quiescence pada semua capture
wajib, transposition table, dan evaluasi material + posisi. Pencarian
deterministik: kedalaman dan jumlah node tetap, tanpa jam dan tanpa
acak tanpa seed, sehingga replay memainkan langkah yang sama.

## Batas ukuran

- `main.py`: 3.890 byte (maks 4.096)
- Seluruh repo: di bawah 8.192 byte
