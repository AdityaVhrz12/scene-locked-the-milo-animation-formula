# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/AdityaVhrz12/scene-locked-the-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/AdityaVhrz12/scene-locked-the-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A self-contained Python program (`main.py`) that writes a 998-character, studio-ready AI animation production formula for *Milo the Orange Cat and the Rain Lantern* to `/output/entry.txt`.

## What It Does

Running `main.py` deterministically assembles, validates, and writes `/output/entry.txt` (UTF-8, strictly within the 1 to 1000 character gate, with world-readable `0644` permissions). The formula covers:

- **Character and Prop Lock (`MILO`)**: A verbatim character and brass lantern specification (proportions, markings, attire, and matte 3D fur) designed to be pasted unchanged into every shot.
- **Visual Lock (`LOOK`)**: Fixed cat-eye camera height (`0.3m`), `35/50mm f/2` lenses, left-to-right screen axis, `5600K` indigo rain against `2700K` amber practical lighting, wet cobbles, and `Kodak 2383` colour language.
- **Prompt Template (`PROMPT`)**: Reusable keyframe (`Img`/`Key`) and image-to-video (`I2V`) templates with fixed seed, stylize, character reference (`--cref`/`--cw`), style reference (`--sref`/`--sw`), and negative constraints.
- **Tool Chain and Workflow (`FLOW`)**: Four-step pipeline across Midjourney v6.1, Kling 1.6 Pro (`1080p`, `24fps`, `5s`, `CFG 0.5`, end-to-next frame chaining), and DaVinci Resolve 19 (`0.5s` J/L-cuts, `-14 LUFS`).
- **Sound Lock (`SOUND`)**: Single-pass 20-second unbroken stems across Suno v4 (`Dm`, `72 BPM` piano and cello), ElevenLabs SFX (constant `-20 dB` rain plus `220 Hz` lantern hum rising from `-28` to `-16 dB`), and ElevenLabs v2 narration with locked `voice_id`, stability/similarity settings, hushed pacing, and `-4 dB` ducking.
- **Scene-by-Scene Application (`S1` to `S4`)**: Concrete beat, camera, lighting, and audio cues from the rainy street to the lantern's glow.

## How to Run

Requires Python 3.12+ (runs on Python 3.13 in the grading sandbox; standard library only, no dependencies).

Write the entry to the default grader path `/output/entry.txt`:

```bash
python3 main.py
```

Write to a custom local path for inspection:

```bash
python3 main.py --out ./entry.txt
```

Inspect character/byte counts and per-line lengths without writing a file:

```bash
python3 main.py --stats
```
