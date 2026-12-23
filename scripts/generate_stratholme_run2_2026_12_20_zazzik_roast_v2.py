#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — Stratholme Clear 2, Sun Dec 20, 2026 (WCL Forever b4NjtX6WRhDmQZAY, fight=14).
Rebuilt from the archived Dec 20 Zazzik graded generator (STRAT2_RUN / data_strat2_1220.json).
Dungeon: consumables not graded, no potion penalties (the old edition's potion critiques and 'Prep & Consumes F' grades
are removed and overall grades re-set without them). Tank Index for Aludra Vashai (Protection Warrior). Lumbro Jack was not in this run.
Continuous dungeon log: per-boss split data and median kill times were not captured."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
L = ["Whole run (44:29 · 0 wipes)", "Per-boss split"]
def pb(total, note):
    return [(L[0], total, note), (L[1], ["—", "—"], "Per-boss numbers were not captured in this continuous dungeon log.")]
DUN = ("Dungeon Consumables", ("N/A", "Not graded — dungeon"))

RUN = {
 "pdf_path": f"{OUT}/stratholme-run2-2026-12-20-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/stratholme-run2-2026-12-20-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — Stratholme Clear 2 (Dec 20, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's Stratholme Clear 2 Performance Audit",
 "subtitle": "Sun, Dec 20, 2026 (10:03 PM CT) · Stratholme Clear 2 (5-Man) · Full Clear, 0 Wipes · 44:29 · Warcraft Logs Forever b4NjtX6WRhDmQZAY (fight=14) · This Run Only",
 "short_name": "Stratholme Clear 2, Dec 20, 2026",
 "player_eyebrow": "STRATHOLME CLEAR 2 · 5-MAN · DEC 20, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · Stratholme Clear 2 (Dec 20, 2026) · Report b4NjtX6WRhDmQZAY (fight=14)",
 "cards": [
  ("accent-green", "Clear Clock", "44:29", "0 wipes · 10:03 PM CT · Crisp!"),
  ("accent-navy", "DPS + Tank Damage", "2.25m", "842.2 DPS (4 verified players)"),
  ("accent-amber", "Solo Healer", "355.8k", "Sylvie 133.3 HPS · 53.00% OH"),
  ("accent-green", "Repair Bill", "1 Death", "Sylvie 21:10 Mind Flay · 4 deathless"),
 ],
 "cover_roast": "“Now THIS is a group that understands time is money! <strong>Aludra Vashai</strong> main-tanked at 76.78% active time, pumped 198.4 DPS (+4.0% above the Prot Warrior median) and dragged all five of you to a crisp <strong>44:29 full clear</strong> with 0 wipes — Zazzik Tank Index <strong>87 · A-</strong>. <strong>Sorry Apslar</strong> came within 5.2% of the all-ilvl Combat Rogue median while wearing ilvl 56 gear. Before anyone invoices the Cartel for a bonus, though: both Shadow Priests still sat well under the 251.95 median (<strong>Los Pants -18.1%</strong>, <strong>Pill Papa -28.4%</strong>), and <strong>Sylvie Stormrider</strong> kept all four teammates alive, then personally ate the run's only death to a 21:10 Mind Flay while overhealing 53.00%. This is a dungeon, so nobody is billed for potions. Flip to Page 2 for the run synopsis, MVP &amp; Ball Dropper.”",
 "table_title": "Party Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output vs<br>Median"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Pace"), ("surv", "Surviv-<br>ability"), ("util", "Utility<br>(Kicks/Disp.)"), ("cons", "Dungeon<br>Consumables")],
 "swap_note": "<strong>Roles:</strong> Aludra Vashai main-tanked as Protection Warrior; Sylvie Stormrider solo-healed as Restoration Druid; Sorry Apslar, Los Pants and Pill Papa played DPS. No spec swaps recorded in this run.",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> Verified 2-week WCL Forever 50th-percentile Stratholme medians for each player's spec (all ilvls). Consumables are not graded in dungeons, and overall grades were re-set without any potion penalty. This Dec 20 Clear 2 only. *—*: interrupt/dispel totals not split per run for multi-session players.",
 "cons_title": "Consumables — Not Graded (Dungeon)",
 "cons_text": "Potions are expensive and dungeons are not raids, so nobody is graded, roasted, or penalized for potions or consumables in this report. Consumable grading (90% buffs / 10% potions) is reserved for actual raids.",
 "boss_note": "Data note: this was logged as one continuous dungeon fight, so per-boss split data and Warcraft Logs Forever median kill times were not captured for this run — no per-boss breakdown or speed comparison is made. MVP and Ball Dropper are judged on whole-run numbers.",
 "pb_cols": ["Output", "Detail"],
 "pb_note": "Whole-run numbers from the archived Dec 20 Zazzik audit (WCL Forever b4NjtX6WRhDmQZAY, fight=14).",
 "bosses": [
  {"boss": "Stratholme Clear 2 — full run", "result": "FULL CLEAR · 0 WIPES", "dur": "44:29", "tanks": "Aludra Vashai (Prot Warrior) · Sylvie solo-heal",
   "story": "A brisk, zero-wipe full clear in 44 minutes 29 seconds. Aludra's 76.78% active chain-pulling kept the four damage dealers between 180 and 257 DPS, and only Aludra beat a WCL Forever spec median. The lone casualty was healer Sylvie Stormrider (21:10, Mind Flay).",
   "mvp": "<strong>Aludra Vashai</strong> — 76.78% active main tanking, 198.4 DPS (+4.0% vs the 190.85 Prot Warrior median), 0 deaths, 0 wipes, 44:29 clear. Tank Index 87 · A-.",
   "dropper": "<strong>Sylvie Stormrider</strong> — the run's only death (21:10 Mind Flay), 53.00% overheal, 133.3 HPS (-29.1% vs the Resto Druid median)."},
  {"boss": "Pace &amp; tempo", "result": "SPEED CLEAR", "dur": "44:29", "tanks": "Aludra 76.78% active",
   "story": "Tank pace set the tempo: relentless chain-pulling turned Stratholme into a sub-45-minute payday, and every damage dealer kept moving with the tank.",
   "mvp": "<strong>Sorry Apslar</strong> — #1 damage (686.3k / 257.1 DPS), +135.2k ahead of #2, only -5.2% vs the Combat Rogue median at ilvl 56, 0 deaths.",
   "dropper": "<strong>Pill Papa</strong> — 180.3 DPS, -28.4% vs the 251.95 Shadow Priest median (lowest gear, ilvl 53), 0 interrupts."},
  {"boss": "Per-boss breakdown", "result": "NOT CAPTURED", "dur": "—", "tanks": "—",
   "story": "Per-boss split data and median kill times were not captured in this continuous dungeon log, so individual boss fights are not itemized.",
   "mvp": "Not determinable per boss — see whole-run MVP above.",
   "dropper": "Not determinable per boss — see whole-run Ball Dropper above."},
 ],
 "players": [],
}
P = RUN["players"]
def add(**kw): P.append(kw)

add(name="Sorry Apslar", spec="Combat Rogue", role="MELEE", ilvl="ilvl 56", overall="A-",
 grades={"output": ("B+", "-5.2%"), "uptime": ("A-", ""), "surv": ("S", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="#1 DPS (257.1, 686.3k, -5.2% at ilvl 56); 0 deaths; 44:29 pace",
 strip=[("Output vs Median", ("B+", "-5.2% @ ilvl 56")), ("Uptime &amp; Pace", ("A-", "44:29 speed pace")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“Alright, <strong>Sorry Apslar</strong> — Zazzik's pencil is grudgingly impressed: 257.1 DPS (686.3k) with 0 deaths puts you just <strong>-5.2%</strong> shy of the all-ilvl WCL Forever Stratholme Combat Rogue median (271.10 DPS) while wearing ilvl 56 gear, on a brisk 44:29 clear. That's solid Booty Bay ROI, and only 14 DPS stands between you and the median.”",
 pb=pb(["257.1 DPS", "686.3k · #1 in run"], "-5.2% vs 271.10 Combat Rogue median · ilvl 56 · 0 deaths"),
 well=[("Within 5.2% of the all-ilvl Rogue median at ilvl 56 (257.1 DPS, 0 deaths):", "Carried #1 damage (+135.2k ahead of #2 Los Pants) without paying a copper to the repair anvil."),
       ("Matched Aludra's 44:29 speed pace seamlessly:", "Stayed glued to packs so Blade Flurry and Adrenaline Rush paid full dividends.")],
 fixes=[("Close the last 14 DPS to the 271.10 median:", "Keep uptime tight between packs and burn Blade Flurry and Adrenaline Rush on every big undead pull — trash is the dungeon."),
        ("Stack WoW Forever double-imbues &amp; Shank into Blade Flurry:", "Poisons stack with Sharpening/Weightstones, Expose Armor coexists with Sunder Armor, and Shank feeds Energy into Blade Flurry cleaves."),
        ("Kick Stratholme Mind Flays before they flatten your healer:", "Sylvie's lone 21:10 Mind Flay death could have been stopped by a quick Kick or Gouge.")])

add(name="Los Pants", spec="Shadow Priest", role="RANGED", ilvl="ilvl 54–55", overall="B-",
 grades={"output": ("C-", "-18.1%"), "uptime": ("B+", ""), "surv": ("S", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="#2 DPS (206.4, 551.1k, -18.1%); beat co-Shadow Pill Papa by +26.1 DPS; 0 deaths",
 strip=[("Output vs Median", ("C-", "-18.1% @ ilvl 54–55")), ("Uptime &amp; Pace", ("B+", "Kept 44:29 pace")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“Well, <strong>Los Pants</strong> — you kept your robe clean with 0 deaths and beat co-Shadow Priest Pill Papa by +26.1 DPS, which earns a polite nod from Zazzik… right before I point at the <strong>-18.1%</strong> on your invoice. 206.4 DPS (551.1k) still leaves you 45.5 DPS behind the WCL Forever Stratholme Shadow Priest median (251.95). Ilvl 54–55 gear explains part of the gap; rotation and multi-DoT uptime explain the rest.”",
 pb=pb(["206.4 DPS", "551.1k · #2 in run"], "-18.1% vs 251.95 Shadow Priest median · ilvl 54–55 · 0 deaths"),
 well=[("Spotless 0-death shift &amp; #2 party DPS (206.4 DPS / 551.1k):", "Zero repair copper spent while keeping pace with a brisk 44:29 clear."),
       ("Out-pumped co-Shadow Priest Pill Papa by +69.8k (+26.1 DPS):", "Maintained noticeably stronger cast cadence across the undead packs.")],
 fixes=[("Multi-DoT Shadow Word: Pain &amp; weave Mind Blast cleanly:", "Stratholme's multi-mob packs are gold mines for Shadow Word: Pain — tag 2–3 targets early, press Mind Blast on cooldown, and never clip Mind Flay ticks."),
        ("Pre-shield Aludra freely &amp; Silence enemy Mind Flays:", "In WoW Forever (1.60.1), Power Word: Shield does NOT starve Warrior Rage — drop shields on Aludra's openers, and slap Silence on casters before they Mind Flay Sylvie.")])

add(name="Aludra Vashai", spec="Protection Warrior (11/8/32)", role="TANK", ilvl="ilvl 61", overall="A-",
 grades={"output": ("—", ""), "uptime": ("S+", ""), "surv": ("S+", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 tank_index={"score": 87, "grade": "A-", "scope": "Main Tank · Whole Run", "pillars": [
   ("Threat &amp; Boss Control · 30%", "26 / 30", "0 wipes; held threat through relentless chain-pulls; all three DPS teammates finished deathless."),
   ("Mitigation &amp; Survivability · 30%", "28 / 30", "0 personal deaths and 0 wipes across the whole 44:29 clear."),
   ("Raid Protection &amp; Utility · 20%", "15 / 20", "Only 1 party death (healer Sylvie, 21:10 Mind Flay); interrupts unsplit for this run."),
   ("Tempo &amp; Tank-Spec Output · 20%", "18 / 20", "76.78% active time drove a 44:29 speed clear; 198.4 DPS = +4.0% vs the 190.85 Prot Warrior median.")]},
 highlight="Main tank; Tank Index 87 · A-; 76.78% active → 44:29; +4.0% tank DPS; 0 deaths",
 strip=[("Zazzik Tank Index", ("A-", "87/100 · main tank")), ("Uptime &amp; Pace", ("S+", "76.78% → 44:29")), ("Survivability", ("S+", "0 deaths · 0 wipes")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“Hold everything — did someone actually earn a Cartel gold star?! <strong>Aludra Vashai</strong> tore through Stratholme at 76.78% active time, pumped 198.4 DPS (<strong>+4.0%</strong> above the 190.85 WCL Forever Prot Warrior median) while main tanking, kept all three DPS teammates deathless, and wrapped the whole dungeon in 44:29. Your Zazzik Tank Index is <strong>87/100 (A-)</strong> — the only smudge is the stray 21:10 Mind Flay that flattened your healer.”",
 pb=pb(["198.4 DPS", "529.7k · Main Tank"], "+4.0% vs 190.85 Prot Warrior median · 76.78% active · 0 deaths"),
 well=[("76.78% active time &amp; +4.0% above the WCL Prot Warrior median (198.4 DPS):", "Textbook Steamwheedle efficiency — relentless chain-pulling turned Stratholme into a sub-45-minute payday."),
       ("Deathless main tanking with 0 wipes &amp; 4 deathless DPS teammates:", "Held clean threat across 529.7k damage without ever forcing a reset.")],
 fixes=[("Protect Sylvie from stray caster channels (21:10 Mind Flay):", "The run's lone death was a Mind Flay on your healer — toss a quick Shield Bash, Pummel, or LoS pull on Stratholme casters to lock in a flawless 0-death run."),
        ("Maximize Forever's Defensive Thunder Clap &amp; Shield Slam dispel:", "Defensive Stance gives +80% threat and Thunder Clap works in Defensive Stance; Shield Slam carries a 50% magic dispel on a 6s CD. Power Word: Shield never starves Rage in 1.60.1, so let the priests pre-shield your Charge.")])

add(name="Pill Papa", spec="Shadow Priest", role="RANGED", ilvl="ilvl 53", overall="C+",
 grades={"output": ("D+", "-28.4%"), "uptime": ("B", ""), "surv": ("S", ""), "util": ("B-", "4 disp · 0 kicks"), "cons": ("N/A", "")},
 highlight="180.3 DPS (-28.4%) at lowest gear (ilvl 53); 4 dispels; 0 interrupts; 0 deaths",
 strip=[("Output vs Median", ("D+", "-28.4% @ ilvl 53")), ("Uptime &amp; Pace", ("B", "Kept 44:29 pace")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("B-", "4 disp · 0 kicks")), DUN],
 opener="“Drop the confetti — Zazzik doesn't throw parades for <strong>-28.4%</strong> below the WCL Forever median! Sure, <strong>Pill Papa</strong> kept a clean 0-death invoice, pitched in 4 dispels plus 37.7k passive Vampiric Embrace healing, and wore the lowest gear in the 5-man (ilvl 53). That softens the blow — it doesn't erase 180.3 DPS sitting 71.6 DPS below the 251.95 Shadow Priest median, with 0 interrupts.”",
 pb=pb(["180.3 DPS", "481.3k · #4 in run"], "-28.4% vs 251.95 Shadow Priest median · ilvl 53 · 4 dispels · 0 interrupts · 0 deaths"),
 well=[("Spotless 0-death shift &amp; real dispel effort (4 dispels + 37.7k VE):", "Zero copper paid to the blacksmith, and you actually pressed Dispel Magic/Cure Disease four times."),
       ("Kept moving with Aludra's 76.78% active tank pace:", "Never held up pulls despite wearing ilvl 53 leveling/pre-BiS gear.")],
 fixes=[("Close the -28.4% gap vs the 251.95 Shadow Priest median:", "ilvl 53 explains roughly half of a 71.6 DPS deficit — the rest is rotation. Keep Shadow Word: Pain rolling across 2–3 mobs per pack, press Mind Blast on cooldown, and never clip Mind Flay ticks."),
        ("Bind Silence (0 interrupts!) &amp; pre-shield Aludra freely:", "0 interrupts let Sylvie eat a fatal 21:10 Mind Flay — bind Silence to shut down Stratholme casters. Power Word: Shield does not starve Warrior Rage in Forever, so shield Aludra on openers.")])

add(name="Sylvie Stormrider", spec="Restoration Druid (5/0/46)", role="HEALER", ilvl="ilvl 57–61", overall="C",
 grades={"output": ("C-", "-29.1%"), "uptime": ("B-", ""), "surv": ("C+", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="Solo-healed 355.8k (133.3 HPS, -29.1% on a fast, low-damage clear); 53.00% overheal; only death (21:10 Mind Flay)",
 strip=[("Output vs Median", ("C-", "-29.1% · 53.0% OH")), ("Uptime &amp; Pace", ("B-", "Kept 44:29 pace")), ("Survivability", ("C+", "1 death (only one!)")), ("Utility (Kicks/Disp.)", ("—*", "0 int · —* disp")), DUN],
 opener="“Well, <strong>Sylvie Stormrider</strong> — you kept all four teammates 100% upright on a brisk 44:29 blitz, and then you personally donated the ONLY death of the entire run to a 21:10 Mind Flay! Fair Cartel accounting: a clean speed clear takes less damage, which naturally lowers effective HPS (133.3 HPS, <strong>-29.1%</strong> vs the 187.93 median), so Zazzik won't hang you for low damage taken. Pouring 53.00% overheal into full bars is another story.”",
 pb=pb(["133.3 HPS", "355.8k healing · solo healer"], "-29.1% vs 187.93 Resto Druid median · 53.00% OH · 1 death (21:10 Mind Flay)"),
 well=[("Kept all 4 teammates 100% deathless on a 44:29 speed clear:", "Handled Aludra's relentless 76.78% chain-pulling with zero wipes and zero teammate deaths."),
       ("Kept pace without dragging the clock into overtime:", "Matched the party's sub-45-minute rhythm from gate to Baron.")],
 fixes=[("Stop watering the flagstones (53.00% overheal):", "Even factoring WoW Forever's passive Bloom procs when HoTs expire on topped players, over half your healing landed on full health bars. Let HoTs tick — or throw Moonfire/Wrath when everyone is at 100%."),
        ("Don't eat the run's lone death (21:10 Mind Flay):", "If a Stratholme caster locks onto you with Mind Flay, break line of sight around a corner, pop Barkskin/Swiftmend, or call for a Kick/Silence instead of standing in the beam.")])

if __name__ == "__main__":
    build(RUN)
