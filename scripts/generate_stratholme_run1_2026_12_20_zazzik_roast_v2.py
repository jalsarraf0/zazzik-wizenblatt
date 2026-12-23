#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — Stratholme Clear 1, Sun Dec 20, 2026 (WCL Forever b4NjtX6WRhDmQZAY, fight=5).
Rebuilt from the archived Dec 20 Zazzik graded generator (STRAT1_RUN). Dungeon: consumables not graded, no potion penalties
(the old edition's potion critiques and 'Prep & Consumes F' grades are removed and overall grades re-set without them).
Tank Index for Nvek Josben. Lumbro Jack was not in this run.
Continuous dungeon log: per-boss split data and median kill times were not captured."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
L = ["Whole run (1:06:29 · 0 wipes)", "Per-boss split"]
def pb(total, note):
    return [(L[0], total, note), (L[1], ["—", "—"], "Per-boss numbers were not captured in this continuous dungeon log.")]
DUN = ("Dungeon Consumables", ("N/A", "Not graded — dungeon"))

RUN = {
 "pdf_path": f"{OUT}/stratholme-run1-2026-12-20-zazzik-roast-v2.pdf",
 "html_path": f"{OUT}/html/stratholme-run1-2026-12-20-zazzik-roast-v2.html",
 "doc_title": "Zazzik Wizenblatt Audit v2 — Stratholme Clear 1 (Dec 20, 2026)",
 "eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER 1.60.1 · REPORT V2",
 "title": "Zazzik Wizenblatt's Stratholme Clear 1 Performance Audit",
 "subtitle": "Sun, Dec 20, 2026 (8:42 PM CT) · Stratholme Clear 1 (5-Man) · Full Clear, 0 Wipes · 1:06:29 · Warcraft Logs Forever b4NjtX6WRhDmQZAY (fight=5) · This Run Only",
 "short_name": "Stratholme Clear 1, Dec 20, 2026",
 "player_eyebrow": "STRATHOLME CLEAR 1 · 5-MAN · DEC 20, 2026",
 "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · Stratholme Clear 1 (Dec 20, 2026) · Report b4NjtX6WRhDmQZAY (fight=5)",
 "cards": [
  ("accent-amber", "Clear Clock", "1:06:29", "0 wipes · 8:42 PM CT · Overtime!"),
  ("accent-navy", "DPS + Tank Damage", "2.62m", "656.3 DPS (4 verified players)"),
  ("accent-green", "Solo Healer", "689.3k", "Sylvie 172.8 HPS · 48.23% OH"),
  ("accent-green", "Repair Bill", "1 Death", "Los Pants 24:22 · 4 deathless"),
 ],
 "cover_roast": "“Time is money, friend — and you five turned a 45-minute undead demolition into a <strong>1:06:29 sightseeing tour</strong> of Stratholme! Zero wipes is lovely, and 4 of 5 went deathless, so the blacksmith went hungry — but nobody beat their WCL Forever Stratholme median, and tank <strong>Nvek Josben</strong> spent 53.98% of the clock active (Tank Index <strong>74 · B-</strong>), parking between packs while the meter ran. <strong>Sylvie Stormrider</strong> solo-healed to within 8.0% of median but poured 48.23% overheal into full bars, and <strong>Los Pants</strong> landed 44.6% under the Shadow Priest median and ate the run's only death. Flip to Page 2 for the run synopsis, MVP &amp; Ball Dropper.”",
 "table_title": "Party Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Overall Grade",
 "columns": [("output", "Output vs<br>Median"), ("ti", "Zazzik Tank<br>Index (0–100)"), ("uptime", "Uptime /<br>Pace"), ("surv", "Surviv-<br>ability"), ("util", "Utility<br>(Kicks/Disp.)"), ("cons", "Dungeon<br>Consumables")],
 "swap_note": "<strong>Roles:</strong> Nvek Josben main-tanked as Protection Warrior; Sylvie Stormrider solo-healed as Restoration Druid; Sorry Apslar, Exige Grimshadow and Los Pants played DPS. No spec swaps recorded in this run.",
 "benchmark_note": "<strong>Benchmarks &amp; Scope:</strong> Verified 2-week WCL Forever 50th-percentile Stratholme medians for each player's spec (all ilvls). Consumables are not graded in dungeons. This Dec 20 Clear 1 only. *—*: interrupt/dispel totals not split per run for multi-session players.",
 "cons_title": "Consumables — Not Graded (Dungeon)",
 "cons_text": "Potions are expensive and dungeons are not raids, so nobody is graded, roasted, or penalized for potions or consumables in this report. Consumable grading (90% buffs / 10% potions) is reserved for actual raids.",
 "boss_note": "Data note: this was logged as one continuous dungeon fight, so per-boss split data and Warcraft Logs Forever median kill times were not captured for this run — no per-boss breakdown or speed comparison is made. MVP and Ball Dropper are judged on whole-run numbers.",
 "pb_cols": ["Output", "Detail"],
 "pb_note": "Whole-run numbers from the archived Dec 20 Zazzik audit (WCL Forever b4NjtX6WRhDmQZAY, fight=5).",
 "bosses": [
  {"boss": "Stratholme Clear 1 — full run", "result": "FULL CLEAR · 0 WIPES", "dur": "1:06:29", "tanks": "Nvek Josben (Prot Warrior) · Sylvie solo-heal",
   "story": "A deathless-tank, zero-wipe full clear stretched to 66 minutes 29 seconds. Nvek's 53.98% active time left nearly half the dungeon spent between packs, and no player reached their spec median. Only Los Pants died (24:22, Melee).",
   "mvp": "<strong>Sylvie Stormrider</strong> — solo-healed 689.3k (172.8 HPS), only -8.0% vs the Resto Druid median, 0 deaths, 0 tank deaths.",
   "dropper": "<strong>Los Pants</strong> — 139.5 DPS, -44.6% vs the 251.95 Shadow Priest median, and the run's only death (24:22 Melee)."},
  {"boss": "Pace &amp; overtime", "result": "OVERTIME", "dur": "1:06:29", "tanks": "Nvek 53.98% active",
   "story": "Tank pace set the tempo: with Nvek active barely half the time, the DPS players' whole-run DPS sagged (Sorry 213.4, Exige 170.6, Los Pants 139.5) even though the pulls themselves were safe.",
   "mvp": "<strong>Sorry Apslar</strong> — #1 damage (851.2k / 213.4 DPS), +170.8k ahead of #2, 0 deaths.",
   "dropper": "<strong>Nvek Josben</strong> — 53.98% active time turned a routine clear into 20+ minutes of overtime."},
  {"boss": "Per-boss breakdown", "result": "NOT CAPTURED", "dur": "—", "tanks": "—",
   "story": "Per-boss split data and median kill times were not captured in this continuous dungeon log, so individual boss fights are not itemized.",
   "mvp": "Not determinable per boss — see whole-run MVP above.",
   "dropper": "Not determinable per boss — see whole-run Ball Dropper above."},
 ],
 "players": [],
}
P = RUN["players"]
def add(**kw): P.append(kw)

add(name="Sorry Apslar", spec="Combat Rogue", role="MELEE", ilvl="ilvl 56", overall="B-",
 grades={"output": ("C-", "-21.3%"), "uptime": ("C", ""), "surv": ("S", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="#1 DPS (213.4, 851.2k, -21.3% at ilvl 56); 0 deaths",
 strip=[("Output vs Median", ("C-", "-21.3% @ ilvl 56")), ("Uptime &amp; Pace", ("C", "1:06:29 slow pace")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“Being the tallest goblin in a slow dungeon doesn't earn an A, <strong>Sorry Apslar</strong>! You topped the party at 213.4 DPS (851.2k) with a spotless 0 deaths — but against the WCL Forever Stratholme Combat Rogue median (271.10 DPS) you landed <strong>-21.3%</strong>. Ilvl 56 gear and a 1:06:29 snail-pace clear explain part of the gap; hoarding cooldowns for bosses explains the rest.”",
 pb=pb(["213.4 DPS", "851.2k · #1 in run"], "-21.3% vs 271.10 Combat Rogue median · 0 deaths"),
 well=[("Deathless #1 DPS in the party (851.2k, +170.8k ahead of #2):", "Zero copper paid to the repair goblin across 66.5 minutes while carrying the group's damage."),
       ("Reliable melee execution:", "Never ripped lethal aggro despite carrying the heaviest threat load in the 5-man.")],
 fixes=[("Close the -21.3% gap — burn CDs on trash:", "Don't hoard Blade Flurry and Adrenaline Rush for bosses that last 40 seconds. In Stratholme, trash IS the dungeon — pop Blade Flurry on undead packs and feed it with Forever's Shank."),
        ("Stack WoW Forever double-imbues &amp; Expose Armor:", "Poisons stack with Sharpening/Weightstones, and Expose Armor coexists with Sunder Armor.")])

add(name="Exige Grimshadow", spec="Affliction Warlock", role="RANGED", ilvl="ilvl 52–53", overall="C",
 grades={"output": ("D", "-32.0%"), "uptime": ("C-", ""), "surv": ("S", ""), "util": ("D-", "0 kicks"), "cons": ("N/A", "")},
 highlight="#2 DPS (170.6, -32.0%) at lowest gear (ilvl 52–53); 0 deaths; 0 kicks",
 strip=[("Output vs Median", ("D", "-32.0% @ ilvl 52–53")), ("Uptime &amp; Pace", ("C-", "1:06:29 slow pace")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("D-", "0 kicks · —* disp")), DUN],
 opener="“Well, at least you kept your cloth robe off the cobblestones, <strong>Exige Grimshadow</strong>! Zero deaths across 66 minutes in the lowest gear in the 5-man (ilvl 52–53) — but 170.6 DPS is <strong>-32.0%</strong> below the Affliction median (251.06), and 0 Felhunter Spell Lock interrupts left Sylvie paying for every Shadow Bolt.”",
 pb=pb(["170.6 DPS", "680.4k · #2 in run"], "-32.0% vs 251.06 Affliction median · 0 deaths · 0 interrupts"),
 well=[("Spotless 0-death run &amp; #2 party damage at ilvl 52–53:", "Out-damaged ilvl 54–55 Los Pants by +124.0k without spending a copper on repairs."),
       ("Clean threat discipline:", "Stayed at range and never pulled loose undead packs onto the healer.")],
 fixes=[("Abuse WoW Forever's Wrack on every pack:", "Wrack accelerates Corruption, Siphon Life and Bane of Agony by 100% — multi-DoT 2–3 mobs per pull and Life Tap while walking."),
        ("Zero interrupts across 66 minutes of Stratholme casters:", "Put Felhunter Spell Lock on a quick keybind.")])

add(name="Los Pants", spec="Shadow Priest", role="RANGED", ilvl="ilvl 54–55", overall="D+",
 grades={"output": ("F", "-44.6%"), "uptime": ("D", ""), "surv": ("C+", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="139.5 DPS (-44.6% vs median); only death of the run (24:22 Melee)",
 strip=[("Output vs Median", ("F", "-44.6% @ ilvl 54–55")), ("Uptime &amp; Pace", ("D", "Low cast cadence")), ("Survivability", ("C+", "1 death (only one!)")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“Yikes — someone check if <strong>Los Pants</strong> left his wand in Ironforge! 139.5 DPS is <strong>-44.6%</strong> below the Shadow Priest median (251.95), and a Warlock in lower ilvl 52–53 gear beat you by 124.0k. You also ate the ONLY death of the 66-minute clear (24:22 Melee). Zazzik is docking your share of the Righteous Orbs until you press your buttons!”",
 pb=pb(["139.5 DPS", "556.4k · #3 in run"], "-44.6% vs 251.95 Shadow Priest median · 1 death (24:22 Melee)"),
 well=[("Brought Shadow utility &amp; Fortitude to a 0-wipe clear:", "Kept the party buffed and contributed passive Vampiric Embrace healing."),
       ("Stayed alive for the remaining 42 minutes after 24:22:", "Didn't chain-die once you settled into rhythm.")],
 fixes=[("Close the -44.6% DPS crater:", "Keep Shadow Word: Pain rolling on multi-mob pulls, press Mind Blast on cooldown, and don't clip Mind Flay ticks."),
        ("Avoid being the sole repair bill:", "You have Fade, Psychic Scream and Power Word: Shield — Fade earlier. PW:S does not starve Warrior Rage in Forever, so pre-shield Nvek freely.")])

add(name="Nvek Josben", spec="Protection Warrior (8/9/34)", role="TANK", ilvl="ilvl 57", overall="C+",
 grades={"output": ("—", ""), "uptime": ("D+", ""), "surv": ("S", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 tank_index={"score": 74, "grade": "B-", "scope": "Main Tank · Whole Run", "pillars": [
   ("Threat &amp; Boss Control · 30%", "24 / 30", "0 wipes; no lethal aggro rips reported; the DPS never pulled threat off you."),
   ("Mitigation &amp; Survivability · 30%", "27 / 30", "0 personal deaths and 0 wipes across the whole 66-minute clear."),
   ("Raid Protection &amp; Utility · 20%", "15 / 20", "Only 1 party death (Los Pants 24:22 Melee); interrupts unsplit for this run."),
   ("Tempo &amp; Tank-Spec Output · 20%", "8 / 20", "53.98% active time stretched the clear to 1:06:29; 132.8 DPS = -30.4% vs the 190.85 Prot Warrior median.")]},
 highlight="Main tank; Tank Index 74 · B-; 0 deaths, 0 wipes; 53.98% active → 1:06:29",
 strip=[("Output (Tank)", ("—", "See Tank Index")), ("Uptime &amp; Pace", ("D+", "53.98% → 1:06:29")), ("Survivability", ("S", "0 deaths · 0 wipes")), ("Utility (Kicks/Disp.)", ("—*", "Unsplit multi-run")), DUN],
 opener="“<strong>Nvek Josben</strong>, Zazzik loves a tank who doesn't die — 0 personal deaths and 0 wipes is great for the repair budget! Your Zazzik Tank Index is <strong>74/100 (B-)</strong>: safe and sturdy, but 53.98% active time meant paying 20 minutes of overtime wages, and 132.8 DPS trailed the Prot Warrior median by 30.4%.”",
 pb=pb(["132.8 DPS", "529.9k · Main Tank"], "-30.4% vs 190.85 Prot Warrior median · 53.98% active · 0 deaths"),
 well=[("Deathless main tanking with 0 wipes:", "Rock-solid survival across every undead pack and boss."),
       ("Protected the party to just 1 stray death:", "Only Los Pants's 24:22 Melee slipped past.")],
 fixes=[("Cut the overtime:", "Chain-pull the next pack when the current mob hits 10% — faster pulls lift everyone's DPS."),
        ("Pump Shield Slam, Revenge &amp; Defensive Thunder Clap:", "Defensive Stance gives +80% threat and Thunder Clap works in Defensive Stance in Forever.")])

add(name="Sylvie Stormrider", spec="Restoration Druid (5/0/46)", role="HEALER", ilvl="ilvl 57–61", overall="B",
 grades={"output": ("B-", "-8.0%"), "uptime": ("B-", ""), "surv": ("S", ""), "util": ("—*", ""), "cons": ("N/A", "")},
 highlight="Solo-healed 689.3k (172.8 HPS, -8.0%); 48.23% overheal; 0 deaths",
 strip=[("Output vs Median", ("B-", "-8.0% · 48.2% OH")), ("Uptime &amp; Pace", ("B-", "Solo-healed 66.5m")), ("Survivability", ("S", "0 deaths!")), ("Utility (Kicks/Disp.)", ("—*", "0 int · —* disp")), DUN],
 opener="“Alright, <strong>Sylvie Stormrider</strong> — top grade on this sleepy invoice (B) for solo-healing 689.3k (172.8 HPS, just -8.0% off the 187.93 median) with 0 personal deaths! Still, 48.23% overheal meant nearly half your mana watered the Stratholme flagstones while the tank stood around.”",
 pb=pb(["172.8 HPS", "689.3k healing · solo healer"], "-8.0% vs 187.93 Resto Druid median · 48.23% OH · 0 deaths"),
 well=[("Deathless solo healing:", "Carried the entire 5-man solo for 66.5 minutes with 0 wipes and 0 tank deaths."),
       ("Kept Nvek rock-solid:", "Smooth HoT coverage gave zero-wipe stability from entrance to Baron.")],
 fixes=[("Trim the 48.23% overheal:", "Passive Bloom adds some overheal, but let HoTs tick and save mana."),
        ("Hold Swiftmend / Nature's Swiftness for spikes:", "One instant heal on Los Pants's 24:22 Melee spike could have made it a 0-death clear.")])

if __name__ == "__main__":
    build(RUN)
