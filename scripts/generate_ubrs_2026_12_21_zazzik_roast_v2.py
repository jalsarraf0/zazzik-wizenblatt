#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — UBRS, Mon Dec 21, 2026 (WCL Forever htjkBm6fKW2JFVZ7).
Rebuilt from the archived Dec 21 generator's verified numbers (no re-scrape). Changes vs the archived PDF:
Loot Goblin category/award removed, Tank Index added for Nvek, Per-Boss Synopsis page added,
potion commentary removed (UBRS is not a normal raid), Aludra's mid-run spec change noted for fairness.
Lumbro Jack was not in this run."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
B = "<span class='best'>"
W = "<span class='worst'>"
E = "</span>"

def pb(vals, notes):
    labels = ["Pyroguard Emberseer", "Solakar Flamewreath", "Warchief Rend &amp; Gyth", "The Beast", "Drakkisath (wipe @ 15%)", "Drakkisath (kill)"]
    out = []
    for i, l in enumerate(labels):
        v, rank = vals[i]
        out.append((l, [v, rank], notes[i] if i < len(notes) else "", "wipe" if i == 4 else ""))
    return out

RUN = {
 "pdf_path": f"{OUT}/ubrs-2026-12-21-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/ubrs-2026-12-21-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — UBRS (Dec 21, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE AUDIT · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's UBRS Performance Audit",
 "subtitle": "Mon, Dec 21, 2026 · 10:30 PM CT · Upper Blackrock Spire (10-Man) · Warcraft Logs Forever htjkBm6fKW2JFVZ7 · Tonight's Run Only",
 "short_name": "UBRS, Dec 21, 2026",
 "player_eyebrow": "UBRS 10-MAN · DEC 21, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · UBRS (Dec 21, 2026) · Report htjkBm6fKW2JFVZ7",
 "cards": [
  ("accent-navy", "Clear Time &amp; Pulls", "54:26", "61 pulls · avg ilvl 59.30 · 10 players"),
  ("accent-green", "Bosses Killed", "5 / 5", "1 Drakkisath wipe (15%) · 0 deaths on kill"),
  ("accent-red", "Deaths", "14 Deaths", "10 on the Drakkisath wipe · Sorry died twice"),
  ("accent-amber", "Consumables", "Not Graded", "UBRS is not a normal raid · no potion penalties"),
 ],
 "cover_roast": "“Listen up, you gold-bleeding mercenaries! Upper Blackrock Spire fell in <strong>54:26</strong> across 61 pulls, but not before Drakkisath sent all ten of you to the Spirit Healer at 15%. <strong>Gördan Cole</strong> carried the ledger at <strong>314.8 DPS (+30.0%)</strong> and <strong>Sorry Apslar</strong> bounced back from two wipe deaths to top the Drakkisath kill. <strong>Nvek Josben</strong> held the shield all night (Tank Index <strong>73 · C+</strong>), while <strong>Kaze Moonstalker</strong> somehow posted <strong>25.8 DPS</strong> on the final kill without dying. And Zazzik's books note that <strong>Aludra Vashai</strong> changed specs during this run, so her second-half numbers are read with that in mind. Flip to Page 2 for the Boss-by-Boss MVPs &amp; Ball Droppers, then read your own repair bill.”",
 "table_title": "Full Roster Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output vs<br>Median"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Exec"), ("surv", "Surviv-<br>ability"), ("util", "Utility")],
 "swap_note": "<strong>Spec &amp; Role Notes (Graded Against the Role Played):</strong> <strong>Nvek Josben</strong> was the sole Protection Warrior tank on every pull. <strong>Aludra Vashai</strong> changed specs during this run (confirmed); the archived log extract records her as Fury Warrior and does not itemize which pulls were played in which spec, so her second-half collapse (The Beast 225.7, Drakkisath 136.9 / 161.2) is <em>not</em> treated as pure Fury under-performance. Lumbro Jack was not in this run.",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> Live Warcraft Logs Forever 2-week 50th-percentile UBRS medians for each player's spec (tank DPS median for the tank, HPS for healers; WCL Forever has no ilvl bracket), so each ilvl is shown next to its delta. Consumables are not graded: UBRS does not count as a normal raid and potions are expensive. Tonight's Dec 21 UBRS run only.",
 "cons_title": "Consumables — Not Graded (UBRS)",
 "cons_text": "UBRS does not count as a normal raid and potions are expensive, so nobody is graded, roasted, or penalized for potions or consumables in this report. Consumable grading (90% buff consumables / 10% potions) is reserved for actual raids.",
 "boss_note": "Kill speed vs median: Warcraft Logs Forever median kill times were not captured in the archived data for this run, so no speed comparison is made. Durations are the verified pull lengths from the archived boss ledger.",
 "pb_cols": ["Output", "Boss Rank / Note"],
 "pb_note": "Boss columns: Emberseer, Solakar, Rend &amp; Gyth, The Beast, Drakkisath wipe (Pull 60), Drakkisath kill (Pull 61). Whole-run output is compared with the WCL Forever 50th-percentile median for the player's spec.",
 "bosses": [
  {"boss": "Pyroguard Emberseer", "result": "KILL", "dur": "0:25", "story": "Clean melt (Pull 14) after a 0:03 Emberseer reset on Pull 12. Aludra peaked at #1 DPS (533.3) and Sylvie led healing (446.7 HPS).",
   "mvp": "<strong>Aludra Vashai</strong> — #1 DPS at 533.3 on the opener.", "dropper": "<strong>Pull 12 reset</strong> — a 0:03 Emberseer reset burned a pull before the clean kill; no player deaths recorded."},
  {"boss": "Solakar Flamewreath", "result": "KILL", "dur": "0:16", "story": "A 16-second mugging (Pull 28). Sorry exploded for 689.3 DPS (#1) and Kaze hit 546.5 DPS (#2).",
   "mvp": "<strong>Sorry Apslar</strong> — 689.3 DPS, #1 on the fight.", "dropper": "<strong>Sirena Celese</strong> — 311.8 DPS (#7 DPS) on the burn; no deaths recorded."},
  {"boss": "Warchief Rend &amp; Gyth", "result": "KILL", "dur": "0:48", "story": "Kill (Pull 42) carried by the rogues: Gördan 631.6 and Sorry 588.9. Sirena died at 28:39 to Melee + Corrosive Acid Breath — the only death on a boss kill all night.",
   "mvp": "<strong>Gördan Cole</strong> — #1 DPS at 631.6, with Sorry right behind at 588.9.", "dropper": "<strong>Sirena Celese</strong> — died at 28:39 (Melee + Corrosive Acid Breath), dropping her to 198.1 DPS."},
  {"boss": "The Beast", "result": "KILL", "dur": "1:00", "story": "Zero deaths (Pull 54)! Gördan #1 DPS (624.2), Kaze #2 (464.7), Pill Papa #1 HPS (470.0) plus all 3 of his dispels.",
   "mvp": "<strong>Gördan Cole</strong> — #1 DPS at 624.2.", "dropper": "<strong>Aludra Vashai</strong> — slipped to 225.7 DPS (#7 DPS) as the second half began."},
  {"boss": "General Drakkisath (Pull 60)", "result": "WIPE @ 15%", "dur": "2:03", "speed_kind": "wall", "story": "10 deaths between 46:47 and 48:34. Sorry died twice (46:47 Flamestrike, 48:12 Melee), Nvek ate 30,039 damage before falling to Cleave at 48:26, and Aludra ate Melee + 2x Conflagration. Kaze survived.",
   "mvp": "<strong>Gördan Cole</strong> — #1 DPS at 556.7 on the wipe pull.", "dropper": "<strong>Sorry Apslar</strong> — died twice on the same wipe (46:47 Flamestrike, 48:12 Melee)."},
  {"boss": "General Drakkisath (Pull 61)", "result": "KILL", "dur": "2:14", "story": "0 deaths on the kill! Sorry #1 (455.1), Safto #2 (338.5), Pill Papa #1 HPS (353.8). Kaze logged 25.8 DPS on the kill despite never dying.",
   "mvp": "<strong>Sorry Apslar</strong> — #1 DPS at 455.1 on a deathless kill.", "dropper": "<strong>Kaze Moonstalker</strong> — 25.8 DPS on the 2:14 kill with 0 deaths, after 464.7 on The Beast."},
 ],
 "players": [],
}

P = RUN["players"]
P.append({"name": "Gördan Cole", "spec": "Combat Rogue (16/35/0)", "role": "MELEE", "ilvl": "ilvl 60", "overall": "A+",
 "grades": {"output": ("S-", "+30.0%"), "uptime": ("A", ""), "surv": ("A-", ""), "util": ("A-", "")},
 "highlight": "#1 overall DPS (314.8, +30.0%); #1 DPS on Rend, The Beast &amp; Drakk wipe",
 "strip": [("Output vs Median", ("S-", "+30.0% vs 242.22; #1 overall")), ("Uptime &amp; Execution", ("A", "51.28% active (#1); 3 boss #1s")), ("Survivability", ("A-", "1 death (48:28 Drakk wipe)")), ("Utility", ("A-", "13 Kicks (#2 in raid)"))],
 "opener": "“Finally! A contractor who actually earns his invoice! You walked into Upper Blackrock Spire at ilvl 60, dropped <strong>1.03 million damage (20.19% of the whole 10-man!)</strong>, crushed the WCL Forever Combat Rogue median by <strong>+30.0%</strong>, and led the group in active time. If the rest of these Booty Bay tourists worked half this hard, I'd be retiring to Gadgetzan by Tuesday — just don't explain why your blades cooled off on the actual Drakkisath kill!”",
 "pb": pb([("439.7", "#5 DPS"), ("413.8", "#6 DPS"), (B+"631.6"+E, B+"#1 DPS!"+E), (B+"624.2"+E, B+"#1 DPS!"+E), (B+"556.7"+E, B+"#1 DPS!"+E), ("329.6", "#3 DPS")], ["", "", "", "", "", "Dipped 227 DPS from the wipe pull"]),
 "well": [("Carried 20.19% of the raid's damage:", "314.8 DPS (+30.0% over median) with #1 raid active time (51.28%) and #1 DPS on Rend, The Beast, and the Drakk wipe."),
          ("Out-damaged higher-geared teammates:", "At ilvl 60, you out-damaged the ilvl 63 Hunter by +54.6% and the ilvl 62 Warrior by +113.9%. That's Steamwheedle gold-standard output."),
          ("Reliable caster control &amp; clean trash survival:", "13 interrupts (#2 in raid) and zero deaths outside the 15% Drakkisath wipe.")],
 "fixes": [("Keep your Drakkisath kill tempo matching your wipe tempo (556.7 → 329.6 DPS):", "You torched Drakkisath for 556.7 DPS on Pull 60, then dropped 227 DPS on Pull 61 while Sorry jumped to 455.1. Sync Adrenaline Rush + Blade Flurry onto the add-cleave window and stick on the boss after Conflagration."),
           ("Double-check WoW Forever weapon stacking every pull:", "In WoW Forever 1.60.1, Poisons stack with Sharpening/Weightstones AND Windfury Totem (a group buff). Keep both Poisons and cheap stones rolling while weaving Shank (off-hand Energy generator, cleaves with Blade Flurry) into 5-point finishers."),
           ("Coordinate Expose Armor when Nvek is tanking:", "In Forever, Expose Armor no longer blocks Sunder Armor — both coexist, giving the melee stack free armor shred on high-HP bosses like The Beast and Drakkisath.")]})

P.append({"name": "Sorry Apslar", "spec": "Combat Rogue (17/34/0)", "role": "MELEE", "ilvl": "ilvl 58", "overall": "A-",
 "grades": {"output": ("A", "+19.8%"), "uptime": ("A-", ""), "surv": ("D+", ""), "util": ("A", "")},
 "highlight": "#1 DPS on Solakar (689.3) &amp; Drakk kill (455.1); #1 dispels (6)",
 "strip": [("Output vs Median", ("A", "+19.8% vs 242.22; #2 overall")), ("Uptime &amp; Execution", ("A-", "47.26% active; #1 Solakar/Drakk")), ("Survivability", ("D+", "3 deaths (2 on Drakk wipe!)")), ("Utility", ("A", "9 Kicks + 6 dispels (#1 raid!)"))],
 "opener": "“Look at this bargain-bin assassin! Below-average ilvl 58 gear, yet you ripped <strong>290.1 DPS (+19.8% over median)</strong>, topped Solakar at 689.3 DPS, topped the Drakkisath kill at 455.1 DPS, AND logged the most dispels in the raid (6)! Only one problem, pal: you died THREE times — including TWICE on the same Drakkisath wipe! Do you have a punch card at the Spirit Healer?”",
 "pb": pb([("454.0", "#4 DPS"), (B+"689.3"+E, B+"#1 DPS!"+E), ("588.9", "#2 DPS"), ("409.4", "#3 DPS"), (W+"251.0"+E, W+"2 deaths!"+E), (B+"455.1"+E, B+"#1 DPS!"+E)], ["", "Solakar MVP", "", "", "46:47 Flamestrike · 48:12 Melee", "Drakkisath kill MVP"]),
 "well": [("Elite value from below-average gear:", "At ilvl 58 (below raid average), you delivered 18.60% of raid damage (+19.8% over median) and finished #1 on both Solakar (689.3) and the final Drakkisath kill (455.1)."),
          ("Best all-around Rogue utility in the spire:", "9 Kicks plus 6 logged dispels (#1 in the 10-man) across Solakar, Rend, and both Drakkisath pulls."),
          ("Bounced back hard after the wipe:", "Shook off two wipe deaths to post a deathless, raid-leading 455.1 DPS on Pull 61.")],
 "fixes": [("Stop donating repair gold to fire mechanics (3 deaths = D+ Survivability):", "You ate a 36:09 trash Fire Nova and then died 13 seconds into the Drakkisath wipe (46:47 Flamestrike) before getting rezzed and dying again at 48:12 (Melee). Step out of Flamestrike/Fire Nova and pop Evasion / Vanish before tank-swap chaos hits you!"),
           ("Close the 4% active-time gap to Gördan (47.26% vs 51.28%):", "A lot of that gap was floor time from three deaths. Stay upright, keep Shank and Blade Flurry rolling on cleave pulls, and you're contesting #1 overall."),
           ("Use Forever's weapon-enhancement stacking:", "Keep Poisons + Sharpening/Weightstones running together alongside Safto's Windfury Totem (group buff in Forever) — free, persistent damage on every pull.")]})

P.append({"name": "Pill Papa", "spec": "Holy Priest (22/29/0)", "role": "HEALER", "ilvl": "ilvl 57", "overall": "B+",
 "grades": {"output": ("B+", "-8.5%"), "uptime": ("B+", ""), "surv": ("A-", ""), "util": ("B-", "")},
 "highlight": "#1 healer (48.1% of raid heals) at ilvl 57; led Beast &amp; Drakkisath healing",
 "strip": [("Output vs Median", ("B+", "-8.5% HPS; 48.1% raid heals")), ("Uptime &amp; Execution", ("B+", "49.47% active; 37.1% OH")), ("Survivability", ("A-", "1 death (48:22 Drakk wipe)")), ("Utility", ("B-", "3 dispels (all on The Beast)"))],
 "opener": "“Now here's a healer who respects my overhead! Walking in at ilvl 57 — second-lowest gear in the building — and you still shouldered <strong>48.13% of all raid healing (556.7k)</strong> with a crisp 37.06% overheal while your ilvl 61 co-healer poured 54.3% of hers into overheal! Spread your dispels beyond The Beast and you're billing Cartel executive rates.”",
 "pb": pb([("383.1 HPS", "#2 Heal"), ("219.9 HPS", "#2 Heal"), ("372.7 HPS", "#2 Heal"), (B+"470.0 HPS"+E, B+"#1 Heal!"+E), ("328.0 HPS", "#1 Heal!"), (B+"353.8 HPS"+E, B+"#1 Heal!"+E)], ["", "", "", "3 dispels", "", "0-death kill"]),
 "well": [("Top healer on the three toughest fights:", "Out-healed the ilvl 61 Druid on The Beast (470.0 HPS), the Drakk wipe (328.0), and the 0-death Drakk kill (353.8) — carrying 48.13% of total raid healing."),
          ("Disciplined 37.06% overheal:", "Beat Sylvie's efficiency by 17.3 percentage points of overheal while wearing ilvl 57 gear."),
          ("Spotless trash survival:", "Zero deaths outside the 15% Drakkisath wipe (fell at 48:22 to 3x Melee after the pull collapsed).")],
 "fixes": [("Spread Dispel Magic &amp; Cure Disease beyond The Beast (only 3 dispels in 61 pulls):", "All 3 of your dispels came on The Beast. UBRS packs plenty of magic debuffs — keep Dispel Magic active (Priests cannot dispel Poison in Forever; leave poisons to Sylvie/Sirena/Safto)."),
           ("Use WoW Forever's Holy toolkit on heavy spikes:", "Prayer of Mending (Holy capstone) bounces across Conflagration/cleave damage, Renew stacks, and Power Word: Shield does NOT starve Warrior tanks of Rage in Forever — pre-shield Nvek before Drakkisath bursts!"),
           ("Drop universal Fear Ward on Nvek for The Beast:", "In WoW Forever, Fear Ward is universal to every Priest at lvl 20 — put it on your tank before The Beast's fear so melee uptime never stutters.")]})

P.append({"name": "Safto Zyn", "spec": "Enhancement Shaman (17/34/0)", "role": "MELEE", "ilvl": "ilvl 60", "overall": "B",
 "grades": {"output": ("C+", "-12.5%"), "uptime": ("C+", ""), "surv": ("A-", ""), "util": ("S", "")},
 "highlight": "20 interrupts (#1 raid); #2 DPS on both Drakkisath pulls",
 "strip": [("Output vs Median", ("C+", "-12.5% vs 217.13; #2 Drakk kill")), ("Uptime &amp; Execution", ("C+", "47.03% act; low 12.1 CPM")), ("Survivability", ("A-", "1 death (48:30 Drakk wipe)")), ("Utility", ("S", "20 Kicks (#1 raid!) + 2 dispels"))],
 "opener": "“Twenty interrupts! TWENTY! You practically single-handedly kept Blackrock's casters from turning this spire into a barbecue pit — and you showed up for #2 DPS on the Drakkisath kill (338.5)! That utility saved your ledger, because 12.1 CPM and -12.5% overall DPS at ilvl 60 means your storm-finger was taking coffee breaks!”",
 "pb": pb([(B+"507.1"+E, "#2 DPS"), ("432.1", "#4 DPS"), ("275.8", "#6 DPS"), ("363.5", "#4 DPS"), ("264.9", "#2 DPS"), (B+"338.5"+E, B+"#2 DPS!"+E)], ["", "", "Rend dip", "", "", ""]),
 "well": [("Undisputed Interrupt King of UBRS (S Utility):", "20 interrupts — more than half the rest of the raid combined — plus 2 dispels and group totems."),
          ("Showed up when the final boss mattered:", "#2 DPS on both Drakkisath pulls (264.9 wipe / 338.5 kill) and #2 on Emberseer (507.1), with zero trash deaths."),
          ("Boosted the entire melee stack:", "In WoW Forever, your Windfury Totem is a group buff that stacks with Rogue poisons and Warrior stones — a big hidden driver of Gördan &amp; Sorry's parses.")],
 "fixes": [("Wake up that 12.1 CPM (657 casts in 54:26):", "12.1 casts per minute is near healer tempo, not Enhancement melee! Keep Stormstrike (8s CD) on cooldown, spend Maelstrom Weapon stacks on instant/fast Lightning Bolts, and weave Rage of the Farseer."),
           ("Fix the Rend dip (275.8 DPS) with faster totem resets:", "Use Forever's Call of the Elements (1-second totem GCD) to drop your full bar in one click as bosses shift, and Totemic Recall between pulls for free mana."),
           ("Double-stack weapon imbues + stones:", "In WoW Forever 1.60.1, 60-minute Weapon Imbues stack with Sharpening/Weightstones AND Windfury/Flametongue Totems — free DPS toward green territory.")]})

P.append({"name": "Sirena Celese", "spec": "Retribution Paladin (12/8/31)", "role": "MELEE", "ilvl": "ilvl 56", "overall": "C",
 "grades": {"output": ("C", "-19.6%"), "uptime": ("C-", ""), "surv": ("C-", ""), "util": ("F", "0 Cleanse")},
 "highlight": "Lowest ilvl (56) yet beat ilvl 62 Aludra; died on the Rend kill",
 "strip": [("Output vs Median", ("C", "-19.6% vs 219.72 (lowest ilvl)")), ("Uptime &amp; Execution", ("C-", "43.73% act; died mid-Rend")), ("Survivability", ("C-", "2 deaths (Rend kill + Drakk)")), ("Utility", ("F", "0 Cleanse dispels all night!"))],
 "opener": "“I'll cut you a small Cartel discount: you wore the lowest ilvl in the raid (56) and STILL out-damaged an ilvl 62 Warrior by nearly 30 DPS! Honest budget labor! Now explain how a Paladin — armed with the best three-school Cleanse button in Azeroth — logged ZERO dispels across 61 pulls AND ate the only kill-fight death of the night on Rend!”",
 "pb": pb([(B+"494.8"+E, "#3 DPS"), ("311.8", "#7 DPS"), (W+"198.1"+E, W+"Died 28:39"+E), ("343.3", "#5 DPS"), ("222.0", "#5 DPS"), ("307.6", "#4 DPS")], ["", "", "Melee + Corrosive Acid Breath", "", "", "Deathless"]),
 "well": [("Out-punched your gear bracket:", "At a raid-low ilvl 56, you beat both ilvl 62 Aludra (+29.4 DPS) and ilvl 58 Los Pants (+37.0 DPS) — and peaked at 494.8 DPS on Emberseer."),
          ("Clean bounce-back on the Drakkisath kill:", "Delivered a solid, deathless 307.6 DPS on Pull 61 while keeping steady 16.3 CPM.")],
 "fixes": [("Bind Cleanse (0 dispels = F Utility):", "Paladin Cleanse removes Magic, Poison, AND Disease in one button. Logging 0 dispels across 54 minutes forces your two healers to burn GCDs on trash debuffs."),
           ("Don't stand in front of Gyth's breath (28:39 Rend death):", "You were the only player to die on a boss kill, eating Melee + Corrosive Acid Breath on Rend/Gyth. Stay on Gyth's flank/rear and keep Divine Shield or Lay on Hands (20m CD in Forever) ready."),
           ("Tighten the Forever Ret rotation &amp; uptime (43.73% active):", "In Forever 1.60.1, Judgement does NOT consume your Seal, and Consecration is baseline for trash packs. Push active time from 43.7% toward 50%+.")]})

P.append({"name": "Nvek Josben", "spec": "Protection Warrior (8/9/34)", "role": "TANK", "ilvl": "ilvl 58", "overall": "C+",
 "grades": {"output": ("—", ""), "uptime": ("C+", ""), "surv": ("B+", ""), "util": ("C", "")},
 "highlight": "Sole tank, 61 pulls; Tank Index 73 · C+; 0-death Drakkisath kill",
 "strip": [("Zazzik Tank Index", ("C+", "73/100 · sole tank")), ("Uptime &amp; Execution", ("C+", "48.72% act; 0-death Drakk kill")), ("Survivability", ("B+", "1 death (48:26 Drakk wipe)")), ("Utility", ("C", "4 interrupts · 1 dispel"))],
 "tank_index": {"score": 73, "grade": "C+", "scope": "Sole Tank · All Pulls", "pillars": [
   ("Threat &amp; Boss Control · 30%", "23 / 30", "Held every boss through 5 kills; melee still died on trash pulls and the Drakk wipe."),
   ("Mitigation &amp; Survivability · 30%", "24 / 30", "1 death all night (Cleave at 48:26 on the wipe after 30,039 taken); 0 trash deaths; 0-death Drakk kill."),
   ("Raid Protection &amp; Utility · 20%", "12 / 20", "Only 4 interrupts and 1 dispel across 61 pulls of Blackrock casters."),
   ("Tempo &amp; Tank-Spec Output · 20%", "14 / 20", "89.9 DPS = -34.8% vs the 137.79 Prot tank median; 61 pulls cleared in 54:26.")]},
 "opener": "“You kept the spire moving, cleared 61 pulls in 54:26, and delivered a spotless zero-death Drakkisath kill — so I won't repossess your shield! Your Zazzik Tank Index lands at <strong>73/100 (C+)</strong>: sturdy survival, but 89.9 DPS (-34.8% vs the Forever tank median) and only 4 interrupts mean you're leaving threat and clear speed on the table. More Shield Slams, more kicks, faster gold!”",
 "pb": pb([(B+"212.4"+E, "Clean"), ("206.2", "1 dispel"), (W+"86.8"+E, W+"Low DPS"+E), ("149.9", "0 deaths"), ("143.0", W+"30k taken"+E), ("128.8", B+"0 deaths!"+E)], ["", "", "Rend dip", "", "Fell to Cleave 48:26", ""]),
 "well": [("Zero trash deaths &amp; clean 0-death Drakkisath recovery:", "Solo-tanked 61 pulls at ilvl 58 with only 1 death all night (the 15% Drakk wipe after absorbing 30,039 damage) and locked down Pull 61 cleanly."),
          ("Solid button tempo (48.72% active, 18.5 CPM):", "Stayed engaged on pulls with 1,007 casts — your issue is ability priority, not standing around.")],
 "fixes": [("Press Shield Slam &amp; Revenge on cooldown to close the tank-output gap:", "At 89.9 DPS (and 86.8 on Rend), you're leaving threat and clear speed behind. In WoW Forever, Defensive Stance gives +80% threat and Thunder Clap works in Defensive Stance — weave Shield Slam, Revenge, Thunder Clap, and Sunder aggressively."),
           ("Use Shield Bash / Pummel more than 4 times in 61 pulls:", "Four interrupts across an UBRS full of Blackrock Summoners, Flameweavers, and Pyromancers puts extra strain on Safto and the Rogues."),
           ("Use Forever's 15-minute decoupled Shield Wall on Drakkisath:", "Shield Wall has a 15-minute CD in Forever 1.60.1, and Power Word: Shield does NOT starve your Rage — call for Pill Papa's pre-shield and pop Shield Wall when Conflagration spikes hit.")]})

P.append({"name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "role": "HEALER", "ilvl": "ilvl 61", "overall": "C-",
 "grades": {"output": ("C-", "-20.1%"), "uptime": ("C-", ""), "surv": ("A-", ""), "util": ("B-", "")},
 "highlight": "Led heals on first 3 bosses; 54.3% overheal &amp; raid-low 11.2 CPM",
 "strip": [("Output vs Median", ("C-", "-20.1% HPS; 54.32% overheal!")), ("Uptime &amp; Execution", ("C-", "11.2 CPM (raid-low!)")), ("Survivability", ("A-", "1 death (48:31 Drakk wipe)")), ("Utility", ("B-", "4 dispels (#2 in raid)"))],
 "opener": "“Hey! Do you get paid by the gallon to water Blackrock's flagstones?! You're wearing the 3rd-highest ilvl in the raid (61), yet you finished <strong>-20.1% below the Resto Druid median</strong>, logged the <strong>lowest CPM in the 10-man (11.2)</strong>, and poured <strong>54.32%</strong> of your healing into overheal while ilvl 57 Pill Papa did the heavy lifting on Beast and Drakkisath!”",
 "pb": pb([(B+"446.7 HPS"+E, B+"#1 Heal!"+E), (B+"232.3 HPS"+E, B+"#1 Heal!"+E), (B+"415.8 HPS"+E, B+"#1 Heal!"+E), ("389.9 HPS", "#2 Heal"), ("297.2 HPS", "#2 Heal"), ("327.9 HPS", "#2 Heal")], []),
 "well": [("Strong opening half across the first three bosses:", "Out-healed Pill Papa on Emberseer (446.7 HPS), Solakar (232.3), and Rend (415.8)."),
          ("Active on dispels &amp; clean trash survival:", "4 dispels (#2 in raid) and zero deaths outside the 15% Drakkisath wipe (fell late at 48:31).")],
 "fixes": [("Cut the 54.32% overheal — stop blanketing topped health bars:", "Forever's passive Bloom procs when Rejuvenation/Regrowth expire on full targets, so some overheal is normal — but 54.32% means over half your healing landed on full bars. Save HoTs for active tank/cleave targets and throw Wrath/Moonfire when the raid is full."),
           ("Fix the raid-low 11.2 CPM &amp; late-raid fade (Beast &amp; Drakk):", "608 casts in 54:26 is why ilvl 57 Pill Papa beat you on the hardest bosses. Plant your feet for Wild Growth right as Conflagration/cleave lands."),
           ("Keep Cure/Abolish Poison &amp; Remove Curse rolling on trash:", "4 dispels is a start — keep them rolling so Pill Papa (who can't dispel Poison) never has to heal through ticking debuffs.")]})

P.append({"name": "Kaze Moonstalker", "spec": "Beast Mastery Hunter (31/20/0)", "role": "RANGED", "ilvl": "ilvl 63", "overall": "C-",
 "grades": {"output": ("B-", "+3.0%"), "uptime": ("D-", "25.8 Drakk kill"), "surv": ("S", "0 deaths"), "util": ("D", "")},
 "highlight": "Only deathless player; #2 on Solakar &amp; Beast; 25.8 DPS on Drakk kill",
 "strip": [("Output vs Median", ("B-", "+3.0% overall; strong early")), ("Uptime &amp; Execution", ("D-", "25.8 DPS on Drakk kill")), ("Survivability", ("S", "0 deaths (only deathless!)")), ("Utility", ("D", "0 interrupts · 0 dispels"))],
 "opener": "“Kaze Moonstalker, you walked in wearing the highest ilvl in the 10-man (63!), stayed alive through the whole spire — even surviving the Drakkisath wipe — and then on the actual 2:14 Drakkisath KILL you clocked <strong>25.8 DPS</strong>! Did you shoot him with a wet noodle? At ilvl 63 the Cartel expects receipts, and 25.8 isn't one.”",
 "pb": pb([("413.7", "#6 DPS"), (B+"546.5"+E, B+"#2 DPS!"+E), ("487.9", "#3 DPS"), (B+"464.7"+E, B+"#2 DPS!"+E), ("217.9", "#6 DPS"), (W+"25.8"+E, W+"0 deaths"+E)], ["", "", "", "", "", "Drakk kill Ball Dropper"]),
 "well": [("Only deathless player in the raid (S Survivability):", "0 deaths across 61 pulls — including surviving the 15% Drakkisath wipe when all 9 teammates hit the floor."),
          ("Strong first four bosses:", "#2 DPS on Solakar (546.5) and #2 on The Beast (464.7), plus 487.9 on Rend — finishing +3.0% above the BM Hunter median.")],
 "fixes": [("Explain 25.8 DPS on the 2:14 Drakkisath kill:", "You didn't die! Whatever happened — pet not attacking, Feign Death, or kiting — 25.8 DPS at ilvl 63 on the final boss is the night's biggest leak. Keep Auto Shot and pet uptime rolling even while repositioning."),
           ("Push active time from 43.78% to 50%+ on trash &amp; bosses:", "At ilvl 63, +3.0% over an all-ilvl median leaves gear value on the table. Use Forever's in-combat Traps (30s shared CD) on trash and keep Aimed Shot / Multi-Shot + Bestial Wrath synced."),
           ("Check pet attack macros after every reset:", "In WoW Forever 1.60.1, pets inherit hit from your Ranged Hit — make sure your pet is actually on the boss after every pull reset.")]})

P.append({"name": "Aludra Vashai", "spec": "Fury Warrior (17/34/0) · spec change mid-run", "role": "MELEE", "ilvl": "ilvl 62", "overall": "C-",
 "grades": {"output": ("C-", "see spec note"), "uptime": ("C+", ""), "surv": ("B+", ""), "util": ("C-", "")},
 "highlight": "#1 DPS on Emberseer (533.3) &amp; #1 CPM (23.1); mid-run spec change noted",
 "strip": [("Output vs Median", ("C-", "-34.2% vs Fury median; spec change noted")), ("Uptime &amp; Execution", ("C+", "50.32% act; #1 CPM (23.1!)")), ("Survivability", ("B+", "1 death (48:20 Drakk wipe)")), ("Utility", ("C-", "4 interrupts · 0 dispels"))],
 "opener": "“Aludra Vashai, you pressed buttons faster than anyone in the spire (<strong>23.1 CPM — #1 in raid!</strong>) and opened as the #1 DPS on Emberseer (533.3). Your numbers fell to 136.9 and 161.2 on Drakkisath — but Zazzik's books record that you <strong>changed specs during this run</strong>, so those late fights are not graded as if you were swinging Fury the whole night. Show me the tempo you had on Emberseer, whatever spec you're in!”",
 "pb": pb([(B+"533.3"+E, B+"#1 DPS!"+E), ("455.3", "#3 DPS"), ("279.9", "#5 DPS"), ("225.7", "#7 DPS"), (W+"136.9"+E, "#7 DPS"), (W+"161.2"+E, "#6 DPS")], ["Emberseer MVP", "", "", "", "Melee + 2x Conflagration", ""]),
 "pb_note": "Spec note: Aludra changed specs during this run (confirmed). The archived extract lists her as Fury Warrior and does not record per-pull specs, so boss numbers are shown as logged and not penalized against a mismatched spec median.",
 "well": [("Raid-leading tempo &amp; #1 Emberseer burst:", "#1 CPM in the raid (23.1 / 1,258 casts), #2 active time (50.32%), and #1 DPS on Emberseer (533.3) — zero laziness here."),
          ("Clean trash survival:", "Zero deaths outside the 15% Drakkisath wipe (fell at 48:20 after Melee + 2x Conflagration for 11,610 damage taken).")],
 "fixes": [("Rebuild second-half boss output in whatever spec you swapped to (533.3 Emberseer → 161.2 Drakk kill):", "Stand behind Drakkisath and The Beast, keep your spec's core abilities on cooldown, and cut off-target downtime. If you swapped to a tank spec, your job is threat and mitigation — not Fury damage."),
           ("Use your cooldowns on the bosses that matter:", "In WoW Forever 1.60.1, Recklessness, Retaliation, and Shield Wall no longer share a cooldown — spend the one that fits your spec on The Beast or Drakkisath."),
           ("Use Pummel more than 4 times &amp; stop eating double Conflag:", "Baseline Tactical Mastery lets you Pummel casters without bricking your rotation — and back off if Conflagration targets your melee cluster.")]})

P.append({"name": "Los Pants", "spec": "Shadow Priest (14/3/34)", "role": "RANGED", "ilvl": "ilvl 58", "overall": "D",
 "grades": {"output": ("F", "-37.3%"), "uptime": ("D-", ""), "surv": ("D", ""), "util": ("D-", "")},
 "highlight": "Raid-low 41.28% active &amp; 2 trash deaths; 85.7 VE HPS on Drakk kill",
 "strip": [("Output vs Median", ("F", "-37.3% vs 222.69 (last DPS)")), ("Uptime &amp; Execution", ("D-", "41.28% act (raid-low!)")), ("Survivability", ("D", "3 deaths (2 on trash!)")), ("Utility", ("D-", "1 Silence · 0 dispels · VE"))],
 "opener": "“Someone check if Los Pants actually zoned into Upper Blackrock Spire! <strong>41.28% active time</strong> — dead last in the raid — and 139.6 DPS (-37.3% below the Shadow Priest median), with THREE deaths including two avoidable trash splats at 9:24 and 35:57! Your Vampiric Embrace healed the party for 33.4k (85.7 HPS on the Drakk kill), which is the only reason Zazzik isn't sending you a bill for oxygen!”",
 "pb": pb([("336.3", "VE 2.9 HPS"), (B+"419.7"+E, "VE 11.7 HPS"), ("301.9", "VE 67.8 HPS"), ("279.4", "VE 29.9 HPS"), (W+"226.2"+E, "VE 25.7 HPS"), ("279.7", B+"VE 85.7 HPS"+E)], []),
 "well": [("Meaningful Vampiric Embrace party healing on bosses:", "33.4k VE healing across the run — including 67.8 HPS on Rend and 85.7 HPS on the Drakkisath kill."),
          ("Stayed alive on all 5 boss kills:", "Zero boss-kill deaths; all three deaths were two trash pulls and the 15% Drakk wipe.")],
 "fixes": [("Fix the raid-low 41.28% active time &amp; 12.6 CPM:", "You were idle nearly 60% of the clear! Start casting as soon as Nvek establishes threat, keep Shadow Word: Pain + Devouring Plague rolling, and channel Improved Mind Flay."),
           ("Stop dying on trash (9:24 Melee, 35:57 Fire Blast x2):", "Two trash deaths cost you uptime and repair copper. Watch threat with Fade, pre-shield yourself, and watch Shadow Word: Death backlash."),
           ("Press Dispel Magic &amp; Silence more than once all night:", "0 dispels and 1 interrupt across 61 pulls. A quick Silence or Dispel Magic saves the healers mana.")]})

if __name__ == "__main__":
    build(RUN)
