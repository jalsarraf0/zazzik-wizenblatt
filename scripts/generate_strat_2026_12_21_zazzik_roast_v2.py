#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — Verdant UD Stratholme, Mon Dec 21, 2026 (WCL Forever nMdWzBgwJcm7YTvR).
Rebuilt from the archived Dec 21 Stratholme generator's verified numbers. Dungeon: consumables not graded, no potion penalties.
Tank Index for Sirena Celese (Protection Paladin). Lumbro Jack was not in this run."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
LABELS = ["Stonespine", "Anastari (wipe @ 63%)", "Anastari (kill)", "Nerub'enkan", "Maleki the Pallid", "Magistrate Barthilas", "Ramstein the Gorger", "Baron Rivendare"]

def pb(rows):
    # rows: list of (v1, v2, v3, note)
    out = []
    for i, r in enumerate(rows):
        out.append((LABELS[i], list(r[:3]), r[3] if len(r) > 3 else "", "wipe" if i == 1 else ""))
    return out

RUN = {
 "pdf_path": f"{OUT}/stratholme-2026-12-21-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/stratholme-2026-12-21-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — Verdant UD Stratholme (Dec 21, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE AUDIT · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's Stratholme Performance Audit",
 "subtitle": "Mon, Dec 21, 2026 · Verdant UD Stratholme (5-Man) · Warcraft Logs Forever nMdWzBgwJcm7YTvR · Tonight's Run Only",
 "short_name": "Verdant UD Stratholme, Dec 21, 2026",
 "player_eyebrow": "STRATHOLME 5-MAN · DEC 21, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · Stratholme (Dec 21, 2026) · Report nMdWzBgwJcm7YTvR",
 "cards": [
  ("accent-navy", "Clear", "7 / 7 Bosses", "49 pulls · UD side cleared"),
  ("accent-red", "Wipes", "1 Wipe", "Anastari Pull 11 @ 63% · 4 deaths in 22s"),
  ("accent-amber", "Deaths", "5 Deaths", "4 on the Anastari wipe · 1 trash (Nymphia 1:03)"),
  ("accent-green", "Consumables", "Not Graded", "Dungeon · no potion penalties"),
 ],
 "cover_roast": "“Alright, you five-man crew of underpaid contractors! The Undead side of Stratholme is cleared, 7 of 7 bosses, with one ugly Baroness Anastari wipe at 63% where four of you hit the floor in 22 seconds. <strong>Sorry Apslar</strong> led the party on 5 of 7 boss kills and kicked 24 casts, <strong>Pill Papa</strong> solo-healed within 5.3% of the Holy Priest median with 28 dispels, and <strong>Sirena Celese</strong> tanked the lot (Tank Index <strong>70 · C+</strong>) but went down second in the wipe. <strong>Nymphia Wínd</strong> brought the best gear (ilvl 59) and spent nearly two-thirds of the clock not casting. Flip to Page 2 for the Boss-by-Boss MVPs &amp; Ball Droppers.”",
 "table_title": "Party Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output vs<br>Median"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Pace"), ("surv", "Surviv-<br>ability"), ("util", "Utility<br>(Kicks/Disp.)"), ("boss", "Boss<br>Execution")],
 "swap_note": "<strong>Roles:</strong> Sirena Celese tanked as Protection Paladin; Pill Papa solo-healed as Holy Priest; Sorry Apslar, Swipey Noswipe and Nymphia Wínd played DPS. No spec swaps recorded in this run.",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> Verified 2-week WCL Forever 50th-percentile Stratholme medians for each player's spec (Prot Paladin tank median for the tank, HPS for the healer; no ilvl bracket on WCL Forever). Consumables are not graded in dungeons. Tonight's Dec 21 Stratholme run only.",
 "cons_title": "Consumables — Not Graded (Dungeon)",
 "cons_text": "Potions are expensive and dungeons are not raids, so nobody is graded, roasted, or penalized for potions or consumables in this report. Consumable grading (90% buffs / 10% potions) is reserved for actual raids.",
 "boss_note": "Kill speed vs median: Warcraft Logs Forever median kill times were not captured in the archived data for this run, so no speed comparison is made. Anastari column on player pages = the 1:38 kill on Pull 12.",
 "pb_cols": ["Output", "Total", "Party Rank / Note"],
 "pb_note": "Party rank compares the three DPS + tank on boss DPS (healers ranked on HPS). “—” = not itemized in the extracted data.",
 "bosses": [
  {"boss": "Stonespine", "result": "KILL", "dur": "0:30", "story": "Clean opener (Pull 7).", "mvp": "<strong>Sorry Apslar</strong> — 617.5 DPS led the party.", "dropper": "<strong>Sirena Celese</strong> — 248.8 DPS, lowest party boss damage on the opener."},
  {"boss": "Baroness Anastari (Pull 11)", "result": "WIPE @ 63%", "dur": "1:21", "speed_kind": "wall", "story": "4 deaths in 22 seconds (8:03 → 8:25). Sorry died first at 8:03 (Shadow Bolt ×2 + Melee, only 27 healing received), Sirena second at 8:13, Swipey at 8:22, Pill Papa last at 8:25.",
   "mvp": "<strong>Pill Papa</strong> — kept the others up for 12 seconds after the tank fell before dying last.", "dropper": "<strong>Sorry Apslar</strong> — first to drop at 8:03, opening the collapse."},
  {"boss": "Baroness Anastari (Pull 12)", "result": "KILL", "dur": "1:38", "story": "Comeback kill on the very next pull.", "mvp": "<strong>Swipey Noswipe</strong> — topped the party at 221.9 DPS (40.0k) with 3 dispels.", "dropper": "<strong>Sorry Apslar</strong> — 124.1 DPS, his worst boss of the run."},
  {"boss": "Nerub'enkan", "result": "KILL", "dur": "0:29", "story": "Fast kill (Pull 20).", "mvp": "<strong>Sorry Apslar</strong> — 558.3 DPS.", "dropper": "<strong>Sirena Celese</strong> — 159.2 DPS, lowest party boss damage."},
  {"boss": "Maleki the Pallid", "result": "KILL", "dur": "0:47", "story": "Quiet kill (Pull 29).", "mvp": "<strong>Sorry Apslar</strong> — 357.1 DPS led.", "dropper": "<strong>Pill Papa</strong> — 79.2 HPS, his lowest boss healing (mana pacing / pre-shielding window)."},
  {"boss": "Magistrate Barthilas", "result": "KILL", "dur": "2:29", "story": "Longest boss fight of the run (Pull 43). Pill Papa healed 397.4 HPS.", "mvp": "<strong>Nymphia Wínd</strong> — topped the party at 400.0 DPS (16.2k) on the longest fight.", "dropper": "<strong>Sirena Celese</strong> — 165.8 DPS, lowest party boss damage."},
  {"boss": "Ramstein the Gorger", "result": "KILL", "dur": "0:13", "story": "Melted in 13 seconds (Pull 47).", "mvp": "<strong>Sorry Apslar</strong> — 609.7 DPS.", "dropper": "<strong>Swipey Noswipe</strong> — 232.6 DPS, third in the party on the burn."},
  {"boss": "Baron Rivendare", "result": "KILL", "dur": "1:08", "story": "Final boss down (Pull 49).", "mvp": "<strong>Sorry Apslar</strong> — 424.4 DPS, with Swipey at 386.1.", "dropper": "<strong>Nymphia Wínd</strong> — 292.7 DPS, #3 of 3 DPS on the final boss."},
 ],
 "players": [],
}
P = RUN["players"]
P.append({"name": "Sorry Apslar", "spec": "Combat Rogue (17/34/0)", "role": "MELEE", "ilvl": "ilvl 57", "overall": "B-",
 "grades": {"output": ("C+", "-13.4%"), "uptime": ("B-", ""), "surv": ("C", ""), "util": ("A", ""), "boss": ("B", "")},
 "highlight": "Party damage leader; #1 on 5 of 7 boss kills; 24 interrupts",
 "strip": [("Output vs Median", ("C+", "-13.4% @ ilvl 57")), ("Uptime &amp; Pace", ("B-", "52.66% active")), ("Survivability", ("C", "1 death · first in wipe")), ("Utility (Kicks/Disp.)", ("A", "24 interrupts!")), ("Boss Execution", ("B", "#1 on 5/7 · 439.4 avg"))],
 "opener": "“Listen here, Sorry Apslar — you topped the damage charts at <strong>234.7 DPS (659.4k)</strong> and led the party on 5 of the 7 boss kills. Cute. But Zazzik doesn't grade on 'tallest goblin in the room': against the WCL Forever Combat Rogue median (271.10) you landed <strong>-13.4%</strong>. Your 24 interrupts are the shiniest line on your invoice — yet you were also the FIRST to drop in the Anastari wipe (8:03). On bosses you averaged 439.4 DPS, nearly double your run number, so the damage is there; the wipe is where the gold leaked.”",
 "pb": pb([("617.5", "19.1k", "#1"), ("—", "—", "Died first 8:03"), ("124.1", "22.4k", "lowest boss"), ("558.3", "16.3k", "#1"), ("357.1", "17.0k", "#1"), ("384.6", "15.6k", "#2"), ("609.7", "19.5k", "#1"), ("424.4", "28.7k", "#1")]),
 "well": [("Party damage leader at 234.7 DPS (659.4k), #1 on 5 of 7 boss kills:", "Stonespine 617.5, Nerub'enkan 558.3, Maleki 357.1, Ramstein 609.7, and Rivendare 424.4 DPS — your burst on short fights is real."),
          ("24 interrupts — the most in the party by a mile:", "Kicked 5 Shadow Bolt, 4 Banshee Wail, 7 Soul Tap, 4 Venom Spit, 2 Cripple, and more."),
          ("Closest DPS to the median among the three damage dealers:", "-13.4% beats Swipey (-18.1%) and Nymphia (-33.8%).")],
 "fixes": [("Stop being the first corpse in the wipe (Anastari, 8:03):", "Two Shadow Bolts plus melee put you down before anyone else, with just 27 healing received. Kick the Shadow Bolt aimed at you, pop Evasion when melee stacks up, and Vanish to drop threat."),
           ("Close the -13.4% gap with Forever's free Energy:", "Shank is an off-hand Energy generator and cleaves with Blade Flurry — weave it in on multi-mob trash. Open with Poised, keep Slice and Dice up, and use Adrenaline Rush on cooldown."),
           ("Stack weapon buffs and keep Energy flowing on bosses:", "Poisons stack with Sharpening/Weightstones in Forever, and Expose Armor coexists with Sunder. Your 124.1 DPS on the Anastari kill was your worst boss — keep SnD rolling and spend Adrenaline Rush.")]})
P.append({"name": "Swipey Noswipe", "spec": "Balance Druid (38/0/13)", "role": "RANGED", "ilvl": "ilvl 54", "overall": "C+",
 "grades": {"output": ("C-", "-18.1%"), "uptime": ("C", ""), "surv": ("C", ""), "util": ("A-", ""), "boss": ("B-", "")},
 "highlight": "#1 damage on Anastari kill (221.9 DPS); 18 dispels",
 "strip": [("Output vs Median", ("C-", "-18.1% @ ilvl 54")), ("Uptime &amp; Pace", ("C", "47.49% active")), ("Survivability", ("C", "1 death · wipe")), ("Utility (Kicks/Disp.)", ("A-", "18 dispels")), ("Boss Execution", ("B-", "#1 Anastari · 304.8 avg"))],
 "opener": "“Swipey Noswipe, you topped the party on the Anastari comeback kill (221.9 DPS) and cleaned up 18 dispels — respectable Moonkin work for ilvl 54! But 47.49% active time and -18.1% vs the Balance median means you're leaving gold on the table between packs, and you died in the wipe without a single point of healing reaching you.”",
 "pb": pb([("327.6", "10.1k", "#3"), ("—", "—", "Died 8:22 · 0 healing received"), ("221.9", "40.0k", "#1 in party!"), ("371.6", "10.8k", "#3"), ("267.0", "12.7k", "#2"), ("326.9", "13.2k", "#3"), ("232.6", "7.4k", "#3"), ("386.1", "26.1k", "#2")]),
 "well": [("#1 damage on Anastari (221.9 DPS, 40.0k) plus 3 dispels on that fight:", "Your best boss, and proof the Moonkin can hang when the fight runs long enough."),
          ("18 dispels — second only to Pill Papa:", "Cleared 7 Venom Spit, 6 Piercing Shadow, 3 Banshee Curse, 1 Deadly Poison IV, 1 Slowing Poison."),
          ("Out-damaged the party's highest-geared player:", "638.5k vs Nymphia's 518.6k, despite ilvl 54 against her ilvl 59.")],
 "fixes": [("Cast more than half the time! 47.49% active is leaking gold:", "Start casting as the tank pulls, keep Moonfire rolling, and cut downtime between packs — raising active time is your fastest route to the 277.49 median."),
           ("Play the Forever Balance kit fully:", "Stay in Moonkin Form (+10% Arcane &amp; Nature damage), keep nukes on cooldown, and put Faerie Fire on bosses."),
           ("Don't die unhealed — use your own kit (8:22, 0 healing received):", "When the tank fell at 8:13 the melee came to you. Heal yourself and pop Barkskin, or Innervate the healer.")]})
P.append({"name": "Nymphia Wínd", "spec": "Arcane Mage (35/13/3)", "role": "RANGED", "ilvl": "ilvl 59", "overall": "C-",
 "grades": {"output": ("D", "-33.8%"), "uptime": ("D", ""), "surv": ("D+", ""), "util": ("B-", ""), "boss": ("B-", "")},
 "highlight": "#1 on Barthilas (400.0 DPS); party-low 36.48% active time",
 "strip": [("Output vs Median", ("D", "-33.8% @ ilvl 59")), ("Uptime &amp; Pace", ("D", "36.48% active · lowest")), ("Survivability", ("D+", "1 death · trash @ 1:03")), ("Utility (Kicks/Disp.)", ("B-", "5 int · 3 dispels")), ("Boss Execution", ("B-", "#1 Barthilas · 318.6 avg"))],
 "opener": "“Nymphia Wínd, you brought the best gear in the party (ilvl 59) and led the longest boss fight (Barthilas, 400.0 DPS) — then spent <strong>36.48%</strong> of the run actually casting! Nearly two-thirds of the clock idle is not how the Cartel bills for mage services. The damage is there when you cast; start casting.”",
 "pb": pb([("449.9", "13.9k", "#2"), ("—", "—", "Survived wipe"), ("147.3", "26.5k", "#2"), ("444.6", "13.0k", "#2"), ("226.7", "10.8k", "#3"), ("400.0", "16.2k", "#1 in party!"), ("268.9", "8.6k", "#2"), ("292.7", "19.8k", "#3")]),
 "well": [("#1 damage on Magistrate Barthilas (400.0 DPS, 16.2k):", "The longest boss fight (2:29), and you led it."),
          ("5 interrupts and 3 dispels:", "Counterspell stopped 2 Shadow Bolt, 1 Banshee Wail, 1 Frostbolt, and 1 Stonespine cast; you cleared 3 Piercing Shadow."),
          ("Strong short-boss burst:", "449.9 DPS on Stonespine and 444.6 on Nerub'enkan, both second in the party.")],
 "fixes": [("36.48% active is the whole problem — start casting on the pull:", "Pre-position, drink in shorter sips, and open on every pack the moment Sirena tags it."),
           ("Run the Forever Arcane rotation:", "Arcane Blast is a 1.5s cast stacking up to 4 times; keep stacks rolling on bosses and spend Arcane Power on long fights like Barthilas."),
           ("Stop dying to trash melee (1:03, Melee ×3):", "You took 10,140 damage. Stay at max range behind the tank, use Frost Nova to peel, and pop Ice Barrier or Blink.")]})
P.append({"name": "Sirena Celese", "spec": "Protection Paladin (6/31/14)", "role": "TANK", "ilvl": "ilvl 56", "overall": "C",
 "grades": {"output": ("—", ""), "uptime": ("B", ""), "surv": ("C-", ""), "util": ("C", ""), "boss": ("C", "")},
 "highlight": "Led 49 pulls to a 7/7 clear; Tank Index 70 · C+; died 2nd in wipe",
 "strip": [("Zazzik Tank Index", ("C+", "70/100 · main tank")), ("Uptime &amp; Pace", ("B", "59.30% active · 46:49")), ("Survivability", ("C-", "Died 2nd in wipe")), ("Utility (Dispels)", ("C", "3 dispels")), ("Boss Execution", ("C", "154.5 boss avg DPS"))],
 "tank_index": {"score": 70, "grade": "C+", "scope": "Main Tank · All Pulls", "pillars": [
   ("Threat &amp; Boss Control · 30%", "21 / 30", "Led all 49 pulls to a 7/7 clear; one wipe on Anastari."),
   ("Mitigation &amp; Survivability · 30%", "20 / 30", "Died second in the Anastari wipe at 8:13 (Banshee Wail + Melee ×2; only 796 healing received)."),
   ("Raid Protection &amp; Utility · 20%", "13 / 20", "3 Cleanse dispels and 0 interrupts in 47 minutes; 29.9k self/off-healing."),
   ("Tempo &amp; Tank-Spec Output · 20%", "16 / 20", "59.30% active (best of the four non-healers); 130.2 DPS = -37.9% vs 209.79 Prot Paladin tank median.")]},
 "opener": "“Sirena Celese, you marched 49 pulls to a 7/7 clear with 59.30% active time — decent marching orders! Your Zazzik Tank Index is <strong>70/100 (C+)</strong>: the pace is there, but going down second in the Anastari wipe, 3 dispels in 47 minutes, and tank damage 37.9% under the Prot Paladin tank median are copper left on the floor.”",
 "pb": pb([("248.8", "7.7k", "12.7 HPS"), ("—", "—", "Died 2nd at 8:13"), ("68.5", "12.3k", "4.5 HPS"), ("159.2", "—", "14.9 HPS"), ("101.5", "—", "4.8 HPS"), ("165.8", "—", "12.8 HPS"), ("130.8", "—", "8.5 HPS"), ("206.6", "14.0k", "25.5 HPS")]),
 "well": [("Led 49 pulls to a 7/7 clear:", "Every boss on the Undead side died, and the only wipe was recovered on the very next pull."),
          ("59.30% active — best of the four non-healers:", "Kept the pace up between packs."),
          ("29.9k self/off-healing (10.6 HPS):", "Topped out at 25.5 HPS on Rivendare, easing Pill Papa's load.")],
 "fixes": [("Survive the spike — don't be the second corpse (Anastari, 8:13):", "Banshee Wail + Melee ×2 dropped you with only 796 healing. Call for kicks on Banshee Wail and use Lay on Hands (20m CD in Forever) or Divine Shield before you hit zero."),
           ("Hold threat the Forever way and push tank output toward 209.79:", "Righteous Fury gives +80% threat, Seal of Fury's Judgement taunts from 10 yards, and Judgement no longer consumes your Seal. Keep Consecration and Holy Strike rolling."),
           ("Press Cleanse more than 3 times in 47 minutes:", "Cleanse removes Magic, Poison, and Disease. There's no Blessing of Salvation in Forever, so threat is on you.")]})
P.append({"name": "Pill Papa", "spec": "Holy Priest (22/29/0)", "role": "HEALER", "ilvl": "ilvl 56", "overall": "B+",
 "grades": {"output": ("B+", "-5.3%"), "uptime": ("A-", ""), "surv": ("C", ""), "util": ("A", ""), "boss": ("B+", "")},
 "highlight": "Solo-healed within 5.3% of median; 28 dispels",
 "strip": [("Output vs Median", ("B+", "-5.3% HPS @ ilvl 56")), ("Uptime &amp; Efficiency", ("A-", "71.88% act · 21.91% OH")), ("Survivability", ("C", "1 death · last in wipe")), ("Utility (Dispels)", ("A", "28 dispels!")), ("Boss Execution", ("B+", "239.5 boss avg HPS"))],
 "opener": "“Well, Pill Papa — you're the closest thing to a good investment in this crew! Solo-healing 523.1k (186.2 HPS) puts you just <strong>-5.3%</strong> shy of the Holy Priest median, with 21.91% overheal, 71.88% active time, and a party-best 28 dispels. But when the tank dropped at 8:13 in the Anastari wipe, you lasted until 8:25. Last to die is still dead, friend.”",
 "pb": pb([("301.1 HPS", "9.3k", "—"), ("—", "—", "Died last 8:25"), ("125.2 HPS", "22.6k", "4 dispels"), ("139.1 HPS", "—", "42.3 DPS"), ("79.2 HPS", "—", "lowest HPS"), ("397.4 HPS", "16.1k", "best"), ("255.8 HPS", "8.2k", ""), ("378.8 HPS", "25.6k", "")]),
 "well": [("Within 5.3% of the Holy Priest HPS median (186.2 vs 196.71):", "The smallest gap to median of anyone in the party."),
          ("28 dispels — the most in the party:", "Cleared 13 Ghoul Plague, 5 Soul Tap, 4 Silence, 3 Cripple, 2 Cadaver Worms, 1 Maggot Slime."),
          ("Efficient healing: 21.91% overheal and 71.88% active:", "Plus 42.3 DPS chipped in on Nerub'enkan.")],
 "fixes": [("Plan for the tank dropping (Anastari wipe, 8:25):", "Keep Power Word: Shield on yourself when melee turn on you, and use Psychic Scream or Fade to buy seconds."),
           ("Use the Forever Holy kit on heavy boss damage:", "Prayer of Mending is the Holy capstone, Renew stacks, and Prayer of Healing heals the target's party."),
           ("Remember your dispel limits:", "Priests cannot dispel Poison — leave poisons to Swipey and Sirena.")]})

if __name__ == "__main__":
    build(RUN)
