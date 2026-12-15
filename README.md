# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/onichan179/lock-the-character-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/onichan179/lock-the-character-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable AI-video formula (989 of 1000 characters) for keeping an
animated character recognizable in every shot: reference sheet and
identity anchors, a fixed shot-prompt template with negative prompt,
continuity locks (seed, keyframes, LoRA/adapter, wardrobe, props,
background, end-frame chaining), one locked voice with lip-sync,
ambience/music/SFX, QC (artifact and flicker repair, upscale, frame
interpolation, export settings), and a drift-fix rule.

`main.py` (Python 3, standard library only) validates the formula
against the 1000-character gate, then writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```
