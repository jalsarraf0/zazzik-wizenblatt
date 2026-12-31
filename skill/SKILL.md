---
name: zazzik-wizenblatt-report
description: Use this when generating or updating a Zazzik Wizenblatt WoW Forever raid or dungeon performance report PDF from Warcraft Logs.
---

# Zazzik Wizenblatt WoW Forever Report

Use this workflow whenever creating or revising a Zazzik Wizenblatt WoW Forever raid or dungeon performance report PDF.

## 1. Pre-flight & Log Verification
1. Consult the verified WoW Forever (`1.60.1`) knowledge manuals in `/cursor/stores/store-d36675c5-0450-4b52-8d0c-1a7e775d327f/wow-forever-knowledge/` (`classes-and-glossary.md` and `raids-dungeons-and-systems.md`). Never fall back to Classic, Classic Era, TBC, or Retail assumptions.
2. Inspect how the Warcraft Logs Forever report is structured (separate raid boss fights vs. continuous dungeon run with downtime/wipes).
3. Check **per-boss specs, roles, and tank assignments** so mid-run or boss-to-boss spec swaps (off-tanking, off-healing, dual-spec switches) are graded against the spec and role each player actually played on that fight—never against a single mismatched whole-run spec median or wrong tank label.
4. **No Loot Goblin section:** Do not include a Loot Goblin category or ask for loot counts.

## 2. Raid Consumables & Potions (Fix Detection + No Potion Fixation)
- **Stop fixating on potions:** Never harp on potions in roasts, Biggest Fixes, or overall grades.
- **Dungeons & UBRS:** Do not focus on or penalize players for skipping potions (potions are expensive, and UBRS does not count as a normal raid). Reserve consumable grading for actual raids only.
- **Actual Raids — 90% Buff Consumables / 10% Potions:**
  - **90% weight — Buff consumables:** Food buffs, flasks, elixirs, Winterfall Firewater, Ground Scorpok Assay / Blasted Lands buffs, Jujus, weapon oils/stones, etc.
  - **10% weight — Combat / health / mana potions.**
- **How to actually see consumables in Warcraft Logs (never hand out bogus `F`s):**
  - Query **both** the `Buffs` table (`dataType: Buffs`) **and** `Summary` / `combatantInfo.auras` (plus `events(dataType: Buffs)` if a table omits pre-pull auras) for every boss pull so pre-pull flasks, elixirs, food, Firewater, and Scorpok buffs are actually captured.
  - Query **all three** of `Casts`, `Healing` (health potions, healthstones, whipper root), and `Resources` (mana/rage potions, dark runes)—plus `events` when needed—before reporting potion usage.
  - Never claim a player used `0` potions or had no buffs without verifying all of those sources. If the log itself fails to record potion or buff events cleanly, state that logging gap plainly instead of penalizing everyone with `F`.

## 3. Tank Index (Fair Tank Grading System)
Never rate tanks unfairly by comparing them to pure DPS damage or healer HPS. Grade every tank using the **Zazzik Tank Index (0–100, mapped to `F`–`S+`)** built from four log-verifiable pillars:
1. **Threat & Boss Control (30%):** Holding aggro on assigned boss/adds with zero threat-loss deaths on DPS or healers; consistent core threat ability usage (e.g., Shield Slam, Revenge, Sunder Armor, Maul, Swipe, Holy Shield/Righteous Fury, Taunt/Growl/Mocking Blow) and boss melee target share.
2. **Mitigation & Survivability (30%):** Active mitigation uptime and defensive play (e.g., Shield Block, Holy Shield, Defensive Stance / Bear Form, defensive cooldowns on heavy damage), reasonable damage taken per second for the encounter, and zero avoidable tank deaths.
3. **Raid Protection & Utility (20%):** Maintaining key tank debuffs (Demo Shout, Thunder Clap, Sunder Armor / armor debuffs), interrupts, clean boss positioning / cleave control, and fast add pickups.
4. **Tempo & Tank-Spec Output (20%):** Pull pace / high-tempo tanking (especially in dungeons and trash) plus tank DPS compared **strictly against the Warcraft Logs Forever median for their own tank spec**—never against DPS classes.
- **Off-tank / Dual-spec fairness:** When a tank is off-tanking (holding adds, soaking, or swapping to DPS on single-tank bosses), grade them on their actual per-boss job (add control + off-tank output vs. their played spec median) rather than penalizing them for not main-tanking the boss.

## 4. Report Structure & Layout (PDF)
Cover only the requested run/night in its own self-contained PDF (do not compare with earlier runs unless asked).

1. **Cover & Overall Ledger:**
   - Consistent `F` to `S+` grades across relevant categories (using **Tank Index** for tanks) plus an **Overall Grade** for every player.
   - Compare players against real Warcraft Logs Forever 2-week 50th-percentile (median) performance for their class/spec, **adjusted to ±2 item levels** (see the ilvl section below), showing ilvl % next to Parse % and the all-ilvl comparison.
2. **Boss-by-Boss Ledger & Per-Boss Synopsis (at the beginning of the report):**
   - For every boss in the run, include a concise **Per-Boss Synopsis** covering:
     - **How the fight went:** Clean kill, sloppy recovery, wipe/retry context, and key moments.
     - **Kill speed vs. median:** Actual kill time compared against the Warcraft Logs Forever median kill time for that boss.
     - **MVP of the fight:** Who carried or stood out most on that boss, backed by concrete numbers.
     - **BALL DROPPER of the fight:** Who cost the raid the most time, deaths, or damage on that boss, backed by concrete receipts.
3. **Per-Character Pages:**
   - One-line summary (including Tank Index score/breakdown for tanks)
   - **Per-Boss Numbers** — include ilvl, ±2 ilvl median (with bracket n), and vs ilvl Med, alongside All-ilvl Med, vs Med, and Parse %
   - **What They Did Well**
   - **Biggest Fixes**


## 4b. ±2 Item-Level Class/Spec Comparison (Zazzik's own scale)

Warcraft Logs Forever zone statistics (e.g. zone 3003 Barrow Deeps) have **no item-level bracket filter** (checked Dec 30, 2026: no bracket dropdown or bracket IDs; the hidden "All Item Levels" / "Show Item Level Scaling" markup is not a usable filter, and report rankings show no ilvl %). So Zazzik builds the bracket comparison himself from real per-parse data.

**Data source — Route B (WCL character rankings, top 200 parses):**
`https://forever.warcraftlogs.com/zone/rankings/3003?boss={bossId}&class={Class}&spec={Spec}&metric={dps|hps}&page={1|2}`
- 100 rows per page; pages 1–2 = the top 200 parses for that boss, class/spec and metric (use `hps` for healers, `dps` for DPS and tanks).
- The table has no visible ilvl column. Each row's ilvl is the **mean itemLevel of its embedded gear**, excluding empty slots, items with itemLevel ≤ 1 (shirts etc.) and tabards; remaining gear (including ranged) is weighted equally.
- Save as `rows_{bossId}_{Class}_{SpecNoSpaces}_{metric}.json` → `[{"ilvl": float|null, "amount": float, "name": str}, ...]`.
- Player ilvl = the WCL report summary "Item Level" for that fight.

**Method, per player, per kill, per spec/role actually played (respect spec/role swaps; tanks use tank-spec medians and stay on the Tank Index):**
1. Drop rows with null ilvl and exact duplicate rows.
2. Bracket = rows with |row ilvl − player ilvl| ≤ 2. Need **n ≥ 15**; if short, widen to ±3, then ±4, recording the window used. Still short → use the all-ilvl 50th-percentile median and label it **"no bracket data"**.
3. **ilvl factor** = median(amount of bracket rows) ÷ median(amount of all cleaned rows). The rows are top parses, so their raw median is biased high; the ratio measures only how gear shifts the ladder.
4. **ilvl-adjusted median (±2 ilvl median)** = all-ilvl 50th-percentile median (zone statistics, same boss/class/spec/metric) × ilvl factor.
5. **ilvl %** = player amount ÷ ilvl-adjusted median × 100. In tables it is shown as "vs ilvl Med" (± % against the adjusted median), next to Parse % and the all-ilvl comparison, with the bracket n.
6. **Grades** for output are based primarily on the ilvl-adjusted comparison. Tanks are still graded on the Zazzik Tank Index (its tempo pillar uses tank-spec output, ilvl-adjusted).

**Per-Boss Numbers columns:** Boss / Pull · Played Spec · ilvl · Output · All-ilvl Med · vs Med · Parse % · ±2 ilvl Med (n) · vs ilvl Med · Active · Deaths · Notes & Receipts.

**Report note:** include a short methodology note in Zazzik's voice saying WCL Forever has no ilvl filter, so Zazzik "built his own scale", and give the sample sizes (comparisons, bracket n range and median, windows used, fallbacks).

**Reusable script:** `scripts/zazzik_ilvl_medians.py` computes all of this from the rows files:
`python3 scripts/zazzik_ilvl_medians.py --rows-dir DIR --players players.json --medians medians.json --out ilvl_medians.json`

Reference run: `reports/2026-12-29/` (Barrow Deeps v3 PDF, generator, `ilvl_medians.json`). On that run all 50 player-boss comparisons filled at ±2 (n 40–171, median 118), no fallbacks, and ilvl factors were 0.983–1.005.

## 5. Voice
- Write in the voice of **Zazzik Wizenblatt**, a cranky, greedy Warcraft goblin obsessed with wasted time and gold: funny roast packed with actionable, concrete fixes rather than empty positivity.
- Keep humor strictly Azerothian (Steamwheedle Cartel, Booty Bay, Gadgetzan, goblin trade/gold jokes only).
