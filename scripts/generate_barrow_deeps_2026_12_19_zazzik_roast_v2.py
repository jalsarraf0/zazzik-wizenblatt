#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — The Barrow Deeps raid, Sat Dec 19, 2026 (WCL Forever tpVyBHYbRcwXrW4C).
Rebuilt from the archived Dec 19 Individual Player Reports (Elder Tangleclaw + 9 Khalith & Arrax pulls) and the Dec 19
local combat-log report (encounter table incl. the Well of Sorrow wipe, death causes, buff snapshots).
Raid rules: 90% buffs / 10% potions consumable note (honest about what was captured), Zazzik Tank Index for Aludra (MT)
and Nvek (off-tank), no Loot Goblin, Lumbro Jack controller roast."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
LABELS = ["Elder Tangleclaw (KILL · 4:20 · 0 deaths)", "Khalith & Broodweaver Arrax (9 WIPES)", "Overall (10 pulls)"]

def pb(rows, labels=LABELS):
    return [(labels[i], list(r[:-1]), r[-1]) for i, r in enumerate(rows)]

RUN = {
 "pdf_path": f"{OUT}/barrow-deeps-2026-12-19-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/barrow-deeps-2026-12-19-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — The Barrow Deeps (Dec 19, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE AUDIT · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's Barrow Deeps Raid Audit",
 "subtitle": "Sat, Dec 19, 2026 · The Barrow Deeps (10-Man Raid) · Warcraft Logs Forever tpVyBHYbRcwXrW4C · Tonight's Run Only",
 "short_name": "The Barrow Deeps, Dec 19, 2026",
 "player_eyebrow": "BARROW DEEPS 10-MAN RAID · DEC 19, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · The Barrow Deeps (Dec 19, 2026) · Report tpVyBHYbRcwXrW4C",
 "cards": [
  ("accent-navy", "Raid Result", "1 Kill", "Elder Tangleclaw 4:20 · 0 deaths"),
  ("accent-red", "Khalith &amp; Arrax", "9 Wipes", "Best: #7 at Khalith 24.3% / Arrax 24.4%"),
  ("accent-amber", "Well of Sorrow", "1 Wipe", "1:34 · boss left at 74.4% · 13 deaths"),
  ("accent-red", "Repair Bill", "99 Deaths", "Elder + Khalith pulls · 0 interrupts all night"),
 ],
 "cover_roast": "“One kill in eleven pulls?! By the ledgers of Booty Bay, you spent Saturday night renting the Barrow Deeps floor with your faces! <strong>Elder Tangleclaw</strong> fell clean in 4:20, then <strong>Khalith &amp; Broodweaver Arrax</strong> ate nine straight wipes — three of them parked at 24–26% — before the <strong>Well of Sorrow</strong> wiped you at 74.4% in 94 seconds. <strong>Kaze Moonstalker</strong> carried the meter (421.6 DPS incl. pet, 55 parse), <strong>Lumbro Jack</strong> played Swiss-army Druid on a controller, and the raid landed only 97 of 522 Ruinous Blight dispels. Aludra held the shield (Tank Index <strong>70 · C+</strong>) while Nvek logged 0 Taunts on Khalith. Flip to Page 2 for the Boss-by-Boss MVPs &amp; Ball Droppers.”",
 "table_title": "Raid Scorecard — Output (WCL Parse), Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output<br>(WCL Parse)"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Active"), ("surv", "Surviv-<br>ability"), ("util", "Utility<br>(Dispels)"), ("cons", "Raid<br>Consumables")],
 "swap_note": "<strong>Roles &amp; spec notes:</strong> Aludra Vashai main-tanked as Protection Warrior. Nvek Josben off-tanked Elder Tangleclaw's Raging Rumblers in Defensive Stance, then played Fury/Berserker DPS on the Khalith pulls (e.g. Bloodthirst 20, Whirlwind 19 on #5) — he is graded as an off-tank on Elder and as Fury DPS on Khalith. Gördan Cole played Combat/Subtlety (Death Mark) and Daemon Grimveil switched Arcane (Elder) to Frost (Khalith).",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> The archived Dec 19 data records each player's Warcraft Logs parse percentile, not spec median DPS/HPS, so Output is graded on the WCL parse. Tonight's Dec 19 Barrow Deeps raid only. Player pages use the Dec 19 Individual Player Reports (Elder + 9 Khalith pulls, 1,908.9s, 99 deaths); the Well of Sorrow wipe is covered on Page 2 from the Dec 19 combat-log report.",
 "cons_title": "Raid Consumables — 90% Buffs / 10% Potions (Partial Data)",
 "cons_text": "<strong>What was captured:</strong> pull-buff snapshots for Elder, Khalith #1, Khalith #5 and the Well (flasks, elixirs, Firewater, Distilled Wisdom) plus logged potion/rune casts. <strong>What was not:</strong> full per-pull Buffs/Casts/Healing/Resources tables, so no player gets a numeric consumable grade and nobody is marked down for missing data. Captured: Flask of the Titans on Aludra, Nvek, Gördan, Moorgun; Sorry Flask of Natural Precision; Lumbro, Sylvie, Kaze Flask of Distilled Wisdom; Pill no Flask. Healing Potion casts logged for Aludra (2), Nvek, Gördan (2), Sorry, Kaze; Demonic Runes for Pill and Kaze; Nvek 1 Greater Stoneshield; Daemon 4 Powerful Anti-Venoms.",
 "boss_note": "Kill speed vs median: Warcraft Logs Forever median kill times were not captured in the archived Dec 19 data, so no speed comparison is made. Khalith end % is Khalith's own health; 'deaths' count death events (some players died twice via Rebirth/resurrection).",
 "pb_cols": ["Output", "Damage Taken", "Deaths"],
 "pb_note": "Per-pull and overall numbers from the Dec 19 Individual Player Reports. Hunter DPS includes pet damage. Well of Sorrow per-player numbers were not itemized in the archived player reports.",
 "bosses": [
  {"boss": "Elder Tangleclaw", "result": "KILL", "dur": "4:20", "speed_kind": "fast", "tanks": "Aludra MT (85 boss melee) · Nvek OT rumblers",
   "story": "Clean one-shot, 0 deaths. All 12 totems destroyed (Fire → Wind → Water → Earth), rumblers held by Nvek, and Aludra soaked every boss swing (73,889 over 85 hits).",
   "mvp": "<strong>Gördan Cole</strong> — 120.0k / 462.3 DPS, #1 in the raid on Elder, split 52.9% boss / 47.1% totems &amp; adds.",
   "dropper": "<strong>Sylvie Stormrider</strong> — 9,132 Chain Lightning (5 hits, highest in raid) from standing near Pill, plus 41.6% Elder overheal."},
  {"boss": "Khalith &amp; Arrax #1–#4", "result": "4 WIPES", "dur": "1:13 · 2:06 · 2:54 · 2:21", "speed_kind": "wall", "tanks": "Aludra on Arrax · Nvek Fury DPS",
   "story": "Learning pulls that ended at Khalith 93.0%, 96.0%, 72.2% and 78.3%. Deaths came mostly from Ruinous Blight (#1: 5, #2: 6) and Arrax melee; on #4 Kaze died at 13.5s to a 5,064 Dreadful Pierce after pulling early aggro.",
   "mvp": "<strong>Moorgun Freeman</strong> — topped raid boss damage on #1 (24.9k) and #2 (38.5k).",
   "dropper": "<strong>Pill Papa</strong> — Fixated at 1.0s on #1 and died first at 21.1s after only 338 healing."},
  {"boss": "Khalith &amp; Arrax #5–#7", "result": "3 WIPES (26.1% / 25.6% / 24.3%)", "dur": "4:27 · 4:17 · 4:14", "speed_kind": "wall", "tanks": "Aludra on Arrax · Nvek Fury DPS · 0 Nvek Taunts",
   "story": "The closest pulls of the night, all ~4-minute fights ending with both spiders near a quarter health. On #5 Gördan drank Mongoose and Firewater after the pull, dealt 0 damage and died to Blight at 76.4s. Druid cleansing stalled: Sylvie 3 / 0 / 0 Abolish Poison and Lumbro 5 / 0 / 1 Cure Poison on #5–#7.",
   "mvp": "<strong>Sylvie Stormrider</strong> — 134.1k healing (502.1 HPS) on #5 and 144.7k on #6; Kaze's pet added 50.7k on #6.",
   "dropper": "<strong>Gördan Cole</strong> — 0 damage on #5 after mid-pull buffing, dead at 76.4s on a 26.1% wipe."},
  {"boss": "Khalith &amp; Arrax #8–#9", "result": "2 WIPES (49.1% / 47.2%)", "dur": "3:13 · 2:45", "speed_kind": "wall", "tanks": "Aludra on Arrax · Nvek Fury DPS",
   "story": "Regression pulls. On #8 Aludra died at 150.8s after moving off a 106.1s Fixate, Gördan died to Dreadful Pierce 2.1s later, and 9 of 12 death events were Arrax melee. On #8 Gördan put 100% of his damage on Arrax and 0 on Khalith, skewing the split to 49.1% / 27.8%.",
   "mvp": "<strong>Gördan Cole</strong> — 89.9k on #8 (466.1 DPS, 20 parse) and 81.9k on #9 (496.0 DPS).",
   "dropper": "<strong>Nvek Josben</strong> — 0 Taunts and 0 Shield Blocks across all 9 Khalith wipes, so nobody covered Arrax when Aludra fell."},
  {"boss": "Well of Sorrow", "result": "WIPE @ 74.4%", "dur": "1:34", "speed_kind": "wall", "tanks": "Tank assignments not itemized in the archived data",
   "story": "The night's only Well pull (23:01:07) wiped in 93.7s with 13 death events. Sylvie died first at 36.0s to Corrupted Tear melee, both healers were down before Aludra fell at 64s, and the Well cast Power Overwhelming 3 times. Three Corrupted Tears died.",
   "mvp": "<strong>Not determinable</strong> — per-player output for this pull was not itemized in the archived Dec 19 data.",
   "dropper": "<strong>Sylvie Stormrider</strong> — first death of the pull at 36.0s (Corrupted Tear melee), leaving the raid on one healer."},
 ],
 "players": [],
}
P = RUN["players"]
def add(**kw): P.append(kw)
RC = ("Raid Consumables",)

add(name="Aludra Vashai", spec="Protection Warrior (11/8/32)", role="TANK", ilvl="ilvl 61", overall="B-",
 grades={"output": ("—", ""), "uptime": ("A-", "83.66% active"), "surv": ("C", "9 deaths · Khalith"), "util": ("C+", "Demo 49.6% · TC 93.2%"), "cons": ("—", "Flask + full tank suite")},
 tank_index={"score": 70, "grade": "C+", "scope": "Main Tank · Elder kill + Khalith wipes", "pillars": [
   ("Threat &amp; Boss Control · 30%", "21 / 30", "Took every Elder boss swing (85 hits); on Khalith, Fixate handoffs with Nvek never happened and Arrax melee caused 49 of 99 Khalith deaths."),
   ("Mitigation &amp; Survivability · 30%", "21 / 30", "60.32% WCL mitigation, 42 Shield Blocks, Last Stand &amp; Shield Wall on Elder; died on all 9 Khalith pulls (7 melee, 2 Pierce)."),
   ("Raid Protection &amp; Utility · 20%", "13 / 20", "Thunder Clap 93.18%, but Demo Shout only 49.57% and Battle Shout 46.41% on Khalith #6."),
   ("Tempo &amp; Tank-Spec Output · 20%", "15 / 20", "Credited for high-tempo tanking; 83.66% active, 251.2 DPS on Elder, 185.1 DPS overall (19 parse).")]},
 highlight="Main tank; Tank Index 70 · C+; 769.3k taken (36.9%), 60.3% mitigation; 0 deaths on Elder",
 strip=[("Output (Tank)", ("—", "185.1 DPS · 19 parse")), ("Uptime &amp; Pace", ("A-", "83.66% active")), ("Survivability", ("C", "9 Khalith deaths")), ("Utility (Shouts)", ("C+", "Demo 49.6% on #6")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Aludra Vashai</strong>, you soaked 769.3k damage (36.91% of the raid) at 60.32% mitigation and tanked Elder Tangleclaw without a scratch — high-tempo tanking, noted! Your Zazzik Tank Index is <strong>70/100 (C+)</strong>: nine Khalith deaths, Demo Shout at 49.57%, and no Fixate handoff plan with Nvek kept the spiders alive.”",
 pb=pb([("251.2 DPS", "81.5k", "0"), ("288.1k boss dmg over 9 pulls", "687.7k (peaks 119.0k #6)", "9"), ("185.1 DPS · 19 parse", "769.3k · 403.0 DTPS", "9")]),
 well=[("Textbook Elder Tangleclaw tanking:", "Took all 85 boss melee swings, rolled 42 Shield Blocks, 27 Thunder Claps, Last Stand and Shield Wall, 0 deaths."),
       ("High-tempo tanking on the deep Khalith pulls:", "On #6 kept 95.95% Sunder, 93.18% Thunder Clap and 55.97% Shield Block with 81 Heroic Strikes."),
       ("Smart cooldown and buff discipline:", "Last Stand on Khalith #3–#9, Shield Wall on #5 and #7, Flask of the Titans on every snapshot.")],
 fixes=[("Push Demoralizing Shout &amp; Battle Shout toward 100%:", "On Khalith #6 Demo Shout was 49.57% and Battle Shout 46.41% while Arrax melee dealt 71.0k."),
        ("Call Fixates so Nvek can Taunt Arrax:", "On #8 moving after a 106.1s Fixate led to a 150.8s death; Fixate hit you 3× on #9 before a 117.1s death."),
        ("Refresh Brute Force / Gift of Arthas and use Greater Stoneshield:", "Both buffs dropped by Khalith #5 and 0 Stoneshield Potions were used all night.")])

add(name="Nvek Josben", spec="Protection / Fury Warrior", role="TANK", ilvl="ilvl 57–58", overall="C-",
 grades={"output": ("D", "6 parse"), "uptime": ("B", "80.82% active"), "surv": ("C", "9 deaths"), "util": ("C-", "Hamstring · 0 Taunts on Khalith"), "cons": ("—", "Flask of the Titans")},
 tank_index={"score": 58, "grade": "C-", "scope": "Off-Tank · Elder rumblers (Fury DPS on Khalith)", "pillars": [
   ("Threat &amp; Boss Control · 30%", "15 / 30", "Held rumblers on Elder (111 melee hits); cast 0 Taunts across all 9 Khalith wipes when Aludra died or kited Fixates."),
   ("Mitigation &amp; Survivability · 30%", "19 / 30", "18.07% WCL mitigation overall; Shield Block 21 on Elder, 0 on Khalith; 9 Khalith deaths."),
   ("Raid Protection &amp; Utility · 20%", "13 / 20", "Hamstring on Khalith (23 on #3, 8 on #6) slowed Fixate chases; rumblers still hit Sylvie 17 times."),
   ("Tempo &amp; Tank-Spec Output · 20%", "11 / 20", "80.82% active; 160.1 DPS (6 parse); 59 misses on #5 and 52 on #7.")]},
 highlight="Elder off-tank (rumblers); Fury DPS on Khalith; 0 Taunts on Khalith; 6 parse",
 strip=[("Output (WCL Parse)", ("D", "6 parse · 160.1 DPS")), ("Uptime &amp; Pace", ("B", "80.82% active")), ("Survivability", ("C", "9 deaths")), ("Utility", ("C-", "0 Khalith Taunts")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Nvek Josben</strong>, you parked the Raging Rumblers on Elder like a professional bouncer, then on Khalith you swapped to Berserker and logged <strong>0 Taunts</strong> across nine wipes while Arrax chewed through the raid. Off-tank Tank Index <strong>58/100 (C-)</strong> on Elder; as Fury DPS your 6 parse is a clearance-bin receipt.”",
 pb=pb([("159.8 DPS · 41.5k", "12.9k", "0"), ("261.4k boss dmg · peaks 55.6k #5", "189.0k overall", "9"), ("160.1 DPS · 6 parse", "189.0k · 99.0 DTPS", "9")]),
 well=[("Locked down Elder's adds:", "Defensive Stance on the rumblers, 111 melee hits absorbed, Shield Block 21, Challenging Shout, Last Stand, Shield Wall, Greater Stoneshield."),
       ("Hamstring support on Khalith:", "Slowed Fixate chases (23 casts on #3, 8 on #6, 5 on #7)."),
       ("Self-sustain:", "30.3k self-healing, 3rd in raid healing, plus Flask of the Titans on snapshots.")],
 fixes=[("Taunt Arrax when Aludra dies or kites a Fixate:", "0 Taunts and 0 Shield Blocks on all 9 Khalith wipes; Tactical Mastery is baseline in Forever, so macro Defensive Stance + Taunt."),
        ("Fix Hit &amp; Expertise:", "59 misses on #5 and 52 on #7; aim for 8% special hit and the dodge cap from behind."),
        ("Snap loose rumblers off the healers:", "Rumblers hit Sylvie 17 times (4,643) on Elder.")])

add(name="Gördan Cole", spec="Combat / Subtlety Rogue (Death Mark)", role="MELEE", ilvl="ilvl 60", overall="C+",
 grades={"output": ("C-", "13 parse"), "uptime": ("D+", "67.05% active"), "surv": ("C-", "10 deaths"), "util": ("D", "0 Crippling · 0 dispels"), "cons": ("—", "Flask, Firewater, Juju")},
 highlight="Top non-pet damage (579.1k); #1 on Elder; 0 dmg on Khalith #5 (mid-pull buffing)",
 strip=[("Output (WCL Parse)", ("C-", "13 parse · 303.4 DPS")), ("Uptime &amp; Pace", ("D+", "67.05% active")), ("Survivability", ("C-", "10 Khalith deaths")), ("Utility", ("D", "0 dispels")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Gördan Cole</strong>, top non-pet damage (579.1k) and the least damage taken in the raid (109.7k) — then on Khalith #5, a 26.1% wipe, you stopped to drink Mongoose and Firewater mid-pull, did <strong>0 damage</strong> and died at 76.4s. Pre-buff before the countdown, friend!”",
 pb=pb([("462.3 DPS · 120.0k (#1)", "4.6k", "0"), ("452.2k boss dmg · 0 on #5", "109.7k overall", "10"), ("303.4 DPS · 13 parse", "109.7k · 57.5 DTPS", "10")]),
 well=[("Led the raid on Elder Tangleclaw:", "120.0k / 462.3 DPS, clean split between boss and totems/adds, 0 Chain Lightning."),
       ("Late-night ceiling:", "Highest Khalith DPS pulls: #8 (466.1) and #9 (496.0)."),
       ("Best damage avoidance:", "Lowest damage taken (57.5 DTPS); Evasion 8, Sprint 9, Feint 5, Vanish 3.")],
 fixes=[("Pre-buff before every pull:", "Mid-pull drinking on #5 cost ~70k–80k damage on a 26.1% wipe."),
        ("Fix Slice and Dice (33.02% uptime):", "Roll SnD, Adrenaline Rush and Blade Flurry on cooldown and weave Shank."),
        ("Run Crippling Poison and balance the split:", "0 Crippling Poison; 100% of #8 damage went to Arrax.")])

add(name="Sorry Apslar", spec="Combat Rogue (17/34/0)", role="MELEE", ilvl="ilvl 55", overall="C",
 grades={"output": ("D+", "8 parse"), "uptime": ("A-", "86.86% active"), "surv": ("C-", "10 deaths"), "util": ("C-", "2 self-dispels"), "cons": ("—", "Flask of Natural Precision")},
 highlight="#1 non-pet boss damage (518.4k) at lowest ilvl (55); 86.86% active",
 strip=[("Output (WCL Parse)", ("D+", "8 parse · 300.9 DPS")), ("Uptime &amp; Pace", ("A-", "86.86% active")), ("Survivability", ("C-", "10 Khalith deaths")), ("Utility", ("C-", "2 self-dispels")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Sorry Apslar</strong>, lowest gear in the raid (ilvl 55) and still <strong>#1 in non-pet boss damage</strong> (518.4k) with the best melee uptime (86.86%)! Shame about the 8 parse and dying to Blight on #1, #5, #7 and #9 with self-cleanses from a ≤level 35 item.”",
 pb=pb([("447.8 DPS · 116.3k", "5.4k", "0"), ("454.2k boss dmg · 77.2k #5", "142.9k overall", "10 (twice on #6)"), ("300.9 DPS · 8 parse", "142.9k · 74.9 DTPS", "10")]),
 well=[("#1 non-pet boss damage:", "518,380 across Elder + Khalith, including #1 boss damage on Elder (64,148)."),
       ("Relentless consistency:", "73k–80k on Khalith #5–#7; 86.86% active, best melee uptime."),
       ("Punched above ilvl 55:", "Out-damaged higher-geared teammates in direct boss damage.")],
 fixes=[("Keep Slice and Dice up &amp; hit rating caps:", "8 SnD on Elder, 5 on Khalith #8, 36 misses on #5."),
        ("Run Crippling Poison on Khalith:", "0 Crippling Poison across all 9 wipes."),
        ("Upgrade self-cleanses:", "Switch to Potent/Powerful Anti-Venom or Potion of Poison Cleansing.")])

add(name="Kaze Moonstalker", spec="Beast Mastery Hunter (31/20/0)", role="RANGED", ilvl="ilvl 63", overall="B+",
 grades={"output": ("A-", "55 parse"), "uptime": ("A", "88.92% active"), "surv": ("D+", "12 deaths"), "util": ("B-", "Frost Traps · 0 FD"), "cons": ("—", "Distilled Wisdom")},
 highlight="Raid DPS leader: 804.9k / 421.6 DPS, 55 parse; 12 Khalith deaths, 0 Feign Death",
 strip=[("Output (WCL Parse)", ("A-", "55 parse · 421.6 DPS")), ("Uptime &amp; Pace", ("A", "88.92% active")), ("Survivability", ("D+", "12 deaths")), ("Utility", ("B-", "In-combat Frost Traps")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Kaze Moonstalker</strong>, undisputed meter king: 804.9k damage, 421.6 DPS, 55 parse, 88.92% active — nearly 36% ahead of the next DPS! Then you pulled Arrax aggro, died 12 times on Khalith and never once pressed Feign Death. Even a pet knows when to play dead.”",
 pb=pb([("308.6 DPS · 95.8k incl. pet", "10.2k", "0"), ("707.3k incl. pet · 130.0k #6", "166.1k overall", "12"), ("421.6 DPS · 55 parse", "166.1k", "12")]),
 well=[("Undisputed raid DPS &amp; uptime leader:", "18.68% raid share, highest parse and active time."),
       ("Huge pet throughput:", "308.7k pet damage; 52.6k on Khalith #7."),
       ("Utility:", "In-combat Frost Traps on #5, #6, #7, #9; Trueshot Aura.")],
 fixes=[("Use Feign Death for Arrax aggro:", "0 Feign Deaths; died at 13.5s on #4 to Dreadful Pierce after early aggro."),
        ("Cut double deaths:", "Died twice on #4, #5 and #8; pre-buff Nature Protection."),
        ("Spread on Elder &amp; pack Anti-Venom:", "6,545 Chain Lightning on Elder; 24.7k Blight with 0 cleanses on #5.")])

add(name="Moorgun Freeman", spec="Marksmanship Hunter (7/39/5)", role="RANGED", ilvl="ilvl 61", overall="C",
 grades={"output": ("C", "18 parse"), "uptime": ("A-", "87.47% active"), "surv": ("D", "13 deaths"), "util": ("B-", "Traps · Concussive"), "cons": ("—", "Flask of the Titans")},
 highlight="#2 raid damage (592.3k); most deaths in the raid (13); 0 Feign Death",
 strip=[("Output (WCL Parse)", ("C", "18 parse · 310.3 DPS")), ("Uptime &amp; Pace", ("A-", "87.47% active")), ("Survivability", ("D", "13 deaths")), ("Utility", ("B-", "Frost/Freezing Traps")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Moorgun Freeman</strong>, #2 in raid damage (592.3k) with 87.47% active time — and the most deaths in the raid (13), dying twice on four Khalith pulls with 0 Feign Deaths. You also walked into Khalith #6 with Aspect of the Pack on. Dazed is not a DPS cooldown.”",
 pb=pb([("275.8 DPS · 71.6k", "8.7k", "0"), ("516.2k incl. pet · topped #1, #2", "144.1k overall", "13"), ("310.3 DPS · 18 parse", "144.1k · 75.5 DTPS", "13")]),
 well=[("#2 raid damage &amp; active time:", "13.75% share; carried early Khalith #1 (24.9k) and #2 (38.5k)."),
       ("Slow utility:", "Frost Traps, Freezing Trap and Concussive Shot for Fixate kiting."),
       ("Clean Elder positioning:", "Only 2 Chain Lightning hits, lowest among ranged/healers.")],
 fixes=[("Cut the 13 deaths:", "Use Feign Death against Arrax aggro and defensive potions."),
        ("Drop Aspect of the Pack on pull:", "Active from the pull on Khalith #6 — a daze hazard while kiting."),
        ("Align pet state with Lone Wolf:", "0 pet damage on Elder and Khalith #7.")])

add(name="Lumbro Jack", spec="Feral Druid (9/32/10)", role="MELEE", ilvl="ilvl 60", overall="B",
 grades={"output": ("B-", "29 parse"), "uptime": ("B", "78.57% active"), "surv": ("C", "9 deaths"), "util": ("A-", "27 dispels · 38.2k healing"), "cons": ("—", "Distilled Wisdom")},
 highlight="Controller Druid: #2 parse (29), #1 Khalith melee boss damage, 27 dispels, 38.2k off-healing",
 strip=[("Output (WCL Parse)", ("B-", "29 parse · 290.6 DPS")), ("Uptime &amp; Pace", ("B", "78.57% active")), ("Survivability", ("C", "9 deaths")), ("Utility (Dispels)", ("A-", "27 Cure Poison")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Lumbro Jack</strong>, you play World of Warcraft on a CONTROLLER — a thumbstick contraption like a gnomish arcade toy — and yet you finished #2 in parse (29), #1 in Khalith melee boss damage (456.6k), and pitched in 27 dispels plus 38.2k off-healing. Impressive for someone steering a cat with analog sticks! Then Cure Poison stopped at 61.6s on #5 and fell to 0 on #6.”",
 pb=pb([("356.9 DPS · 92.6k", "3.1k (lowest)", "0"), ("456.6k boss dmg (#1 melee)", "136.0k overall", "9"), ("290.6 DPS · 29 parse", "136.0k · 71.2 DTPS", "9")]),
 well=[("Elite hybrid value:", "#2 parse, 27 Cure Poison dispels (28% of raid total), 38.2k off-healing at 2.53% overheal."),
       ("Cleanest Elder survival:", "Lowest damage taken on Elder (3,077); 0 Chain Lightning, 0 rumblers."),
       ("Clutch support:", "11.7k healing on #7, Rebirth on #6, top melee boss damage over the 9 Khalith pulls.")],
 fixes=[("Put down the controller (standing Zazzik mandate):", "A keyboard and mouse make it easier to keep Cure Poison rolling, shift to Bear, and reposition behind the boss."),
        ("Keep Cure Poison rolling past 60s:", "0 dispels on #6 and 1 on #7; died first in the #5 collapse to Blight."),
        ("Shift more Shreds into the rotation:", "68 Claws vs 2 Shreds on Elder.")])

add(name="Daemon Grimveil", spec="Arcane / Frost Mage", role="RANGED", ilvl="ilvl 59–60", overall="C+",
 grades={"output": ("C", "19 parse"), "uptime": ("C", "73.90% active"), "surv": ("C", "9 deaths"), "util": ("B", "4 Anti-Venoms · webs"), "cons": ("—", "Partial data")},
 highlight="Smart Arcane→Frost swap; 4 Powerful Anti-Venoms; broke Coiled Gallows webs on #2",
 strip=[("Output (WCL Parse)", ("C", "19 parse · 283.5 DPS")), ("Uptime &amp; Pace", ("C", "73.90% active")), ("Survivability", ("C", "9 deaths")), ("Utility", ("B", "4 self-cleanses")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Daemon Grimveil</strong>, clever spec swapping — Arcane on Elder (412.6 DPS, #3), Frost slows on Khalith — plus 4 Powerful Anti-Venoms and web-breaking on #2. But 73.90% active time means a quarter of the fight had no cast landing. Frozen feet, friend?”",
 pb=pb([("412.6 DPS · 107.1k (#3)", "12.9k", "0"), ("481.4k boss dmg overall", "117.0k overall", "9"), ("283.5 DPS · 19 parse", "117.0k · 61.3 DTPS", "9")]),
 well=[("Best self-dispel discipline among non-druids:", "4 Powerful Anti-Venoms (#3, #6, #7, #9)."),
       ("Web-breaking on Khalith #2:", "11,056 damage to Coiled Gallows webs."),
       ("Strong Arcane burst:", "412.6 DPS on Elder with Presence of Mind and Arcane Power; 2nd-lowest damage taken.")],
 fixes=[("Raise active casting toward 85%+:", "73.90% active, 2nd-lowest among DPS."),
        ("Spread on Elder:", "7,047 Chain Lightning (4 hits) and trapped in Crushing Waters."),
        ("Anti-Venom on every long pull:", "18.5k Blight with 0 cleanses on #5.")])

add(name="Sylvie Stormrider", spec="Restoration Druid (5/0/46)", role="HEALER", ilvl="ilvl 59–60", overall="B-",
 grades={"output": ("B-", "27 parse"), "uptime": ("B", "Healer"), "surv": ("C", "9 deaths"), "util": ("B+", "64 dispels"), "cons": ("—", "Conflicting mana elixirs")},
 highlight="#1 healer (780.0k, 49.25%) and #1 dispeller (64); cleansing stopped on #5–#7",
 strip=[("Output (WCL Parse)", ("B-", "27 parse · 408.6 HPS")), ("Uptime &amp; Pace", ("B", "Solo-share 49.25%")), ("Survivability", ("C", "9 deaths")), ("Utility (Dispels)", ("B+", "64 Abolish Poison")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Sylvie Stormrider</strong>, nearly half the raid's healing (780.0k, 49.25%) and two-thirds of its cleansing (64 Abolish Poison) — then on the three closest wipes your dispels fell to 3, 0 and 0. You also stacked two Mana Regen elixirs that conflict in Forever. Paying twice for one buff is not goblin math!”",
 pb=pb([("377.6 HPS · 98.0k", "16.3k", "0"), ("682.0k healing · 144.7k #6", "158.1k overall", "9"), ("408.6 HPS · 27 parse", "158.1k · 82.8 DTPS", "9")]),
 well=[("Heavyweight healing:", "Led the raid with 780.0k (408.6 HPS); 502.1 HPS on #5."),
       ("Two-thirds of poison cleansing:", "64 Abolish Poison, incl. 17 on #2 and 13 on #3."),
       ("Cooldown management:", "Innervate, Restore Mana, Serenity on #5; Rebirth on #7.")],
 fixes=[("Never stop Abolish Poison on deep pulls:", "3 casts on #5, 0 on #6, 0 on #7."),
        ("Pick ONE Mana Regen elixir:", "Wicked Regeneration + Greater Mageblood conflict; finish buffing before the pull."),
        ("Spread on Elder &amp; use Barkskin on Khalith:", "9,132 Chain Lightning; 41.6% Elder overheal; 7 of 9 Khalith deaths from melee.")])

add(name="Pill Papa", spec="Holy Priest (22/29/0)", role="HEALER", ilvl="ilvl 47–48", overall="C+",
 grades={"output": ("C", "17 parse"), "uptime": ("B", "Healer"), "surv": ("C-", "9 deaths · 4,147 HP"), "util": ("C", "Class-locked · 0 PW:S on Khalith"), "cons": ("—", "No Flask")},
 highlight="Outhealed Sylvie on 5 of 9 Khalith pulls at ilvl 47–48; 9.76% overheal; no Flask",
 strip=[("Output (WCL Parse)", ("C", "17 parse · 367.1 HPS")), ("Uptime &amp; Pace", ("B", "44.24% share")), ("Survivability", ("C-", "4,147 max HP")), ("Utility", ("C", "PW:S 0 on #5, #9")), ("Raid Consumables", ("—", "Not graded · partial data"))],
 opener="“<strong>Pill Papa</strong>, ilvl 47–48 gear and you still outhealed Sylvie on 5 of 9 Khalith pulls at a razor-sharp 9.76% overheal — the best value-per-copper healer in the raid! But 4,147 max HP with no Flask left you in two-shot range, and you died first on Khalith #1 at 21.1s.”",
 pb=pb([("258.4 HPS · 67.1k", "10.7k", "0"), ("633.6k healing · topped #2, #3, #7, #8, #9", "152.1k overall", "9"), ("367.1 HPS · 17 parse", "152.1k · 79.7 DTPS", "9")]),
 well=[("Incredible efficiency:", "9.76% overall overheal; 3.0% on #3, 3.9% on #7."),
       ("Outhealed a 12-ilvl higher partner:", "Topped Sylvie on Khalith #2, #3, #7, #8 and #9."),
       ("Strong single-target healing:", "Greater Heal 48.6k and Penance 13.8k on #5.")],
 fixes=[("Bring Flask of the Titans &amp; close the HP gap:", "4,147 max HP vs Sylvie's 5,013–5,383."),
        ("Use Power Word: Shield on Khalith:", "0 PW:S on #5 and #9; PW:S is Rage-safe in Forever."),
        ("Survive the opener:", "Pre-shield on pull and react to Fixate immediately.")])

if __name__ == "__main__":
    build(RUN)
