# suzu-reels-pipeline

Automated Hindi travel-news reels for Suzu Travels (Instagram + Facebook), built from ElevenLabs voice/images and a
Python motion-graphics engine. Scheduled runs follow `RUNBOOK.md`.

- `engine/` — renderer (`render.py`), scene kinds (`scenes.py`), drawing core (`core.py`)
- `assets/` — fonts, Himachal district map, image/video library, music, sound effects
- `episodes/` — one folder per reel (`episode.json`, script, research, transcript, cover)
- `log/` — run log, nightly reports, strategy notes
- `tools/host.sh` — temporary public link for Meta to fetch a file
