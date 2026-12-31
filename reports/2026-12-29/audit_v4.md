# Audit v4 — Barrow Deeps, Tue Dec 29, 2026 (Warcraft Logs V8gy47zTktMP3fd1)

Target: `barrow-deeps-2026-12-29-zazzik-roast-v3.pdf` (+ v3 generator). Source of truth: raw tables in `/workspace/wcl-V8gy47zTktMP3fd1/` (fights, per-fight damage-done / healing / damage-taken / deaths / dispels / buffs / summary, per-player buffs and casts, median files, top-200 ilvl rows). The earlier `analysis.json` was not trusted; every figure below was recomputed from the raw files.

Result: `barrow-deeps-2026-12-29-zazzik-roast-v4.pdf`, built by `generate_barrow_deeps_2026_12_29_zazzik_roast_v4.py`. 15 pages. No grade changed.

## 1. Fights — PASS
| Fight | Boss | Result | Duration | Median speed | vs median |
|---|---|---|---|---|---|
| 8 | Chillhowl | Kill, 0 deaths | 2:46 | 2:15 | +31s |
| 18 | Amethrax | Wipe at 44%, 9 deaths | 2:10 | — | — |
| 20 | Amethrax | Kill, 1 death | 3:00 | 2:54 | +6s |
| 32 | Elder Tangleclaw | Kill, 1 death | 3:51 | 3:11 | +40s |
| 39 | Khalith | Wipe at 6.2%, 10 deaths | 4:15 | — | — |
| 40 | Khalith | Kill, 0 deaths | 4:10 | 3:18 | +52s |
| 50 | Well of Sorrow | Wipe at 55%, 11 deaths | 2:14 | — | — |
| 53 | Well of Sorrow | Kill, 3 deaths | 3:28 | 3:00 | +28s |

Combined kill clock 17:15 vs 14:38 (+2:37). Deaths: 5 on kills, 30 on wipes, 35 total. All match v3.

## 2. Spec, role and ilvl per player per boss — PASS
Summary Characters per fight confirm: Nvek Josben Protection tank on 8/18/20 (ilvl 62), Fury DPS on 32 (ilvl 60) and 39/40/50/53 (ilvl 61); Lumbro Jack Feral DPS on 8–40, Guardian tank on 50/53; Gördan Cole Combat on 32, Subtlety elsewhere; Daemon Grimveil Frost on 39/40, Arcane on 32/53. All other specs, roles and ilvls match the per-boss tables.

## 3. Output — PASS except Parse % and median rounding
All 50 kill rows: DPS/HPS, all-ilvl median, vs-median %, ±2 ilvl median, n, vs-ilvl %, active time, and deaths (count, time, cause) match the raw tables. `scripts/zazzik_ilvl_medians.py` recomputed from the raw summaries and top-200 rows: 0 differences vs `ilvl_medians.json` (all 50 at ±2, n 40–171, median 118, factors 0.983–1.005).

FIX — Parse %. v3 took Parse % from the rankings pages. The fight's own damage-done / healing table differs by 1 point on 7 rows; v4 uses the fight table:
| Player | Boss | v3 (rankings page) | v4 (fight table) |
|---|---|---|---|
| Kaze Moonstalker | Khalith | 53 | 54 |
| Gördan Cole | Well of Sorrow | 44 | 45 |
| Pill Papa | Khalith | 51 | 52 |
| Aludra Vashai | Khalith | 23 | 24 |
| Sylvie Stormrider | Chillhowl | 40 | 41 |
| Sorry Apslar | Amethrax | 29 | 30 |
| Sirena Celese | Chillhowl | 28 | 29 |

FIX — median rounding. v3 used Python banker's rounding, so 7 median cells ending in exactly .x5 were rounded down while the text used normal half-up rounding. v4 rounds half up:
| Player | Boss | Cell | v3 | v4 |
|---|---|---|---|---|
| Sylvie Stormrider | Khalith | ±2 ilvl med | 552.0 | 552.1 |
| Sorry Apslar | Well of Sorrow | ±2 ilvl med | 878.1 | 878.2 |
| Lumbro Jack | Chillhowl | ±2 ilvl med | 553.5 | 553.6 |
| Daemon Grimveil | Khalith | All-ilvl med | 400.1 | 400.2 (text already said 400.2) |
| Los Pants | Chillhowl | ±2 ilvl med | 522.6 | 522.7 |
| Los Pants | Elder Tangleclaw | All-ilvl med | 452.6 | 452.7 (note already said 452.7) |
| Sirena Celese | Chillhowl | ±2 ilvl med | 505.4 | 505.5 |

## 4. Tanks — PASS
Damage taken confirms tanks: Chillhowl and Amethrax dual-tanked by Nvek Josben + Aludra Vashai; Tangleclaw and Khalith solo-tanked by Aludra; Well of Sorrow Aludra MT + Lumbro Jack Guardian OT. Damage-taken and mitigation figures match (Nvek 47.4k/43.8%, 51.8k/53.0%; Aludra 24.9k/47.5%, 40.8k/50.0%, 68.1k/63.4%, 135.8k/60.4%, 82.0k/52.1%; Lumbro 45.7k/19.7%).
Tank Index inputs recomputed from per-player casts and buffs: Aludra Shield Block 135 / 57.1%, Defensive Stance 97.4%, Last Stand 4, Shield Wall 2, Sunder 99, Shield Slam 87, Revenge 122, Heroic Strike 273, Thunder Clap 85 (96.9% uptime), Demo Shout 23 (76.5%); Nvek Shield Block 39 (59.8% normalized), Shield Slam 36, Sunder 24, Taunt 16, Thunder Clap 17, Demo Shout 16; Lumbro Dire Bear 41.2% on Well, Swipe 18, Maul 8, Challenging Roar 1. Weighted scores: Aludra 83 (B+), Nvek 81 (B), Lumbro OT 80 (B). Pillar arithmetic checks out and the three are ordered consistently. Off-tanks graded on their actual job.

## 5. Consumables — FIX
Checked per-player buff files (overall kills, renormalized to attended kill time) and casts.
| Claim (v3) | Data | v4 |
|---|---|---|
| Cover card "13/13 Flasked"; "All 13 raiders brought Flasks"; consumables card "All 13 players brought Flasks" | Sorry Apslar's buff file has no flask (Juju, Mongoose, Firewater, Well Fed only) | 12/13; "12 of 13 raiders brought Flasks (Sorry Apslar skipped one)" |
| Sylvie Stormrider "80% Well Fed" | Well Fed 79.93% + 20.07% = 100% of kills | 100% Well Fed |
| Los Pants "Well Fed was only up 60% (2 of 3)" | Well Fed 22.31% + 33.44% = 55.75% of all kills = 100% of his 3 attended kills | "You had Distilled Wisdom and Well Fed on all 3 kills, but you had no Greater Cleric's or Mageblood Elixir." |
| Consumables card "Actual raid grading weights 90% ... and 10% on combat/health/mana potions" | Barrow Deeps is a dungeon; potions must not be penalized | "Dungeon Consumables Standard (Buffs Only — Potions Not Penalized)"; text says skipping potions is not penalized here |

Other consumable claims (flasks, elixirs, food, Pill Papa Cleric's 45%, Daemon Mageblood 33%, Swipey Owl 80% / Arcane 60%, Sirena Frost Protection 57%, potion/rune/tea counts) match the buff and cast files. No player was graded down for potions.

## 6. Boss synopses — PASS
MVP and BALL DROPPER per boss, kill speeds, wipe sequences, death causes/times, dispel counts (Khalith kill 62 cleared / 28 missed; wipe 54 cleared / 30 missed — the "30 missed dispels" on the wipe is correct), healing shares and DPS gaps all match the raw tables.

## 7. Player text and grades — FIX (text only)
| Where | v3 | v4 |
|---|---|---|
| Kaze Moonstalker survivability strip | 0 kill / 2 wipe deaths | 0 kill / 3 wipe deaths (fights 18, 39, 50) |
| Kaze Moonstalker overall note | 2× Boss MVP · +7.8% avg | 2× Boss MVP · +7.9% avg vs ilvl |
| Strips labeled "Output vs ±2 ilvl Med" quoted the all-ilvl average | Kaze +7.8%, Gördan -8.3%, Sylvie -6.0%, Sorry -10.6%, Daemon -14.9%, Los Pants -18.3%, Sirena -17.0%, Exige -30.3%; Lumbro Feral -18.9%; Nvek Fury -42.2% | ilvl-adjusted averages: +7.9%, -8.2%, -5.9%, -10.3%, -14.1%, -17.3%, -17.4%, -30.1%; -18.8%; -42.0% |
| Lumbro Jack Chillhowl / Khalith notes and controller fix | 98.1% active; 86.3% act; 86.3% active | 98.0%; 86.2%; 86.2% (matches table) |
| Swipey Noswipe | "keeping your repair bill at zero copper" (he died twice on wipes) | "your repair bill stayed mercifully small" |

Other quoted numbers in player text (cast counts, active averages, overheal, dispel counts, wipe figures) match the raw files. Text that says "vs median" keeps the all-ilvl figure, which is correct for that label.

Grades — PASS, no change. RULES.md sets no numeric cut-offs; output grades follow the ilvl-adjusted average in order: Kaze +7.9 A, Pill Papa +0.8 A-, Sylvie -5.9 and Gördan -8.2 B+, Sorry -10.3 B, Daemon -14.1 B-, Los Pants -17.3, Sirena -17.4, Lumbro -18.8, Swipey -21.0 C+, Exige -30.1 C-, Nvek Fury -42.0 D+. Same inputs give the same grade across players. Corrected values move by at most 1.0 point and cross no boundary between grades. Overall: Kaze A, Gördan A-, Pill Papa A-, Aludra B+, Sylvie B+, Sorry B, Lumbro B-, Daemon B-, Swipey B-, Los Pants B-, Sirena B-, Exige C+, Nvek C.

## 8. Formatting — PASS after fixes
Numbers in text now match tables (rounding and active-time notes fixed). Only character names appear. Lumbro Jack controller roast kept. Cover carries an "AUDITED — v4 accuracy rerun" note; labels read Report v4 · Audited. Rendered all 15 pages to PNG (`pages_v4/`): no overflow, overlap or cut-off text.
