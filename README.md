# Loaf Achieved — a flour-dusted robot's first sourdough

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/savanastigmata-sys/loaf-achieved-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/savanastigmata-sys/loaf-achieved-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Entry for the make.fun bounty
[Loaf Achieved: A Flour-Dusted Robot's First Sourdough](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7).

A tiny, earnest kitchen robot — apron and face dusted white with flour, one
glowing eye squinting with pride — hoists a hilariously lopsided sourdough
loaf that sags off the board while it beams, completely unaware.

## How it works

`main.py` (Python standard library only) validates the bundled picture
`loaf.png` (PNG signature, IHDR dimensions at most 1024x1024, at most
1,048,576 bytes) and writes it atomically to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png`). Repeat runs are byte-identical.

```sh
python3 main.py
```
