#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — UBRS, Sun Dec 20, 2026.
Whole-run numbers from the archived Dec 20 Zazzik graded generator (WCL Forever b4NjtX6WRhDmQZAY, fight=3);
per-boss numbers and boss pull results from the Dec 20 UBRS Individual Player Reports (WCL Forever 6LyKMh4pxJ3vwB2t, same run).
Dungeon/UBRS: consumables not graded, no potion penalties. Tank Index for Nvek Josben. Lumbro Jack controller roast included."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
LABELS = ["Pyroguard Emberseer (kill)", "Warchief Rend Blackhand (kill)", "The Beast (kill)", "General Drakkisath (wipe + kill)", "Whole run"]

def pb(rows):
    return [(LABELS[i], list(r[:2]), r[2] if len(r) > 2 else "", "wipe" if i == 3 else "") for i, r in enumerate(rows)]

DUN_CONS = ("Dungeon Consumables", ("N/A", "Not graded — UBRS"))

RUN = {
 "pdf_path": f"{OUT}/ubrs-2026-12-20-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/ubrs-2026-12-20-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — UBRS (Dec 20, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's UBRS Performance Audit",
 "subtitle": "Sun, Dec 20, 2026 (6:50 PM CT) · Upper Blackrock Spire (10-Man) · 1:02:02 · Warcraft Logs Forever b4NjtX6WRhDmQZAY (fight=3) · Tonight's Run Only",
 "short_name": "UBRS, Dec 20, 2026",
 "player_eyebrow": "UBRS 10-MAN · DEC 20, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · UBRS (Dec 20, 2026) · Report b4NjtX6WRhDmQZAY (fight=3)",
 "cards": [
  ("accent-amber", "Clock &amp; Clear", "1:02:02", "4/4 bosses · 2 boss wipes (Emberseer, Drakkisath)"),
  ("accent-navy", "Total Damage", "4.91m", "1,318.6 DPS · 10-man squad"),
  ("accent-green", "Healer Output", "1.17m", "Sjock 614.4k + Sylvie 555.5k"),
  ("accent-red", "Repair Bill", "27 Deaths", "16 Melee · 3 Conflag · 2 MS"),
 ],
 "cover_roast": "“Twenty-seven deaths in one Blackrock Spire clear?! By the profits of Gadgetzan, you paid the Blackrock blacksmith more copper than you carried out! Only <strong>Kaze (+6.9%)</strong> and <strong>Sjock (+4.1%)</strong> cleared the WCL Forever spec median, <strong>Sorry Apslar</strong> topped the damage chart at ilvl 56, and half the melee line treated Blackrock cleave like a complimentary Ratchet massage. <strong>Nvek Josben</strong> held the shield (Tank Index <strong>69 · C+</strong>) while 16 of the 27 deaths came from raw Melee, and <strong>Lumbro Jack</strong> brought a controller to a shapeshifting job. Flip to Page 2 for the Boss-by-Boss MVPs &amp; Ball Droppers.”",
 "table_title": "Full Roster Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output vs<br>Median"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Pace"), ("surv", "Surviv-<br>ability"), ("util", "Utility<br>(Kicks/Disp.)"), ("cons", "Dungeon<br>Consumables")],
 "swap_note": "<strong>Roles:</strong> Nvek Josben main-tanked as Protection Warrior. On Drakkisath, Aludra Vashai (Fury) took 61.6k damage vs Nvek's 57.3k, suggesting split guard tanking or aggro pressure. No spec swaps recorded for this run.",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> Verified 2-week WCL Forever 50th-percentile medians across all ilvls (no ilvl bracket yet). Whole-run numbers come from the archived Dec 20 Zazzik audit; per-boss numbers come from the Dec 20 UBRS Individual Player Reports for the same run. Consumables are not graded in UBRS. Tonight's Dec 20 UBRS run only. *—*: interrupt/dispel totals not split per run for multi-session players.",
 "cons_title": "Consumables — Not Graded (UBRS)",
 "cons_text": "UBRS does not count as a normal raid and potions are expensive, so nobody is graded, roasted, or penalized for potions or consumables here. Consumable grading (90% buffs / 10% potions) is reserved for actual raids.",
 "boss_note": "Kill speed vs median: Warcraft Logs Forever median kill times were not captured in the archived data for this run, so no speed comparison is made. Boss durations and pull results are from the Dec 20 UBRS Individual Player Reports.",
 "pb_cols": ["Output", "Boss Detail"],
 "pb_note": "Per-boss numbers from the Dec 20 UBRS Individual Player Reports (WCL Forever 6LyKMh4pxJ3vwB2t, same run); whole-run row from the archived Zazzik audit.",
 "bosses": [
  {"boss": "Pyroguard Emberseer", "result": "1 WIPE · KILL", "dur": "0:16 kill", "story": "Pull 12 wiped instantly (0:01, boss at 100%); Pull 14 killed him in 0:16. Group dealt 54.2k damage (2,979.7 DPS), 28.4k healing, 33.6k taken.",
   "mvp": "<strong>Sorry Apslar</strong> — 488.9 DPS (#1), just ahead of Kaze (486.6).", "dropper": "<strong>Pull 12</strong> — an instant wipe at 100% boss health before the clean kill on Pull 14."},
  {"boss": "Warchief Rend Blackhand", "result": "KILL", "dur": "0:42", "story": "Clean one-shot (Pull 40, 42.9s). Group dealt 138.2k damage (3,220.4 DPS).",
   "mvp": "<strong>Sorry Apslar</strong> — 670.9 DPS (#1), leading the group by 90+ DPS.", "dropper": "<strong>Sirena Celese</strong> — 221.2 DPS, the lowest boss damage in the group."},
  {"boss": "The Beast", "result": "KILL", "dur": "0:48", "story": "One-shot (Pull 51, 48.2s). Group dealt 172.8k damage (3,584.3 DPS), 51.7k healing.",
   "mvp": "<strong>Sorry Apslar</strong> — 716.3 DPS (#1).", "dropper": "<strong>Exige Grimshadow</strong> — 343.0 DPS, lowest boss damage; the group's lowest ilvl (52)."},
  {"boss": "General Drakkisath", "result": "1 WIPE (92%) · KILL", "dur": "2:22 kill", "speed_kind": "wall", "story": "Pull 59 wiped at 1:23 with Drakkisath at 92%; Pull 60 killed him in 2:22. Group dealt 375.2k damage (1,658.7 DPS), 161.7k healing, 239.1k taken. Aludra took 61.6k on this encounter — more than tank Nvek's 57.3k.",
   "mvp": "<strong>Sorry Apslar</strong> — 357.1 DPS (#1, 21.53% of group boss damage); Lumbro #2 at 271.5.", "dropper": "<strong>Kaze Moonstalker</strong> — 101.7 DPS and died at 1:00:38 to Conflagration on the kill (hunter kiting of the guards lowers boss-phase DPS, but the death stands)."},
 ],
 "players": [],
}
P = RUN["players"]
def add(**kw): P.append(kw)

add(name="Sorry Apslar", spec="Combat Rogue", role="MELEE", ilvl="ilvl 56", overall="B",
 grades={"output": ("B+", "-4.1%"), "uptime": ("C+", ""), "surv": ("C-", ""), "util": ("—*", ""), "cons": ("N/A", "not graded")},
 highlight="#1 DPS (232.4, -4.1% at ilvl 56); #1 on all four boss kills; 12 interrupts",
 strip=[("Output vs Median", ("B+", "-4.1% @ ilvl 56")), ("Uptime &amp; Pace", ("C+", "38.21% active")), ("Survivability", ("C-", "2 late deaths")), ("Utility (Kicks/Disp.)", ("—*", "12 int · 4 dispels (player report)")), DUN_CONS],
 opener="“Time is money, friend, and <strong>Sorry Apslar</strong> finished <strong>#1 in the raid at 232.4 DPS</strong> while wearing ilvl 56 gear — just -4.1% shy of the all-ilvl Combat Rogue median — and topped all four boss kills! Don't ask Zazzik for a bonus yet: <strong>38.21% active time</strong> means you stood around watching paint dry between packs, and two sloppy late deaths (45:33 Fire Blast, 56:46 Mortal Strike) fed the blacksmith.”",
 pb=pb([("488.9 DPS", "#1"), ("670.9 DPS", "#1"), ("716.3 DPS", "#1"), ("357.1 DPS", "#1 · died 56:46 MS on wipe")]),
 well=[("Out-pumped the ilvl 60–63 crowd at ilvl 56:", "Within 4.1% of the all-ilvl Rogue median in ilvl 56 blues, and #1 damage on every boss kill."),
       ("Top interrupt count:", "12 interrupts (#1 in group) plus 4 self-cleanses/dispels.")],
 fixes=[("Quit eating late-Spire burst (45:33 Fire Blast &amp; 56:46 Mortal Strike):", "You have Evasion and Vanish — neither a stray Fire Blast nor a Mortal Strike should flatten a Rogue."),
        ("Fix that 38.21% active time:", "Nearly 62% of the clock not swinging is why you fell 9.8 DPS short of the median."),
        ("Stack WoW Forever double-imbues:", "Poisons stack with Sharpening/Weightstones and Windfury Totem, and Expose Armor coexists with Sunder — stack every copper!")])
add(name="Kaze Moonstalker", spec="Beast Mastery Hunter", role="RANGED", ilvl="ilvl 63", overall="B-",
 grades={"output": ("A-", "+6.9%"), "uptime": ("C", ""), "surv": ("B-", ""), "util": ("N/A", ""), "cons": ("N/A", "not graded")},
 highlight="Only DPS above median (+6.9%); 1 death (1:00:38 Conflagration)",
 strip=[("Output vs Median", ("A-", "+6.9% vs median")), ("Uptime &amp; Pace", ("C", "37.31% active")), ("Survivability", ("B-", "1 late death")), ("Utility (Kicks/Disp.)", ("N/A", "No BM kick/disp")), DUN_CONS],
 opener="“Well, well — <strong>Kaze Moonstalker</strong> strutted in wearing the richest ilvl 63 gear in the 10-man, cleared the BM Hunter median by <strong>+6.9%</strong>, and STILL got out-damaged by an ilvl 56 Rogue! Why? <strong>37.31% active time</strong> — your bowstring was napping for nearly two-thirds of the dungeon — and you ate a 1:00:38 Conflagration ninety seconds before the finish line!”",
 pb=pb([("486.6 DPS", "#2"), ("580.1 DPS", "#2"), ("651.1 DPS", "#2"), ("101.7 DPS", "died 1:00:38 Conflagration on kill")]),
 well=[("Only DPS to beat the WCL Forever spec median (+6.9%):", "211.3 vs 197.59 DPS, #2 overall raid damage (786.5k)."),
       ("Lowest repair bill in a 27-death bloodbath (1 death):", "Upright for an hour before Drakkisath's Conflagration.")],
 fixes=[("Wake up that Auto Shot! (37.31% active at ilvl 63):", "Pre-position before packs die and keep your pet glued to targets."),
        ("Dodge Drakkisath's 1:00:38 Conflagration:", "Keep Feign Death ready on threat spikes and weave Steady Shot / Kill Command between Auto Shots."),
        ("Check pet uptime after kiting:", "Hunter kiting of the Drakkisath guards lowers boss DPS, but the pet should be attacking whenever you are.")])
add(name="Aludra Vashai", spec="Fury Warrior", role="MELEE", ilvl="ilvl 62", overall="D+",
 grades={"output": ("C-", "-18.4%"), "uptime": ("C+", ""), "surv": ("D", ""), "util": ("—*", ""), "cons": ("N/A", "not graded")},
 highlight="#3 damage; 6 interrupts; took 61.6k on Drakkisath (more than the tank)",
 strip=[("Output vs Median", ("C-", "-18.4% @ ilvl 62")), ("Uptime &amp; Pace", ("C+", "40.41% active")), ("Survivability", ("D", "3 deaths")), ("Utility (Kicks/Disp.)", ("—*", "6 interrupts (player report)")), DUN_CONS],
 opener="“Explain this invoice, <strong>Aludra Vashai</strong>: ilvl 62 Fury gear — #2 in the raid — and <strong>182.5 DPS, -18.4% below</strong> the Fury median! 40.41% active was the highest DPS uptime in this sleepy raid, which is like bragging you're the tallest goblin in Ratchet. Three deaths (10:30 Melee, 45:51 Fire Blast, 56:51 Conflagration) turned an ilvl 62 shredder into scrap.”",
 pb=pb([("467.5 DPS", "2.8k taken"), ("431.9 DPS", "0 taken"), ("350.4 DPS", "6.5k taken"), ("131.6 DPS", "61.6k taken — more than tank Nvek")]),
 well=[("Highest DPS active time in the raid (40.41%) &amp; #3 damage:", "Stayed moving between packs better than the rest of the melee line."),
       ("#2 in interrupts (6):", "Helped cover caster packs.")],
 fixes=[("Close the -18.4% gap — stop dying on pulls (3 deaths):", "No Blessing of Salvation in Forever — give Nvek 2 seconds on pull, then unload from behind."),
        ("Watch Drakkisath damage:", "61.6k taken on Drakkisath, more than the tank. Stay out of Cleave and Conflagration clusters."),
        ("Stack melee multipliers:", "Sharpening/Weightstones stack with Windfury in Forever. Keep Battle Shout up and Whirlwind + Cleave on packs.")])
add(name="Sirena Celese", spec="Retribution Paladin", role="MELEE", ilvl="ilvl 55", overall="D",
 grades={"output": ("D+", "-26.1%"), "uptime": ("C-", ""), "surv": ("D", ""), "util": ("F", "0 Cleanse"), "cons": ("N/A", "not graded")},
 highlight="Edged out Shadory by 300 damage; 0 Cleanse; 3 deaths",
 strip=[("Output vs Median", ("D+", "-26.1% @ ilvl 55")), ("Uptime &amp; Pace", ("C-", "Slow 1:02 pace")), ("Survivability", ("D", "3 deaths")), ("Utility (Kicks/Disp.)", ("F", "0 Cleanse in 62m!")), DUN_CONS],
 opener="“Congratulations, <strong>Sirena Celese</strong> — you beat your twin Ret Paladin Shadory by literally 300 damage, like winning a footrace in Un'Goro tar! Against the Ret median your 162.3 DPS landed <strong>-26.1%</strong> in the red. ilvl 55 explains part of it — but 3 deaths and 0 Cleanse dispels across 62 minutes are pure goblin-grade negligence!”",
 pb=pb([("306.0 DPS", ""), ("221.2 DPS", "lowest on Rend"), ("400.9 DPS", ""), ("233.7 DPS", "died 55:56 MS · 57:07 Melee on wipe")]),
 well=[("Out-damaged higher-geared ilvl 60 Lumbro Jack by +105k:", "Edged out your twin Ret Paladin too."),
       ("Brought Paladin Blessings &amp; Auras to the clear:", "Kings/Might/Wisdom kept the 10-man running.")],
 fixes=[("Bind Cleanse! ZERO dispels in 62 minutes:", "Cleanse handles Poison, Disease, and Magic. One GCD saves healers thousands of mana."),
        ("Three deaths — back-to-back at 55:56 &amp; 57:07:", "Divine Shield and Lay on Hands exist. Wait 2 seconds on pull (no Salvation in Forever!)."),
        ("Close the -26.1% Ret gap:", "Keep Crusader Strike, Judgement, and Consecration rolling, and stone your 2-hander.")])
add(name="Shadory Santigold", spec="Retribution Paladin", role="MELEE", ilvl="ilvl 55", overall="D",
 grades={"output": ("D+", "-26.1%"), "uptime": ("C-", ""), "surv": ("D", ""), "util": ("F", "0 Cleanse"), "cons": ("N/A", "not graded")},
 highlight="Beat ilvl 60 Lumbro at ilvl 55; 0 Cleanse; 3 Melee deaths",
 strip=[("Output vs Median", ("D+", "-26.1% @ ilvl 55")), ("Uptime &amp; Pace", ("C-", "Slow 1:02 pace")), ("Survivability", ("D", "3 Melee deaths")), ("Utility (Kicks/Disp.)", ("F", "0 Cleanse in 62m!")), DUN_CONS],
 opener="“<strong>Shadory Santigold</strong>, you out-damaged an ilvl 60 Feral at ilvl 55 — fine — but 162.3 DPS is <strong>-26.1%</strong> under the Ret median, you logged ZERO Cleanse dispels, and you donated three Melee deaths to the repair goblin. Two of them came in the first 11 minutes!”",
 pb=pb([("435.8 DPS", "strong early burst"), ("332.0 DPS", ""), ("355.5 DPS", ""), ("239.4 DPS", "#3 · died 56:56 Melee on wipe")]),
 well=[("Beat ilvl 60 Feral Lumbro Jack (+104.7k) at ilvl 55:", "Out-pumped a teammate with 5 extra item levels."),
       ("Clean middle stretch (11:01 to 56:56):", "Avoided Melee cleave when you stopped charging ahead of the tank.")],
 fixes=[("Three pure Melee deaths (9:27, 11:01, 56:56):", "Let Nvek establish threat, stand behind mobs, and hit Bubble or Blessing of Protection."),
        ("ZERO Cleanse dispels in 62 minutes:", "Between you and Sirena, two Paladins cast zero Cleanses. Dispel on sight!"),
        ("Tighten the Ret rotation:", "Keep Crusader Strike and Judgement on cooldown.")])
add(name="Lumbro Jack", spec="Feral Druid", role="MELEE", ilvl="ilvl 60", overall="F",
 grades={"output": ("C-", "-16.8%"), "uptime": ("F", ""), "surv": ("F", ""), "util": ("F", "0 Remove Curse"), "cons": ("N/A", "not graded")},
 highlight="Controller Druid: 31.29% active, 4 deaths, 0 dispels; #2 DPS on Drakkisath",
 strip=[("Output vs Median", ("C-", "-16.8% @ ilvl 60")), ("Uptime &amp; Pace", ("F", "31.29% — LOWEST!")), ("Survivability", ("F", "4 deaths (T-#1!)")), ("Utility (Kicks/Disp.)", ("F", "0 Remove Curse!")), DUN_CONS],
 opener="“<strong>Lumbro Jack</strong>, you play World of Warcraft on a CONTROLLER — a thumbstick contraption like some gnomish arcade toy — and it shows: <strong>31.29% active time</strong> (lowest in the raid), four deaths, zero dispels, and 134.1 DPS (-16.8%). You did post #2 DPS on Drakkisath (271.5), so the claws work when the thumbs cooperate. Put down the gamepad, pick up a mouse, and decurse your tank!”",
 pb=pb([("374.8 DPS", ""), ("446.5 DPS", "#3"), ("544.8 DPS", "#3"), ("271.5 DPS", "#2 · died 56:21 Conflagration on wipe")]),
 well=[("Strong boss damage on Drakkisath (#2, 271.5 DPS) and #3 on Rend and The Beast:", "The Cat single-target throughput is real."),
       ("Stayed upright for a 33-minute middle stretch (10:09 to 43:22):", "You know where the 'don't stand in fire' button is — press it all run!")],
 fixes=[("Ditch the controller (standing Zazzik mandate):", "Playing a Feral Druid on a controller costs you uptime and reaction speed. A keyboard and mouse make it easier to shift, reposition behind targets, and decurse instantly."),
        ("31.29% active time &amp; 4 deaths — stop napping on the floor!:", "Deaths at 10:09 Melee, 43:22 Fire Nova, 49:58 Melee, and 56:21 Conflagration. Step out of fire, respect tank aggro, and get active time above 50%."),
        ("ZERO dispels while tank Nvek died under Curse of Thorns (10:41):", "You have Remove Curse and Abolish Poison — shift out for a second and decurse!")])
add(name="Exige Grimshadow", spec="Affliction Warlock", role="RANGED", ilvl="ilvl 52–53", overall="F",
 grades={"output": ("F", "-40.1%"), "uptime": ("D-", ""), "surv": ("F", ""), "util": ("D-", ""), "cons": ("N/A", "not graded")},
 highlight="Lowest DPS (-40.1%) at lowest ilvl; 4 deaths",
 strip=[("Output vs Median", ("F", "-40.1% @ ilvl 52–53")), ("Uptime &amp; Pace", ("D-", "4 deaths tanked it")), ("Survivability", ("F", "4 Melee/Cleave deaths!")), ("Utility (Kicks/Disp.)", ("D-", "0 kicks")), DUN_CONS],
 opener="“<strong>Exige Grimshadow</strong>, 126.1 DPS is <strong>-40.1%</strong> under the Affliction median and the lowest in the raid — and four deaths (three Melee, one Cleave) mean you kept paying the repair goblin from melee range. Dead Warlocks do 0 DPS, friend. Back up to 30 yards and let your DoTs do the work!”",
 pb=pb([("184.9 DPS", "short burn"), ("347.0 DPS", ""), ("343.0 DPS", ""), ("210.7 DPS", "Cleave 56:50 on wipe")]),
 well=[("Kept contributing 469.2k across the clear at the lowest ilvl (52–53):", "Helped put Drakkisath down."),
       ("Great sustained damage on Drakkisath with only 6.2k taken:", "Strong uptime on the longest boss fight.")],
 fixes=[("FOUR Melee/Cleave deaths as a ranged clothie?!", "Give Nvek 2–3 seconds, stay at 30 yards, and never stand in front of Cleave."),
        ("Use WoW Forever's Wrack:", "Wrack accelerates Corruption, Siphon Life, and Bane of Agony by 100% — multi-DoT 2–3 targets."),
        ("Bind Felhunter Spell Lock (0 interrupts):", "Stopping caster volleys saves the healers mana.")])
add(name="Nvek Josben", spec="Protection Warrior (8/9/34)", role="TANK", ilvl="ilvl 57", overall="C",
 grades={"output": ("—", ""), "uptime": ("C", ""), "surv": ("C-", ""), "util": ("—*", ""), "cons": ("N/A", "not graded")},
 highlight="Main tank; Tank Index 69 · C+; 2 deaths, both on full-group wipes",
 strip=[("Zazzik Tank Index", ("C+", "69/100 · main tank")), ("Uptime &amp; Pace", ("C", "1:02:02 clock")), ("Survivability", ("C-", "2 deaths")), ("Utility (Kicks/Disp.)", ("—*", "1 int · 1 dispel (player report)")), DUN_CONS],
 tank_index={"score": 69, "grade": "C+", "scope": "Main Tank · All Pulls", "pillars": [
   ("Threat &amp; Boss Control · 30%", "19 / 30", "Anchored all four boss kills, but Melee caused 16 of 27 group deaths; Aludra took 61.6k on Drakkisath vs your 57.3k."),
   ("Mitigation &amp; Survivability · 30%", "22 / 30", "55.09% overall mitigation; 2 deaths, both during full-group wipes (10:41 Shadow Bolt trash, 56:36 Melee Drakkisath)."),
   ("Raid Protection &amp; Utility · 20%", "12 / 20", "1 interrupt and 1 Shield Slam dispel across the run."),
   ("Tempo &amp; Tank-Spec Output · 20%", "16 / 20", "104.1 DPS = -24.5% vs the 137.79 Prot tank median; 43.49% active, highest among non-healers.")]},
 opener="“<strong>Nvek Josben</strong>, you anchored all four boss kills and soaked 33.12% of group damage at 55.09% mitigation with just 2 deaths — both on full-group wipes. Your Zazzik Tank Index is <strong>69/100 (C+)</strong>: sturdy, but 16 Melee deaths among your raid, one interrupt, and -24.5% tank output mean threat and caster control need work.”",
 pb=pb([("228.9 DPS", "820.6 DTPS · 5.80% mit. vs magic burst"), ("163.5 DPS", "55.54% mit."), ("222.3 DPS", "46.44% mit."), ("109.1 DPS", "died 56:36 Melee on wipe")]),
 well=[("Durable boss anchor:", "55.09% overall mitigation and both deaths came during full-group wipes."),
       ("Best non-healer active time (43.49%):", "228.9 DPS on Emberseer and 222.3 on The Beast kept threat moving."),
       ("Clean Shield Slam dispel:", "1 Shield Slam dispel plus 1 interrupt.")],
 fixes=[("Call &amp; lock down multi-mob threat early:", "Melee caused 16 of 27 deaths. Use +80% Defensive Stance threat, Defensive Thunder Clap, and baseline Tactical Mastery, and coordinate guard assignments on Drakkisath."),
        ("Use Shield Bash &amp; Pummel more actively:", "Only 1 interrupt while the group took 42.2k Shadow Bolt and 62.8k Fire Nova damage."),
        ("Use Forever's 15-minute Shield Wall on nasty packs:", "Shield Wall is decoupled from Recklessness/Retaliation in Forever.")])
add(name="Sjock Sparkypants", spec="Restoration Shaman (0/10/41)", role="HEALER", ilvl="ilvl 60", overall="C+",
 grades={"output": ("A-", "+4.1%"), "uptime": ("B+", ""), "surv": ("D", ""), "util": ("C", ""), "cons": ("N/A", "not graded")},
 highlight="#1 healer (+4.1%), 33.4% overheal; 0 dispels; 3 deaths",
 strip=[("Output vs Median", ("A-", "+4.1% · 33.4% OH")), ("Uptime &amp; Pace", ("B+", "55.89% active")), ("Survivability", ("D", "3 deaths")), ("Utility (Kicks/Disp.)", ("C", "2 kicks · 0 disp!")), DUN_CONS],
 opener="“<strong>Sjock Sparkypants</strong>, you were the #1 healer and beat the Resto Shaman median by <strong>+4.1%</strong> with a clean 33.42% overheal — good ledger work! Then you died three times, twice within two minutes (10:23 Melee, 12:26 Shield Charge), and logged ZERO dispels. Healers on the floor heal nobody.”",
 pb=pb([("750.6 HPS", "#1 · 8.47% OH"), ("308.8 HPS", "#1 · 49.37% OH"), ("518.8 HPS", "#1 · 20.82% OH"), ("298.6 HPS", "13.90% OH · died 56:22 Melee on wipe")]),
 well=[("Beat the Resto Shaman median (+4.1%) with 33.42% overheal:", "Top healer (614.4k) without wasting half your mana."),
       ("Actually kicked spells (2 Earth Shocks):", "One of the few who remembered interrupts exist.")],
 fixes=[("Three deaths — two within 2 minutes:", "Stay at max range, drop Earthbind / Stoneclaw, and stop letting cleave chew through your mail."),
        ("ZERO dispels across 62 minutes:", "Purge magic buffs and cure poisons/diseases on sight."),
        ("Keep Windfury + Poison/Stone stacking rolling for melee:", "Forever's Windfury group buff stacks with weapon enhancements.")])
add(name="Sylvie Stormrider", spec="Restoration Druid (5/0/46)", role="HEALER", ilvl="ilvl 57–61", overall="C-",
 grades={"output": ("C-", "-20.3%"), "uptime": ("A-", ""), "surv": ("C-", ""), "util": ("—*", ""), "cons": ("N/A", "not graded")},
 highlight="#1 active time (61.05%); #1 healer on Drakkisath; 53.5% overheal",
 strip=[("Output vs Median", ("C-", "-20.3% · 53.5% OH")), ("Uptime &amp; Pace", ("A-", "61.05% — #1 act.!") ), ("Survivability", ("C-", "2 Melee deaths")), ("Utility (Kicks/Disp.)", ("—*", "4 dispels (player report)")), DUN_CONS],
 opener="“<strong>Sylvie Stormrider</strong>, you led the group in active time (61.05%) and topped healing on Drakkisath (337.2 HPS), and you handled all 4 curse dispels solo. But 149.2 HPS is <strong>-20.3%</strong> under the Resto Druid median with <strong>53.50% overheal</strong>, and two Melee deaths put you on the floor. Stop watering the flagstones!”",
 pb=pb([("731.6 HPS", "30.72% OH"), ("139.7 HPS", "62.91% OH"), ("512.8 HPS", "26.98% OH"), ("337.2 HPS", "#1 healer · died 56:51 Melee on wipe")]),
 well=[("#1 active time in the group (61.05%):", "Kept casting through the clear."),
       ("Handled all 4 curse dispels solo:", "3 of 7 Veil of Shadow and 1 of 3 Curse of Thorns."),
       ("#1 healer on Drakkisath (337.2 HPS):", "Clean 23.79% overheal on the final boss.")],
 fixes=[("Trim the 53.50% overheal:", "Bloom adds some overheal naturally, but over half your healing landed on full bars."),
        ("Two Melee deaths:", "Hold max range and use Barkskin when melee come for you."),
        ("Keep dispels rolling:", "Four dispellers logged 0 dispels — keep covering curses.")])

if __name__ == "__main__":
    build(RUN)
