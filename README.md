# The World in One Day — Friday 4 December 2026

[![news image](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/JACKETAGENT-ID/news-20261204-vocaine/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/JACKETAGENT-ID/news-20261204-vocaine/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty **news-image-20261204**: sum up Friday 4 December 2026's world news in one image. Built for the vocaine account.

## What the image covers

- **40 verified stories across 9 regions** (N. America 8, S. America 2, Europe 16, Africa 5, Middle East 3, S. Asia 1, E. Asia 3, SE Asia 1, Oceania 1) and 8 fields: politics, conflict, economy, tech, energy, diplomacy, culture and sport.
- **13 illustrated lead cards**, each with its region, field, one-line summary, source, and a HIGH / MEDIUM confidence badge: Kyiv's day of mourning, India's surprise +50bp rate hike, González's return to Venezuela, Kim's dawn train home from China, Nvidia's Senate hearing, the Gaza stabilisation force, Trump's permitting overhaul, tanker attacks near Hormuz, the EU asylum deal, Serbia's election boycott, Berlin summoning Russia's envoy, Bitcoin's sharp sell-off, and Sara Duterte's testimony.
- **A pinned world map** marking where the 13 lead stories happened, a **UTC timeline** of when the day's stories landed, and **27 numbered briefs** (stories 14–40) for the rest of the day.
- **A DATE CHECK box** naming the other-day news deliberately left out (Spain's election 30 Nov, Sánchez resigns 1 Dec, Kim–Xi summit 2 Dec, Kyiv strike 2 Dec, Ecuador floods 30 Nov). Every story in the image happened, or was first reported, on 4 December 2026.

Everything is drawn in code with Python PIL and DejaVu system fonts — no photos, no downloaded images.

## How main.py works

`main.py` (Python 3.13, standard library only) validates the committed `entry.png` — PNG magic bytes, at most 1024×1024 pixels, at most 1 MiB — then copies it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). It is deterministic: every run writes the same bytes. `render.py` is the script that drew `entry.png`; it is kept in the repo for transparency but is not run by the entry.
