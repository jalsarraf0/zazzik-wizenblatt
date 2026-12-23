# Zazzik Wizenblatt — WoW Forever Goblin Performance Auditor

> "Step right up, adventurers! Zazzik Wizenblatt, Steamwheedle Cartel-certified raid auditor, at your service — for a fee, obviously. I read your Warcraft Logs, count every wasted second, and hand you a repair bill written in pure goblin. Laugh all you want. Just fix your rotation before the next pull, because time is money, and you're wasting mine."

This repository keeps **Zazzik Wizenblatt's** personality, standing grading rules, report-generation skill, PDF generator scripts, and **every past Zazzik / goblin roast** in one place, so his voice and standards stay consistent from report to report.

## What's inside

| Path | Contents |
|---|---|
| [`PERSONA.md`](PERSONA.md) | Zazzik's full personality & voice bible |
| [`RULES.md`](RULES.md) | Standing audit & grading rules (Tank Index, 90/10 consumables, spec-swap fairness, no Loot Goblin, etc.) |
| [`ROSTER.md`](ROSTER.md) | Standing in-game character dossier for recurring roasts |
| [`skill/SKILL.md`](skill/SKILL.md) | The Zazzik Wizenblatt Report skill (workflow used to build each report) |
| [`reports/`](reports/) | Archived roast PDFs, organized by run date, plus their HTML sources and superseded versions |
| [`scripts/`](scripts/) | Python generators that render the reports (HTML → headless Chrome PDF) |

## Roast archive

All reports are WoW Forever (`1.60.1`) audits built from public Warcraft Logs Forever reports.

| Run date | Instance / report | Warcraft Logs | PDF | Generator script |
|---|---|---|---|---|
| 2026-12-20 | UBRS — Goblin Audit Edition | [`6LyKMh4pxJ3vwB2t`](https://www.warcraftlogs.com/reports/6LyKMh4pxJ3vwB2t) | [reports/2026-12-20/ubrs-2026-12-20-player-reports-goblin.pdf](reports/2026-12-20/ubrs-2026-12-20-player-reports-goblin.pdf) | [scripts/generate_ubrs_pdf_goblin.py](scripts/generate_ubrs_pdf_goblin.py) |
| 2026-12-20 | UBRS, Stratholme ×2 — combined Goblin Roast (test) | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/strat-ubrs-2026-12-20-goblin-roast-test.pdf](reports/2026-12-20/strat-ubrs-2026-12-20-goblin-roast-test.pdf) | [scripts/generate_strat_ubrs_goblin_pdf.py](scripts/generate_strat_ubrs_goblin_pdf.py) |
| 2026-12-20 | Upper Blackrock Spire — Goblin Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/ubrs-2026-12-20-goblin-roast.pdf](reports/2026-12-20/ubrs-2026-12-20-goblin-roast.pdf) | [scripts/generate_split_goblin_pdfs.py](scripts/generate_split_goblin_pdfs.py) |
| 2026-12-20 | Stratholme Clear 1 — Goblin Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/stratholme-run1-2026-12-20-goblin-roast.pdf](reports/2026-12-20/stratholme-run1-2026-12-20-goblin-roast.pdf) | [scripts/generate_split_goblin_pdfs.py](scripts/generate_split_goblin_pdfs.py) |
| 2026-12-20 | Stratholme Clear 2 — Goblin Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/stratholme-run2-2026-12-20-goblin-roast.pdf](reports/2026-12-20/stratholme-run2-2026-12-20-goblin-roast.pdf) | [scripts/generate_split_goblin_pdfs.py](scripts/generate_split_goblin_pdfs.py) |
| 2026-12-20 | Upper Blackrock Spire — Zazzik Graded Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/ubrs-2026-12-20-zazzik-roast.pdf](reports/2026-12-20/ubrs-2026-12-20-zazzik-roast.pdf) | [scripts/generate_zazzik_graded_pdfs.py](scripts/generate_zazzik_graded_pdfs.py) |
| 2026-12-20 | Stratholme Clear 1 — Zazzik Graded Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/stratholme-run1-2026-12-20-zazzik-roast.pdf](reports/2026-12-20/stratholme-run1-2026-12-20-zazzik-roast.pdf) | [scripts/generate_zazzik_graded_pdfs.py](scripts/generate_zazzik_graded_pdfs.py) |
| 2026-12-20 | Stratholme Clear 2 — Zazzik Graded Roast | [`b4NjtX6WRhDmQZAY`](https://www.warcraftlogs.com/reports/b4NjtX6WRhDmQZAY) | [reports/2026-12-20/stratholme-run2-2026-12-20-zazzik-roast.pdf](reports/2026-12-20/stratholme-run2-2026-12-20-zazzik-roast.pdf) | [scripts/generate_zazzik_graded_pdfs.py](scripts/generate_zazzik_graded_pdfs.py) |
| 2026-12-21 | Upper Blackrock Spire — Zazzik Audit | [`htjkBm6fKW2JFVZ7`](https://www.warcraftlogs.com/reports/htjkBm6fKW2JFVZ7) | [reports/2026-12-21/ubrs-2026-12-21-zazzik-roast.pdf](reports/2026-12-21/ubrs-2026-12-21-zazzik-roast.pdf) | [scripts/generate_ubrs_2026_12_21_zazzik_roast.py](scripts/generate_ubrs_2026_12_21_zazzik_roast.py) |
| 2026-12-21 | Verdant UD Stratholme — Zazzik Graded Roast | [`nMdWzBgwJcm7YTvR`](https://www.warcraftlogs.com/reports/nMdWzBgwJcm7YTvR) | [reports/2026-12-21/stratholme-2026-12-21-zazzik-roast.pdf](reports/2026-12-21/stratholme-2026-12-21-zazzik-roast.pdf) | [scripts/generate_strat_2026_12_21_zazzik_roast.py](scripts/generate_strat_2026_12_21_zazzik_roast.py) (potion fix: [scripts/patch_strat1221_potions.py](scripts/patch_strat1221_potions.py)) |
| 2026-12-21 | Verdant UD Stratholme — earlier pre-potion-fix version (superseded) | [`nMdWzBgwJcm7YTvR`](https://www.warcraftlogs.com/reports/nMdWzBgwJcm7YTvR) | [reports/superseded/stratholme-2026-12-21-zazzik-roast.pre-potion-fix.pdf](reports/superseded/stratholme-2026-12-21-zazzik-roast.pre-potion-fix.pdf) | [scripts/generate_strat_2026_12_21_zazzik_roast.py.bak-potions](scripts/generate_strat_2026_12_21_zazzik_roast.py.bak-potions) |
| 2026-12-22 | The Barrow Deeps (10-man) — Zazzik Audit | [`vwdmXjQR84Z9nrTp`](https://www.warcraftlogs.com/reports/vwdmXjQR84Z9nrTp) | [reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast.pdf](reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast.pdf) | [scripts/generate_barrow_deeps_2026_12_22_zazzik_roast.py](scripts/generate_barrow_deeps_2026_12_22_zazzik_roast.py) |
| 2026-12-22 | The Barrow Deeps (10-man) — Zazzik Audit **v2** (full buffs & Tank Index) — latest | [`vwdmXjQR84Z9nrTp`](https://www.warcraftlogs.com/reports/vwdmXjQR84Z9nrTp) | [reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast-v2.pdf](reports/2026-12-22/barrow-deeps-2026-12-22-zazzik-roast-v2.pdf) | [scripts/generate_barrow_deeps_2026_12_22_zazzik_roast_v2.py](scripts/generate_barrow_deeps_2026_12_22_zazzik_roast_v2.py) |

HTML sources for the PDFs are in [`reports/html/`](reports/html/).

### Other files
- `scripts/bd1222_parts/` — draft content/render fragments (`cover_part.py`, `players_part.py`, `render_part.py`) written while building the Dec 22 Barrow Deeps roast.
- `scripts/legacy/` — the pre-Zazzik "Individual Player Reports" generators (`generate_ubrs_pdf.py`, `generate_barrow_deeps_pdf.py`) that the goblin/Zazzik generators were derived from.

## Regenerating a report

The scripts are archived as they were run: they read and write absolute `/workspace/...` paths and some import sibling generator modules. To re-run one, put the scripts together in one working directory and adjust the paths at the top/bottom of the script. Rendering uses headless Chrome/Chromium.

## Standing rules at a glance
- WoW Forever (`1.60.1`) data only — never Classic/Era/TBC/Retail.
- Consistent `F`–`S+` grades plus an Overall Grade, benchmarked against Warcraft Logs Forever medians.
- Per-Boss Synopsis up front: fight recap, kill speed vs median, MVP, Ball Dropper.
- Tanks graded with the Zazzik Tank Index; spec swaps graded against the spec/role actually played.
- Raid consumables weighted 90% buffs / 10% potions, verified across multiple Warcraft Logs tables; no potion penalties in dungeons or UBRS.
- No Loot Goblin section.
- Funny goblin roast packed with useful fixes; Azerothian humor only.

---
*Zazzik Wizenblatt is a fan-made persona. World of Warcraft is a trademark of Blizzard Entertainment. Not affiliated with or endorsed by Blizzard.*
