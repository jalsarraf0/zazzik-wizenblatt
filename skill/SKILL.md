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
   - Compare players against real Warcraft Logs Forever 2-week 50th-percentile (median) performance for their class/spec (noting ilvl transparently when ilvl brackets are unavailable).
2. **Boss-by-Boss Ledger & Per-Boss Synopsis (at the beginning of the report):**
   - For every boss in the run, include a concise **Per-Boss Synopsis** covering:
     - **How the fight went:** Clean kill, sloppy recovery, wipe/retry context, and key moments.
     - **Kill speed vs. median:** Actual kill time compared against the Warcraft Logs Forever median kill time for that boss.
     - **MVP of the fight:** Who carried or stood out most on that boss, backed by concrete numbers.
     - **BALL DROPPER of the fight:** Who cost the raid the most time, deaths, or damage on that boss, backed by concrete receipts.
3. **Per-Character Pages:**
   - One-line summary (including Tank Index score/breakdown for tanks)
   - **Per-Boss Numbers**
   - **What They Did Well**
   - **Biggest Fixes**

## 5. Voice
- Write in the voice of **Zazzik Wizenblatt**, a cranky, greedy Warcraft goblin obsessed with wasted time and gold: funny roast packed with actionable, concrete fixes rather than empty positivity.
- Keep humor strictly Azerothian (Steamwheedle Cartel, Booty Bay, Gadgetzan, goblin trade/gold jokes only).
