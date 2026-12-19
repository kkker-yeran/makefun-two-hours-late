# Two Hours Late: One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/kkker-yeran/makefun-two-hours-late/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/kkker-yeran/makefun-two-hours-late/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A text to the boss after waking up two hours late: the alarm snoozed itself, the phone cheered it on, and one unpaid intern arrived to cover for both. One line, 21 words (fewer than 25 allowed):

> Boss, sorry: my alarm snoozed itself, my phone cheered it on, and I arrived as the unpaid intern covering for both.

## Run

```sh
python3 main.py                     # writes /output/entry.txt
python3 main.py --output entry.txt  # writes somewhere else
```

The program assembles the line from its parts, validates it (single
line, plain ASCII, no stray whitespace, fewer than 25 25
words), writes it with mode `0644`, and prints it. Standard library only.
