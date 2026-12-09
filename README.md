# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/AdityaVhrz12/scene-locked-the-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/AdityaVhrz12/scene-locked-the-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A self-contained Python program (`main.py`) that writes a 1000-character, production-ready AI animation formula for *Milo the Orange Cat and the Rain Lantern* to `/output/entry.txt`.

## What It Does

Running `main.py` deterministically assembles, validates, and writes `/output/entry.txt` (pure ASCII UTF-8, strictly within the 1 to 1000 character gate, with world-readable `0644` permissions). The formula locks character, sound, workflow, and visual continuity across all four scenes:

- **Character and Prop Lock (`MILO`)**: Exact verbatim specification for Milo (`25cm` orange tabby cat, `1:2.2` head-to-body proportion, short legs, ringed tail, notched left ear, white bib and paws, amber eyes, teal scarf, matte 3D fur) and the scale-locked `12cm` brass rain lantern.
- **Visual Lock (`LOOK`)**: Fixed `.3m` cat-eye camera height, `35/50mm f/2` lenses, left-to-right screen axis, `5600K` indigo rain against `2700K` amber practical light, wet cobbles, and `Kodak 2383` colour language.
- **Prompt Template (`PROMPT`)**: Reusable keyframe (`Key`) and image-to-video (`I2V`) prompt formulas locking Midjourney flags (`--ar 16:9`, `--seed 42`, `--s 100`, `--cref <M> --cw 100`, `--sref <L> --sw 85`, `--no extra paws`) and negative motion constraints (`neg:morph`).
- **Tool Chain and Workflow (`FLOW`)**: Four-step pipeline across Midjourney v6.1 (`3-view <M>`, `<L>`, keyframes `K0-K4`), Kling 1.6 Pro (`1080p`, `24fps`, `5s`, `CFG .5`, `Start+End` chaining `prev->Kn`, muted native audio, drift reroll check), and DaVinci Resolve 19 (`.5s` J/L-cuts, `-14 LUFS`).
- **Sound Lock (`SOUND`)**: Single-pass 20-second stems across Suno v4 (`Dm`, `72 BPM` piano and cello at `-18 dB`), ElevenLabs SFX (steady `-20 dB` rain bed plus harmonically tuned `220 Hz` A3 lantern hum), and ElevenLabs v2 narration (`1` warm voice ID, `stab .7`, `sim .85`, `110 wpm`, `-4 dB` ducking).
- **Scene-by-Scene Application (`S1` to `S4`)**: Concrete action, lens/camera move, lighting progression (`5600K` -> `2700K` -> `amber rim` -> `gold bokeh`), lantern hum curve (`-28` -> `-22` -> `-18` -> `-16 dB`), music cues, and voice direction from the first rainy street to the lantern's glow.

## How to Run

Requires Python 3.12+ (runs on Python 3.13 in the grading sandbox; standard library only, no external dependencies).

Write the entry to the default grader path `/output/entry.txt`:

```bash
python3 main.py
```

Write to a custom local path for inspection:

```bash
python3 main.py --out ./entry.txt
```

Validate and inspect character/byte counts and per-line lengths without writing a file:

```bash
python3 main.py --stats
```
