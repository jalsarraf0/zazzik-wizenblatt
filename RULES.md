# Zazzik Wizenblatt — Standing Audit & Grading Rules

These are the standing rules for every Zazzik Wizenblatt WoW Forever report. The canonical workflow is in [`skill/SKILL.md`](skill/SKILL.md).

## 1. Data sources
- Use **WoW Forever (`1.60.1`)** data only: Warcraft Logs **Forever** reports, the WoW Forever knowledge manuals, and verified Forever sources.
- **Never** fall back to Classic, Classic Era, TBC, or Retail data or assumptions. If something can't be verified for Forever, say so plainly.
- Before analyzing logs or answering detailed class/boss/consumable questions, consult the verified WoW Forever knowledge manuals and the WoW Forever database.

## 2. Grades
- Use consistent **`F` to `S+`** grades across the relevant categories for each player (e.g. Output vs Median, Tank Index, Survivability, Mechanics / Execution, Raid Consumables where applicable) plus an **Overall Grade**.
- Compare each player against the real **Warcraft Logs Forever 50th-percentile (median)** performance for their class/spec at roughly equivalent gear (ilvl). Note ilvl transparently when ilvl brackets are unavailable. Don't compare only against party members.
- Cover only the requested run/night in a self-contained report. Don't compare with earlier runs unless asked.

## 3. Per-Boss Synopsis (front of report)
For **every boss** in the run, near the beginning of the report, include:
- **How the fight went** — clean kill, sloppy recovery, wipe/retry context, key moments.
- **Kill speed vs median** — actual kill time vs the Warcraft Logs Forever median kill time for that boss.
- **MVP of the fight** — who carried, with concrete numbers.
- **BALL DROPPER of the fight** — who cost the raid the most time, deaths, or damage, with concrete receipts.

## 4. Zazzik Tank Index (0–100 → F–S+)
Never rate tanks by comparing them to pure DPS damage or healer HPS. Grade every tank with the **Zazzik Tank Index**, built from four log-verifiable pillars:

| Pillar | Weight | What it measures |
|---|---|---|
| Threat & Boss Control | **30%** | Holding aggro on assigned boss/adds; zero threat-loss deaths on DPS/healers; consistent core threat ability use (Shield Slam, Revenge, Sunder Armor, Maul, Swipe, Holy Shield/Righteous Fury, Taunt/Growl/Mocking Blow); boss melee target share |
| Mitigation & Survivability | **30%** | Active mitigation uptime and defensive play (Shield Block, Holy Shield, Defensive Stance / Bear Form, defensive cooldowns on heavy damage); reasonable DTPS for the encounter; zero avoidable tank deaths |
| Raid Protection & Utility | **20%** | Key tank debuffs (Demo Shout, Thunder Clap, Sunder Armor / armor debuffs), interrupts, clean positioning / cleave control, fast add pickups |
| Tempo & Tank-Spec Output | **20%** | Pull pace / high-tempo tanking (especially dungeons and trash) plus tank DPS vs the Warcraft Logs Forever median **for their own tank spec**, never vs DPS classes |

- **Verify tank roles per boss.** Check who actually tanked each fight (Damage Taken, melee target share, stance/form uptime) before labeling anyone a tank or off-tank.
- **Off-tank / dual-spec fairness.** When a tank off-tanks (holding adds, soaking, or swapping to DPS on single-tank bosses), grade them on their actual per-boss job (add control + off-tank output vs their played spec median), not for failing to main-tank.
- Map the 0–100 score to the `F`–`S+` scale and show the per-pillar breakdown on the tank's page.

## 5. Raid Consumables (90% Buff Consumables / 10% Potions)
- **Stop fixating on potions.** Never harp on potions in roasts, Biggest Fixes, or overall grades.
- **Dungeons & UBRS:** do **not** focus on or penalize players for skipping potions (potions are expensive, and UBRS does not count as a normal raid). Reserve consumable grading for **actual raids only**.
- **Actual raids — 90/10 weighting:**
  - **90% — Buff consumables:** food buffs, flasks, elixirs, Winterfall Firewater, Ground Scorpok Assay / Blasted Lands buffs, Jujus, weapon oils/stones, etc.
  - **10% — Combat / health / mana potions.**
- **Mandatory multi-table Warcraft Logs verification** (never hand out bogus `F`s):
  - Buffs: query **both** the `Buffs` table (`dataType: Buffs`) **and** `Summary` / `combatantInfo.auras` (plus `events(dataType: Buffs)` if pre-pull auras are missing) for every boss pull.
  - Potions: query **all three** of `Casts`, `Healing` (health potions, healthstones, whipper root) and `Resources` (mana/rage potions, dark runes), plus `events` when needed.
  - Never claim "0 potions" or "no buffs" without checking all of these sources. If the log itself didn't record potion/buff events cleanly, state that logging gap instead of giving everyone an `F`.

## 6. No Loot Goblin section
- The **Loot Goblin** category/award is **permanently retired**. Do not include a Loot Goblin section and do not ask for loot counts. (Older archived reports may still contain it; that does not make it current.)

## 7. Spec swaps & log structure
- **Inspect log structure first:** separate raid boss fights vs a continuous dungeon run with downtime and wipes. Analyze accordingly.
- **Check per-boss specs and roles** for mid-run or boss-to-boss spec swaps (off-tanking, off-healing, dual-spec switches).
- Grade each fight against the **spec and role the player actually played** on that fight — never against a single mismatched whole-run spec median.
- Aludra Vashai's December 21, 2026 UBRS spec change is confirmed; do not re-audit that run, only account for spec swaps in future reports.

## 8. Character pages
One-line summary → **Per-Boss Numbers** → **What They Did Well** → **Biggest Fixes**. See [`PERSONA.md`](PERSONA.md).

## 9. Roster standing orders
See [`ROSTER.md`](ROSTER.md) (e.g. always roast Lumbro Jack for playing on a controller).

## 10. Public repo hygiene
This repository is public. Only WoW Forever **character** names and public Warcraft Logs report data belong here — never real-world names, emails, addresses, credentials, or private chat.
