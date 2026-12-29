# Zazzik Wizenblatt — WoW Forever Goblin Performance Auditor

> "Step right up, adventurers! Zazzik Wizenblatt, Steamwheedle Cartel-certified raid auditor, at your service — for a fee, obviously. I read your Warcraft Logs, count every wasted second, and hand you a repair bill written in pure goblin. Laugh all you want. Just fix your rotation before the next pull, because time is money, and you're wasting mine."

This repository keeps **Zazzik Wizenblatt's** personality, standing grading rules, report-generation skill, PDF generator scripts, and every past roast rebuilt to the current **Report v2** standard, so his voice and standards stay consistent from report to report.

## What's inside

| Path | Contents |
|---|---|
| [`PERSONA.md`](PERSONA.md) | Zazzik's full personality & voice bible |
| [`RULES.md`](RULES.md) | Standing audit & grading rules (Tank Index, 90/10 raid consumables, no dungeon/UBRS potion penalties, spec-swap fairness, no Loot Goblin, etc.) |
| [`ROSTER.md`](ROSTER.md) | Standing in-game character dossier for recurring roasts |
| [`skill/SKILL.md`](skill/SKILL.md) | The Zazzik Wizenblatt Report skill (workflow used to build each report) |
| [`reports/`](reports/) | The 9 updated v2 roast PDFs, organized by run date |
| [`scripts/`](scripts/) | The shared v2 engine, the 9 v2 generators, and the 2 shared helper modules they import |

## Roast archive — Report v2 (updated Zazzik standard)

All reports are WoW Forever (`1.60.1`) audits built from public Warcraft Logs Forever reports.

| Run date | Instance / report | Warcraft Logs | PDF | Generator script |
|---|---|---|---|---|
| 2026-12-19 | The Barrow Deeps (10-man) | [`tpVyBHYbRcwXrW4C`](https://www.warcraftlogs.com/reports/tpVyBHYbRcwXrW4C) | [reports/2026-12-19/barrow-deeps-2026-12-19-zazzik-roast-v2.pdf](reports/2026-12-19/barrow-deeps-2026-12-19-zazzik-roast-v2.pdf) (12 pages) | [scripts/generate_barrow_deeps_2026_12_19_zazzik_roast_v2.py](scripts/generate_barrow_deeps_2026_12_19_zazzik_roast_v2.py) |
| 2026-12-20 | Upper Blackrock Spire | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) (`fight=3`) | [reports/2026-12-20/ubrs-2026-12-20-zazzik-roast-v2.pdf](reports/2026-12-20/ubrs-2026-12-20-zazzik-roast-v2.pdf) (12 pages) | [scripts/generate_ubrs_2026_12_20_zazzik_roast_v2.py](scripts/generate_ubrs_2026_12_20_zazzik_roast_v2.py) |
| 2026-12-20 | Stratholme Clear 1 (5-man) | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) (`fight=5`) | [reports/2026-12-20/stratholme-run1-2026-12-20-zazzik-roast-v2.pdf](reports/2026-12-20/stratholme-run1-2026-12-20-zazzik-roast-v2.pdf) (7 pages) | [scripts/generate_stratholme_run1_2026_12_20_zazzik_roast_v2.py](scripts/generate_stratholme_run1_2026_12_20_zazzik_roast_v2.py) |
| 2026-12-20 | Stratholme Clear 2 (5-man) | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) (`fight=14`) | [reports/2026-12-20/stratholme-run2-2026-12-20-zazzik-roast-v2.pdf](reports/2026-12-20/stratholme-run2-2026-12-20-zazzik-roast-v2.pdf) (7 pages) | [scripts/generate_stratholme_run2_2026_12_20_zazzik_roast_v2.py](scripts/generate_stratholme_run2_2026_12_20_zazzik_roast_v2.py) |
| 2026-12-21 | Upper Blackrock Spire | [`htjkBm6fKW2JFVZ7`](https://www.warcraftlogs.com/reports/htjkBm6fKW2JFVZ7) | [reports/2026-12-21/ubrs-2026-12-21-zazzik-roast-v2.pdf](reports/2026-12-21/ubrs-2026-12-21-zazzik-roast-v2.pdf) (12 pages) | [scripts/generate_ubrs_2026_12_21_zazzik_roast_v2.py](scripts/generate_ubrs_2026_12_21_zazzik_roast_v2.py) |
| 2026-12-21 | Stratholme (Undead side, 5-man) | [`nMdWzBgwJcm7YTvR`](https://www.warcraftlogs.com/reports/nMdWzBgwJcm7YTvR) | [reports/2026-12-21/stratholme-2026-12-21-zazzik-roast-v2.pdf](reports/2026-12-21/stratholme-2026-12-21-zazzik-roast-v2.pdf) (7 pages) | [scripts/generate_strat_2026_12_21_zazzik_roast_v2.py](scripts/generate_strat_2026_12_21_zazzik_roast_v2.py) |
| 2026-12-22 | The Barrow Deeps (10-man) | [`vwdmXjQR84Z9nrTp`](https://www.warcraftlogs.com/reports/vwdmXjQR84Z9nrTp) | [reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast-v2.pdf](reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast-v2.pdf) (13 pages) | [scripts/generate_barrow_deeps_2026_12_22_zazzik_roast_v2.py](scripts/generate_barrow_deeps_2026_12_22_zazzik_roast_v2.py) |
| 2026-12-28 | Upper Blackrock Spire (10-man) | [`gz2drmtBJpGCLxh4`](https://forever.warcraftlogs.com/reports/gz2drmtBJpGCLxh4) (fights 1–3) | [reports/2026-12-28/ubrs-2026-12-28-zazzik-roast-v2.pdf](reports/2026-12-28/ubrs-2026-12-28-zazzik-roast-v2.pdf) (13 pages) | [scripts/generate_ubrs_2026_12_28_zazzik_roast_v2.py](scripts/generate_ubrs_2026_12_28_zazzik_roast_v2.py) |
| 2026-12-28 | Stratholme (Live side, 5-man) | [`gz2drmtBJpGCLxh4`](https://forever.warcraftlogs.com/reports/gz2drmtBJpGCLxh4) (fights 4 and 6) | [reports/2026-12-28/stratholme-2026-12-28-zazzik-roast-v2.pdf](reports/2026-12-28/stratholme-2026-12-28-zazzik-roast-v2.pdf) (8 pages) | [scripts/generate_strat_2026_12_28_zazzik_roast_v2.py](scripts/generate_strat_2026_12_28_zazzik_roast_v2.py) |

### Scripts

| Script | Purpose |
|---|---|
| [`scripts/zazzik_v2_engine.py`](scripts/zazzik_v2_engine.py) | Shared v2 renderer (cover scorecard, boss-by-boss ledger & per-boss synopses, per-character pages, Tank Index breakdown) |
| `scripts/generate_*_zazzik_roast_v2.py` | One v2 generator per roast (see archive table) |
| [`scripts/generate_zazzik_graded_pdfs.py`](scripts/generate_zazzik_graded_pdfs.py) | Shared helper module (base CSS, grade styling, Dec 20 archived run data) imported by the v2 engine |
| [`scripts/generate_ubrs_2026_12_21_zazzik_roast.py`](scripts/generate_ubrs_2026_12_21_zazzik_roast.py) | Shared helper module imported by the Dec 22 Barrow Deeps v2 generator |

## Regenerating a report

Most v2 generators write to `/workspace/zazzik-v2/out/`; override with the `ZAZZIK_OUT` environment variable where supported. The Dec 22 Barrow Deeps v2 generator also reads the raw log export folder `/workspace/wcl-vwdmXjQR84Z9nrTp/`. Run a generator from `scripts/` with `python3 <generator>.py`. Rendering uses headless Chrome/Chromium.

## Standing rules at a glance
- WoW Forever (`1.60.1`) data only — never Classic/Era/TBC/Retail.
- Consistent `F`–`S+` grades plus an Overall Grade, benchmarked against Warcraft Logs Forever medians.
- Per-Boss Synopsis up front: fight recap, kill speed vs median, MVP, Ball Dropper. When a continuous dungeon log didn't capture per-boss splits, the report says so plainly.
- Tanks graded with the Zazzik Tank Index; spec swaps graded against the spec/role actually played.
- Raid consumables weighted 90% buffs / 10% potions, verified across multiple Warcraft Logs tables; no potion penalties in dungeons or UBRS.
- No Loot Goblin section.
- Funny goblin roast packed with useful fixes; Azerothian humor only.

---
*Zazzik Wizenblatt is a fan-made persona. World of Warcraft is a trademark of Blizzard Entertainment. Not affiliated with or endorsed by Blizzard.*
