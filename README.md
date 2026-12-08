# Scene-Locked: The Milo Animation Formula

[![make.fun bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/israeladewumi/milo-formula-v3-makefun/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/israeladewumi/milo-formula-v3-makefun/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

This repository holds a 998-character entry for the make.fun
contest named "Scene-Locked: The Milo Animation Formula".
Running the program produces a formula that holds Milo the
Orange Cat, the Rain Lantern, the sound design and the look
steady across six scenes, from the first rainy street to the
dawn walk home.

## What the program does

The script assembles the formula from labelled fragments,
checks that its length stays inside the contest window of 1
to 1000 characters, verifies the five locks (character,
lantern, sound, look and seed/camera), the numbered tool
settings, the sound levels, all six scenes and the numeric
QC gate, and writes it as UTF-8 text to the output file the
scorer reads. There is no randomness, no network access, and
no clock reading, so every run yields the same bytes.

## Why this formula

Every scene reuses the same MILO and LANTERN lock strings
verbatim, so the cat's design cannot drift between shots. A
FluxPro character sheet at seed 4217 anchors 1920x1080
frames at 28 steps and 3.5 guidance, Kling 2.5 animates at
24fps with last-frame chaining across a 6x5s, 30-second
film, and the sound lock keeps one rain take at -18dB under
a 120Hz lantern hum and a soft E-G-B piano motif mixed to
-14LUFS. Frames 1, 60 and 120 are checked against the
sheet; a failing scene first re-pastes its lock, and only
after three repairs does the seed advance.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
