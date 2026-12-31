#!/usr/bin/env python3
"""
Zazzik Wizenblatt WoW Forever Performance Audit — Report v3 (±2 item-level scale)
Onyxia's Lair (1/1 Kill + 1 Wipe at 6.0%) & Upper Blackrock Spire (44:08)
Wed Dec 30, 2026 · Warcraft Logs Report: 34tMWaV7XzCR28nm
"""
import html as html_mod
import json, os, subprocess, sys

OUT_DIR = "/workspace/zazzik-2026-12-30"
ANALYSIS = json.load(open(f"{OUT_DIR}/analysis.json", encoding="utf-8"))
MEDIANS = {int(k): v for k, v in ANALYSIS["medians"].items()}
FIGHTS = {f["id"]: f for f in ANALYSIS["fights"]}
F1 = FIGHTS[1]
F2 = FIGHTS[2]
F23 = FIGHTS[23]
UBRS_SEGS = {s["phase"]: s for s in ANALYSIS["ubrs_segments"]}
ILVL_BY_PLAYER = {r["player"]: r for r in ANALYSIS["ilvl_results"]}
PDETAIL = ANALYSIS["players_detail"]

HTML_PATH = f"{OUT_DIR}/onyxia-ubrs-2026-12-30-zazzik-roast.html"
PDF_PATH = f"{OUT_DIR}/onyxia-ubrs-2026-12-30-zazzik-roast.pdf"
ILVL_OUT = f"{OUT_DIR}/ilvl_medians.json"

def esc(s):
    return html_mod.escape(str(s)) if s is not None else ""

def grade_class(g):
    if g.startswith("S"): return "g-s"
    if g.startswith("A"): return "g-a"
    if g.startswith("B"): return "g-b"
    if g.startswith("C"): return "g-c"
    if g.startswith("D"): return "g-d"
    return "g-f"

def role_class(r):
    if r == "Tank": return "badge-tank"
    if r == "Healer": return "badge-heal"
    return "badge-dps"

def fmt_pct(val, med):
    if val is None or not med:
        return "—"
    pct = (val - med) / med * 100.0
    cls = "pos" if pct >= 0 else "neg"
    return f"<span class='{cls}'>{pct:+.1f}%</span>"

def fmt_ratio(pct):
    if pct is None:
        return "—"
    d = pct - 100.0
    cls = "pos" if d >= 0 else "neg"
    return f"<span class='{cls}'>{d:+.1f}%</span>"

def fmt_death(f, pname):
    ds = [d for d in f["deaths"] if d["name"] == pname]
    if not ds:
        return "0"
    times = ", ".join(d["time"] for d in ds)
    return f"<span class='neg'>{len(ds)} ({times})</span>"

def get_unique_cons(nm):
    pd = PDETAIL.get(nm, {})
    seen = []
    for b in pd.get("all_buffs", []):
        if b["source"] == "Consumable" and b["name"] != "Well Fed XP Boost":
            if b["name"] not in seen:
                seen.append(b["name"])
    pots = [f"{c['name']} ×{c['count']}" for c in pd.get("potion_casts", []) if c["name"] != "Create Healthstone"]
    return seen, pots

def cons_grade_and_note(nm):
    seen, pots = get_unique_cons(nm)
    # 90% buff consumables, 10% potions
    n_buffs = len(seen)
    has_flask = any(k in " ".join(seen).lower() for k in ["flask", "supreme power", "distilled wisdom", "chromatic resistance"])
    n_pots = len(pots)
    if has_flask and n_buffs >= 4:
        g = "S" if n_pots > 0 else "A+"
    elif has_flask and n_buffs >= 2:
        g = "A" if n_pots > 0 else "A-"
    elif n_buffs >= 4:
        g = "A-" if n_pots > 0 else "B+"
    elif n_buffs >= 2:
        g = "B" if n_pots > 0 else "B-"
    elif n_buffs == 1:
        g = "C+" if n_pots > 0 else "C"
    else:
        g = "D+" if n_pots > 0 else "F"
    if seen:
        short = ", ".join(seen[:3]) + (f" (+{len(seen)-3})" if len(seen) > 3 else "")
    else:
        short = "No buff consumables"
    if pots:
        short += f" · {len(pots)} pot/util"
    return g, short, seen, pots

def output_grade(vs_ilvl_pct):
    if vs_ilvl_pct is None: return "F"
    d = vs_ilvl_pct - 100.0
    if d >= 28: return "A+"
    if d >= 18: return "A"
    if d >= 10: return "A-"
    if d >= 4: return "B+"
    if d >= -3: return "B"
    if d >= -10: return "B-"
    if d >= -20: return "C+"
    if d >= -30: return "C"
    if d >= -40: return "C-"
    if d >= -55: return "D"
    return "F"

# ---------------------------------------------------------------------------
# ONYXIA 32-PLAYER ROSTER DATA (Grades, Summaries, Well, Fixes, Tank Index)
# ---------------------------------------------------------------------------
# Build each player's structured audit entry with real log receipts!

ONYXIA_PLAYERS = [
    # === TANKS (3) ===
    {
        "name": "Death Morph",
        "overall": "A+",
        "overall_note": "TI 90 · Best Tank",
        "strip": [
            ("Tank Index", ("A+", "90 / 100 · Co-Tank/Adds")),
            ("Survivability", ("S", "0 kill deaths · 67.0% mit")),
            ("Mechanics", ("A", "421 Swipes · P3 save")),
            ("Consumables", ("S", "Flask + 9 elixirs + 2 FP")),
        ],
        "tank_index": {
            "scope": "Onyxia Co-Tank / Whelps & P3 Anchor",
            "score": 90,
            "grade": "A+",
            "pillars": [
                ("Threat & Control (30%)", "27 / 30", "421 Swipes, 100 Lacerates, 62 Mauls, 49 Growls; held P3 after 9:17."),
                ("Mitigation & Surv (30%)", "29 / 30", "67.0% mitigated (raid high), 192.0k DT, 0 kill deaths."),
                ("Raid Util (20%)", "16 / 20", "7 Demo Roars, 9 Feral Charges, 5 Barkskins."),
                ("Tempo & Tank DPS (20%)", "18 / 20", "324.3 DPS (+7.3% vs ±2 ilvl tank med, 59 parse)."),
            ],
        },
        "summary": "Zazzik's favorite bear on the payroll: 90/100 Tank Index, 67.0% mitigation, zero kill deaths, +7.3% over the ±2 ilvl Guardian median, and enough flasks and elixirs to bankrupt a Gadgetzan alchemist.",
        "well": [
            ("Ironclad Bear Mitigation & P3 Rescue:", "Absorbed 192.0k damage (15.3% of raid total, 301.9 DTPS) with a raid-best 67.02% mitigation and zero deaths on the kill, stepping in smoothly when Aludra fell at 9:17."),
            ("Whelp Shredder & Tank Output:", "324.3 DPS (+7.3% vs the 302.2 ±2 ilvl Guardian median, n=114, 59 parse) at 90.9% active, pumping 421 Swipes and 100 Lacerates across adds and boss."),
            ("Cartel-Grade Prep:", "Flask of the Titans, Elixir of the Mongoose, Greater Fortitude, Greater Armor, Greater Strength, Troll's Blood, Gift of Arthas, Rumsey Rum, Well Fed, Greater Stoneshield, and 2x Fire Protection."),
        ],
        "fixes": [
            ("Demoralizing Roar Uptime:", "Only 7 Demoralizing Roar casts (2.3% report uptime) — weaving it on Phase 3 landings and Lair Guards trims tank damage when the Warriors are stance-dancing."),
            ("Barkskin Before Big Breaths:", "5 Barkskin casts across the whole log; pop it proactively during Phase 3 Bellowing Roar + Flame Breath overlaps so healers can breathe."),
        ],
        "notes_f2": "Co-tank/whelps; 67.0% mit, 0 deaths, saved P3",
        "notes_f1": "278.1 DPS, 62.3% mit; died 13:47 post-enrage",
    },
    {
        "name": "Aludra Vashai",
        "overall": "B",
        "overall_note": "TI 81 · MT · No Buffs",
        "strip": [
            ("Tank Index", ("B+", "81 / 100 · Main Tank")),
            ("Survivability", ("B-", "Died 9:17 · 56.9% mit")),
            ("Mechanics", ("A", "46% SB · 22 Zerk Rages")),
            ("Consumables", ("D+", "0 raid buff cons · 2 pots")),
        ],
        "tank_index": {
            "scope": "Onyxia Main Tank (P1 & P3 Anchor)",
            "score": 81,
            "grade": "B+",
            "pillars": [
                ("Threat & Control (30%)", "26 / 30", "249.1k DT (19.8% #1), 308 Shield Slams, 369 Revenges, 22 Zerk Rages."),
                ("Mitigation & Surv (30%)", "23 / 30", "46.4% Shield Block, 56.9% mit, LS x4, SW x3; fell 9:17 (11.2k/4s)."),
                ("Raid Util (20%)", "18 / 20", "48.5% Thunder Clap (231), 57 Sunders, 81.5% Battle Shout."),
                ("Tempo & Tank DPS (20%)", "14 / 20", "208.6 DPS (-13.3% vs ±2 ilvl tank med, 26 parse); 0 buff cons."),
            ],
        },
        "summary": "Carried the Main Tank load (19.8% of all raid damage) with textbook Shield Block and Bellowing Roar stance-dancing, but showed up to a 40-man raid with zero buff consumables and ate an 11.2k combo at 9:17.",
        "well": [
            ("True Main Tank Workhorse:", "Soaked 249.1k damage on the kill (391.5 DTPS, #1 in raid) and 431.2k (26.4%) on the wipe, keeping 46.4% Shield Block uptime (431 casts) and 48.5% Thunder Clap uptime (231 casts)."),
            ("Fear-Breaking Discipline:", "22 Berserker Rage casts across 31 Berserker Stance swaps — actively stance-dancing Bellowing Roar so Onyxia didn't spin into the raid."),
            ("Emergency CDs Ready:", "Used Last Stand (4x), Shield Wall (3x), plus a Healing Potion and Major Healthstone."),
        ],
        "fixes": [
            ("Bring Raid Buff Consumables:", "Zero buff consumables logged (no Flask, no Well Fed, no Greater Fortitude/Defense/Mongoose). For a Main Tank eating 11.2k in 4 seconds at 9:17, a Flask of the Titans + food is the difference between living and causing 2 follow-up melee deaths."),
            ("Call Healers / CD on 9:17 Knock Away:", "At 9:17 Knock Away + Flame Breath + Cleave hit for 11,229 with only 829 healing received — call out Shield Wall / Last Stand or a healer external during late P3 breaths."),
            ("Tighten Tank-Spec Output:", "208.6 DPS (-13.3% vs 240.7 ±2 ilvl Prot med, n=50); elixirs + higher Heroic Strike/Shield Slam cadence during P1/P3 close that gap easily."),
        ],
        "notes_f2": "Main Tank; 249.1k DT, fell 9:17 (11.2k/4s)",
        "notes_f1": "MT 431.2k DT (26.4%); fell 12:49 post-enrage",
    },
    {
        "name": "Nvek Josben",
        "overall": "B",
        "overall_note": "TI 78 · Solid OT",
        "strip": [
            ("Tank Index", ("B", "78 / 100 · Off-Tank")),
            ("Survivability", ("A", "0 kill deaths · 56.9% mit")),
            ("Mechanics", ("B+", "119 TC · 71 Demo · 11% SB")),
            ("Consumables", ("A", "Flask + Food + 3x Stone")),
        ],
        "tank_index": {
            "scope": "Onyxia Off-Tank (Whelps, Lair Guards & P3 Backup)",
            "score": 78,
            "grade": "B",
            "pillars": [
                ("Threat & Control (30%)", "23 / 30", "172.3k DT (13.7%), 85 Cleaves, 65 Shield Slams, 52 Revenges."),
                ("Mitigation & Surv (30%)", "25 / 30", "0 kill deaths, 56.9% mit, 3x Stoneshield, 3x Last Stand; 10.7% SB."),
                ("Raid Util (20%)", "17 / 20", "119 Thunder Claps (28.7%), 71 Demo Shouts (25.1%), 56 Sunders."),
                ("Tempo & Tank DPS (20%)", "13 / 20", "194.4 DPS (-19.5% vs ±2 ilvl tank med, 19 parse, 94.1% active)."),
            ],
        },
        "summary": "Zero kill deaths, Flask of the Titans + 3 Greater Stoneshields, and tireless Thunder Clap / Demo Shout debuff coverage, but 10.7% Shield Block uptime and -19.5% tank DPS leave gold on the Booty Bay docks.",
        "well": [
            ("Zero-Death Off-Tank Reliability:", "Soaked 172.3k damage (13.7%, 270.8 DTPS, 56.9% mitigated) at 94.1% active with zero deaths on the kill, helping close out Phase 3 after Aludra went down."),
            ("Debuff Machine:", "119 Thunder Claps (28.7% uptime), 71 Demoralizing Shouts (25.1%), and 56 Sunder Armors — keeping incoming raid and tank damage suppressed."),
            ("Proper Raid Prep:", "Flask of the Titans, Well Fed, Rumsey Rum Black Label, 3x Greater Stoneshield, and Major Healthstone."),
        ],
        "fixes": [
            ("Press Shield Block:", "10.7% Shield Block uptime (107 casts) is a quarter of Aludra's 46.4% — whenever you are actively tanking Lair Guards or Onyxia, Shield Block is your cheapest mitigation button."),
            ("Swap Rend for Shield Slam / Revenge:", "38 Rend casts burn GCDs and rage for peanuts; prioritize Shield Slam (65) and Revenge (52) on cooldown to climb from 194.4 DPS toward the 241.6 ±2 ilvl median."),
        ],
        "notes_f2": "Off-tank; 172.3k DT, 0 deaths, 94.1% act",
        "notes_f1": "148.3 DPS, 152.1k DT; fell 13:18 post-enrage",
    },

    # === HEALERS (7) ===
    {
        "name": "Pill Papa",
        "overall": "A+",
        "overall_note": "#1 Healer · +28.8% iLvl",
        "strip": [
            ("Output vs iLvl", ("A+", "+28.8% vs ±2 med (78p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Efficiency", ("A", "97.4% act · 39.4% OH")),
            ("Consumables", ("A", "Chromatic + Cleric + Food")),
        ],
        "summary": "The Cartel's #1 medic: 302.3 HPS (+28.8% over the ±2 ilvl Holy Priest median, 78 parse), 97.4% active, zero deaths, and clean 39.4% overheal — practically keeping the raid's repair bill solvent solo.",
        "well": [
            ("Dominant Raid-Leading Healing:", "302.3 HPS (192.3k effective, 15.7% of all raid healing) — +28.8% over the 234.7 ±2 ilvl Holy Priest median (n=168, 78 parse)."),
            ("Relentless Uptime & Discipline:", "97.4% active time, zero kill deaths, and a tight 39.4% overheal (lowest among the top 4 healers)."),
            ("Smart Prep:", "Chromatic Resistance flask, Greater Cleric's Elixir, Well Fed, and a Demonic Rune to keep mana flowing."),
        ],
        "fixes": [
            ("Watch Late-P3 Main Tank Spikes:", "Aludra took 11,229 over 4.0s at 9:17 with only 829 total healing received — pre-casting Flash Heal / Power Word: Shield on the MT during P3 Knock Away + Breath prevents the 9:17 tank drop."),
            ("Keep Mageblood Rolling:", "Adding Greater Mageblood Elixir alongside Cleric's extends your mana cushion if Phase 2 runs long."),
        ],
        "notes_f2": "#1 HPS (192.3k, 39.4% OH); 0 deaths",
        "notes_f1": "267.7 HPS, 89.4% act; died 12:42 enrage cleave",
    },
    {
        "name": "Sylvie Stormrider",
        "overall": "A",
        "overall_note": "#2 Healer · +11.8% iLvl",
        "strip": [
            ("Output vs iLvl", ("A-", "+11.8% vs ±2 med (57p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Efficiency", ("B+", "98.2% act · 55.2% OH")),
            ("Consumables", ("A+", "Chromatic + 4 elixirs + FP")),
        ],
        "summary": "296.9 HPS (+11.8% vs ±2 ilvl Resto Druid median), raid-high 98.2% healer uptime, zero kill deaths, and loaded with Chromatic Resistance + Fire Protection — only slightly leaky on 55.2% overheal.",
        "well": [
            ("Non-Stop Throughput:", "296.9 HPS (188.9k effective, 15.5% raid share, +11.8% vs 265.6 ±2 ilvl Resto med, n=126) with 98.2% active time — never stopped casting."),
            ("Zero-Death Consistency:", "0 kill deaths and survived until the 12:42 post-enrage cleave on the wipe (237.0 HPS)."),
            ("Textbook Raid Prep:", "Chromatic Resistance, Greater Fortitude, Greater Cleric's, Greater Mageblood, Well Fed, and a Fire Protection potion."),
        ],
        "fixes": [
            ("Trim 55.2% Overheal:", "Over half of raw healing landed on topped targets — cancel-cast big Regrowths/Healing Touches when tanks are full and shift HoTs onto Phase 2 Fireball targets."),
            ("Tank Coverage at 9:17:", "Keep Rejuvenation/Regrowth ticking on Aludra during Phase 3 Knock Away windows so a 4-second burst doesn't drop the MT."),
        ],
        "notes_f2": "#2 HPS (188.9k, 55.2% OH); 98.2% act",
        "notes_f1": "237.0 HPS, 86.9% act; died 12:42 enrage",
    },
    {
        "name": "Righteous Zarceous",
        "overall": "B+",
        "overall_note": "+6.0% iLvl · 0 Deaths",
        "strip": [
            ("Output vs iLvl", ("B+", "+6.0% vs ±2 med (51p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Efficiency", ("B+", "94.0% act · 44.7% OH")),
            ("Consumables", ("B+", "Cleric + Mageblood + Food")),
        ],
        "summary": "Clean rebound from eating Deep Breath on the wipe: 245.9 HPS (+6.0% vs ±2 ilvl Holy Priest med), 94.0% active, zero kill deaths, and solid Cleric + Mageblood prep.",
        "well": [
            ("Above-Median Kill Throughput:", "245.9 HPS (156.4k effective, +6.0% vs 232.1 ±2 ilvl Holy Priest med, n=139, 51 parse) at 94.0% active."),
            ("Zero Kill Deaths:", "Dodged every Breath and Lava Eruption on the kill after dying at 5:06 to Deep Breath on Fight 1."),
            ("Mana & Buff Prep:", "Well Fed, Greater Cleric's Elixir, Greater Mageblood Elixir, and a Dark Rune."),
        ],
        "fixes": [
            ("Bring a Flask for 10+ Minute Raids:", "Adding Distilled Wisdom or Chromatic Resistance gives you the mana pool to push closer to Pill Papa's 302.3 HPS."),
            ("Respect Deep Breath Positioning:", "On Fight 1 you ate Deep Breath at 5:06 (5,359 1-shot) — keep hugging the side walls during Phase 2 whenever Onyxia turns."),
        ],
        "notes_f2": "156.4k heal (44.7% OH), 0 deaths",
        "notes_f1": "194.4 HPS; 1-shot by Deep Breath 5:06",
    },
    {
        "name": "Mor Dekai",
        "overall": "B",
        "overall_note": "+6.4% iLvl · 1 Death",
        "strip": [
            ("Output vs iLvl", ("B+", "+6.4% vs ±3 med (52p)")),
            ("Survivability", ("C+", "Died 9:25 Lava Eruption")),
            ("Efficiency", ("B+", "89.6% act · 46.0% OH")),
            ("Consumables", ("A-", "Distilled Wisdom + Food")),
        ],
        "summary": "Strong 285.4 HPS (+6.4% vs ±3 ilvl Resto med at ilvl 58!) with Distilled Wisdom active, but stepped in Lava Eruption on BOTH pulls (8:59 wipe, 9:25 kill).",
        "well": [
            ("Punched Above Gear Weight:", "At ilvl 58 (lowest healer ilvl), pumped 285.4 HPS (181.6k effective, #3 healer, +6.4% vs 268.2 ±3 ilvl Resto med, n=41, 52 parse)."),
            ("Solid Buffs:", "Distilled Wisdom flask, Greater Mageblood Elixir, Gordok Green Grog, and Well Fed."),
        ],
        "fixes": [
            ("Stop Standing in Lava Cracks:", "Died to Lava Eruption on Fight 1 (8:59) AND Fight 2 (9:25, after eating Tail Sweep + Melee). Watch the floor fissures in Phase 3 and never stand behind Onyxia's tail."),
            ("Keep a Healthstone/Pot on Hotkey:", "Zero defensive potion/rune casts logged — a single Healthstone at 9:25 saves the death."),
        ],
        "notes_f2": "#3 HPS (181.6k); died 9:25 Lava/Tail",
        "notes_f1": "206.5 HPS; died 8:59 Lava Eruption",
    },
    {
        "name": "Efour Mafia",
        "overall": "B-",
        "overall_note": "-9.7% iLvl · Low Uptime",
        "strip": [
            ("Output vs iLvl", ("B-", "-9.7% vs ±2 med (38p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Efficiency", ("C+", "70.8% act · 22.0% OH")),
            ("Consumables", ("A-", "Wisdom + Owl + Food")),
        ],
        "summary": "Zero kill deaths and ultra-efficient 22.0% overheal (lowest in the raid), but 70.8% active time left nearly a third of the fight uncast — costing ~25 HPS vs the ±2 ilvl Holy Paladin median.",
        "well": [
            ("Laser-Efficient Sniping:", "22.0% overheal is by far the cleanest in the healer corps, proving almost every cast actually landed on missing health."),
            ("Zero Kill Deaths & Flasked:", "Survived the entire 10:36 kill cleanly with Distilled Wisdom, Elixir of the Owl, and Well Fed."),
        ],
        "fixes": [
            ("Always Be Casting (70.8% Active):", "Nearly 3 minutes of idle time on a 10:36 kill pulled you to 200.9 HPS (-9.7% vs 222.4 ±2 ilvl med, n=27). Keep Flash of Light rolling on the Main Tank — especially at 9:17 when Aludra dropped."),
            ("Bring Mana Runes/Pots:", "No mana potions or Dark Runes logged; keeping a Dark Rune ready lets you spam Flash of Light through Phase 3 without pausing."),
        ],
        "notes_f2": "22.0% OH (best!), 0 deaths; 70.8% act",
        "notes_f1": "231.5 HPS; died 13:01 post-enrage",
    },
    {
        "name": "Thien Starcaller",
        "overall": "C",
        "overall_note": "-24.1% iLvl · 6:47 Breath",
        "strip": [
            ("Output vs iLvl", ("C", "-24.1% vs ±2 med (19p)")),
            ("Survivability", ("C", "1-shot 6:47 Flame Breath")),
            ("Efficiency", ("C+", "90.6% act · 57.0% OH")),
            ("Consumables", ("A", "Wisdom + Sages + FP")),
        ],
        "summary": "Well-prepared with Distilled Wisdom and Fire Protection, and stayed active (90.6%), but 57.0% overheal and eating a 5,887 Flame Breath 1-shot at 6:47 tanked kill output to -24.1%.",
        "well": [
            ("Good Raid Prep:", "Distilled Wisdom, Elixir of the Sages, Greater Intellect, Well Fed, and Fire Protection."),
            ("Strong Wipe Endurance:", "257.8 HPS at 97.9% active on Fight 1, surviving all the way to 13:22 post-enrage."),
        ],
        "fixes": [
            ("Stay Out of Onyxia's Frontal Cone:", "At 6:47 (Phase 3 landing), ate a 5,887 Flame Breath 1-shot — wait for the tank to face Onyxia north before stepping in to heal."),
            ("Cut 57.0% Overheal:", "Highest overheal in the raid — stop blanketing topped melee and focus HoTs/heals on the active tank and Fireball targets."),
        ],
        "notes_f2": "57.0% OH; 1-shot Flame Breath 6:47",
        "notes_f1": "257.8 HPS, 97.9% act; died 13:22 enrage",
    },
    {
        "name": "Los Pants",
        "overall": "C",
        "overall_note": "-27.5% iLvl · 80% Act",
        "strip": [
            ("Output vs iLvl", ("C", "-27.5% vs ±2 med (15p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Efficiency", ("C+", "80.0% act · low HPS")),
            ("Consumables", ("B+", "Distilled Wisdom + Food")),
        ],
        "summary": "Stayed alive the whole kill with Distilled Wisdom active, but 168.2 HPS (-27.5% vs ±2 ilvl Holy Priest med, 15 parse) at 80.0% active means Zazzik is paying full Cartel wages for part-time healing.",
        "well": [
            ("Zero Kill Deaths:", "Avoided every Flame Breath, Fireball, and Lava Eruption on the 10:36 kill."),
            ("Flasked & Fed:", "Brought Distilled Wisdom and Well Fed."),
        ],
        "fixes": [
            ("Close the 20% Casting Gap:", "80.0% active time left over two minutes idle — compare with Pill Papa's 97.4% active and 302.3 HPS on the same class/spec. Keep Renew/Prayer/Flash Heal rolling through Phase 2 Fireballs and Phase 3 tank damage."),
            ("Add Cleric's + Mageblood:", "Stacking Greater Cleric's and Greater Mageblood alongside your flask boosts throughput cheaply."),
        ],
        "notes_f2": "168.2 HPS (15p), 80.0% act, 0 deaths",
        "notes_f1": "156.8 HPS; died 13:01 & 13:16 enrage",
    },

    # === DPS (22) — Sorted by Overall / vs ilvl % ===
    {
        "name": "Batmañ Darkñight",
        "overall": "A+",
        "overall_note": "80 Parse · +30.0% iLvl",
        "strip": [
            ("Output vs iLvl", ("A+", "+30.0% vs ±2 med (80p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "91.1% act · Sapper/Dyn")),
            ("Consumables", ("S", "Flask + 5 elixirs + 3 util")),
        ],
        "summary": "Highest Parse % in the entire 32-man raid (80 parse), 578.9 DPS (+30.0% vs ±2 ilvl Combat median), zero kill deaths, Flask of the Titans + Mongoose + Firewater + Sapper Charge — pure goblin profit.",
        "well": [
            ("Raid-Best Parse %:", "578.9 DPS (368.3k, #3 overall damage) — +30.0% over the 445.2 ±2 ilvl Combat Rogue median (n=153) for a raid-leading 80 parse."),
            ("Full Engineering & Consumable Stack:", "Flask of the Titans, Elixir of the Mongoose, Greater Strength, Winterfall Firewater, Greater Fortitude, Rumsey Rum, Well Fed, plus Goblin Sapper Charge, Dense Dynamite, and Healing Potion."),
            ("Clean Kill Execution:", "91.1% active and zero deaths on the kill after eating a 7:20 Flame Breath on Fight 1."),
        ],
        "fixes": [
            ("Watch Phase 3 Breath Angles:", "Only blemish on the night was the 7:20 Flame Breath 1-shot on the wipe — stay strictly glued to Onyxia's hind flank during P3 fear transitions."),
            ("Squeeze 3–4% More P2 Uptime:", "91.1% active is already strong for melee on Onyxia; keep ranged/thrown or whelp cleave rolling during air transitions."),
        ],
        "notes_f2": "80 parse (#1 in raid), 368.3k, 0 deaths",
        "notes_f1": "241.9 DPS; 1-shot Flame Breath 7:20",
    },
    {
        "name": "Honk Shoe",
        "overall": "A+",
        "overall_note": "ONYXIA MVP · +32.9%",
        "strip": [
            ("Output vs iLvl", ("A+", "+32.9% vs ±2 med (74p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A+", "97.8% act · 0:21 survivor")),
            ("Consumables", ("A-", "Supreme Power + Arcane")),
        ],
        "summary": "FIGHT 2 MVP: While the other three Arcane Mages turned to ash at 0:21, Honk Shoe stood in the right spot, stayed 97.8% active, and blasted 585.3 DPS (+32.9% vs ±2 ilvl med, #1 vs-ilvl in the raid).",
        "well": [
            ("Best Gear-Adjusted Output in the Raid:", "585.3 DPS (372.4k, #2 overall damage) — +32.9% above the 440.3 ±2 ilvl Arcane Mage median (n=168, 74 parse)."),
            ("Only Arcane Mage With a Functioning Compass:", "Dodged the 0:21 Flame Breath that deleted Daemon, Geezy, and Torine, then held 97.8% active with zero deaths (and survived to 13:50 on the wipe at 442.0 DPS!)."),
            ("Flasked & Ready:", "Flask of Supreme Power, Arcane Elixir, and Well Fed."),
        ],
        "fixes": [
            ("Upgrade Arcane Elixir → Greater Arcane:", "You already splurged on Flask of Supreme Power — swapping regular Arcane Elixir to Greater Arcane Elixir adds cheap spell power."),
            ("Keep a Mana Gem / Potion Ready:", "Zero potion/rune casts logged; a single Major Mana / Spellblasting Potion in Phase 3 pushes you past 600 DPS."),
        ],
        "notes_f2": "MVP! #1 vs ilvl (+32.9%), 97.8% act",
        "notes_f1": "442.0 DPS, 96.6% act; died 13:50 enrage",
    },
    {
        "name": "Kaya Wolfe",
        "overall": "A+",
        "overall_note": "+29.5% iLvl · 73 Parse",
        "strip": [
            ("Output vs iLvl", ("A+", "+29.5% vs ±2 med (73p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "95.4% act · 0 deaths")),
            ("Consumables", ("A-", "Mongoose + Str + Firewater")),
        ],
        "summary": "524.0 DPS (+29.5% over the ±2 ilvl Feral Druid median, 73 parse) at 95.4% active with zero kill deaths — outdamaging fellow Feral Lumbro Jack by 120 DPS in the exact same ilvl 61 gear.",
        "well": [
            ("Elite Feral Output:", "524.0 DPS (333.4k, #5 raid DPS) — +29.5% above the 404.7 ±2 ilvl Feral median (n=144, 73 parse) with 95.4% active time."),
            ("Complete Melee Buff Stack:", "Elixir of the Mongoose, Greater Strength, Winterfall Firewater, Well Fed, Fire Protection, and Ez-Thro Dynamite."),
            ("Clean Phase 2 Adjustment:", "Ate a 3:41 Fireball on Fight 1, then played Fight 2 deathless."),
        ],
        "fixes": [
            ("Spread Earlier in Phase 2:", "Fight 1's 3:41 death came from double Fireball + Electroshock — spread 8+ yards from nearby melee as soon as Onyxia lifts off."),
            ("Keep Fire Protection Rolling in P2:", "Your Fire Protection potion was huge on Fight 2; time it right at 65% lift-off to eat a stray Fireball safely."),
        ],
        "notes_f2": "524.0 DPS (73p, +29.5% ilvl), 0 deaths",
        "notes_f1": "155.0 DPS; died 3:41 Fireball",
    },
    {
        "name": "Gördan Cole",
        "overall": "A",
        "overall_note": "#1 Raw DPS · 623.5",
        "strip": [
            ("Output vs iLvl", ("A-", "+9.4% vs ±2 med (57p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "93.7% act · 0 deaths")),
            ("Consumables", ("A+", "Mongoose+Juju+Firewater+6p")),
        ],
        "summary": "#1 raw damage in the entire 32-man raid at 623.5 DPS (396.7k, +9.4% vs the steep 570.1 ±2 ilvl Subtlety median), zero kill deaths, and 6 combat potions — the goblin shredder of Subtlety Rogues.",
        "well": [
            ("Top of the Raid Meters:", "623.5 DPS (396.7k, 7.33% of all raid damage) — #1 raw DPS on Onyxia and +9.4% over the toughest DPS median in the game (570.1 ±2 ilvl Sub Rogue, n=136)."),
            ("Heavy Consumable Commitment:", "Elixir of the Mongoose, Juju Power, Winterfall Firewater, Well Fed, 2x Major Frenzy Potion, and 4x Healing Potions."),
            ("93.7% Active & Deathless:", "Stayed glued to targets all fight without eating a single lethal mechanic on the kill."),
        ],
        "fixes": [
            ("Spread on Phase 2 Fireballs:", "Fight 1's 3:41 death was a 3.0s double-Fireball burst alongside Kaya Wolfe — stay >8 yards from other melee during air phase."),
            ("Push Sub Ceiling Toward 70+ Parse:", "With your consumables and 93.7% uptime, lining up Major Frenzy + cooldowns cleanly on P1 burn and P3 landing can push 670+ DPS."),
        ],
        "notes_f2": "#1 raid DPS (396.7k, 57p), 0 deaths",
        "notes_f1": "192.6 DPS; died 3:41 Fireball",
    },
    {
        "name": "Thorrn Forever",
        "overall": "A-",
        "overall_note": "+19.5% iLvl · Big Rebound",
        "strip": [
            ("Output vs iLvl", ("A", "+19.5% vs ±4 med (69p)")),
            ("Survivability", ("A", "0 kill deaths (3 on wipe)")),
            ("Mechanics", ("B+", "88.6% act · P2 fixed")),
            ("Consumables", ("A", "Supreme Power + Owl + FP")),
        ],
        "summary": "From Fight 1 Ball Dropper (3 deaths!) to Fight 2 #4 DPS: blasted 554.2 DPS (+19.5% vs ±4 ilvl Elemental med at ilvl 58, 69 parse) with zero kill deaths — Zazzik loves a mercenary who reads the repair bill.",
        "well": [
            ("Massive Ilvl-58 Punch:", "554.2 DPS (352.6k, #4 raid DPS) at just ilvl 58 — +19.5% over the 463.9 ±4 ilvl Elemental Shaman median (n=36, 69 parse)."),
            ("Night-and-Day Redemption:", "Went from 3 deaths / 144.0 DPS on Fight 1 to 0 deaths / 554.2 DPS on Fight 2."),
            ("Serious Caster Prep:", "Flask of Supreme Power, Elixir of the Owl, Arcane Elixir, Greater Mageblood, Well Fed, and Fire Protection."),
        ],
        "fixes": [
            ("Don't Repeat Fight 1's Hat-Trick:", "Three deaths on the wipe (2:43 Fireball, 4:38 Fireball, 6:38 Lava Eruption) cost the raid ~100k damage and helped push the 12:00 enrage. Keep Fight 2's spacing every pull."),
            ("Push Active Time Past 93%:", "88.6% active leaves ~70 seconds of Lightning Bolts on the table during Phase 2 movement."),
        ],
        "notes_f2": "#4 raid DPS (69p, +19.5% ilvl), 0 deaths",
        "notes_f1": "BALL DROPPER: 3 deaths (2:43, 4:38, 6:38)",
    },
    {
        "name": "Sirena Celese",
        "overall": "A-",
        "overall_note": "+16.0% iLvl · 64 Parse",
        "strip": [
            ("Output vs iLvl", ("A-", "+16.0% vs ±2 med (64p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("B+", "89.3% act · 0 deaths")),
            ("Consumables", ("B+", "Mongoose + Holy + Food")),
        ],
        "summary": "515.6 DPS (+16.0% vs ±2 ilvl Retribution median, 64 parse), zero kill deaths, and Mongoose + Holy Power + Dark Rune prep — clean, profitable Retribution work.",
        "well": [
            ("Strong Retribution Throughput:", "515.6 DPS (328.0k, #6 raid DPS) — +16.0% above the 444.3 ±2 ilvl Ret median (n=117, 64 parse)."),
            ("Zero Kill Deaths:", "Survived all 10:36 cleanly after getting caught by melee aggro at 9:16 on the wipe."),
            ("Solid Buffs:", "Elixir of the Mongoose, Elixir of Holy Power, Well Fed, and a Dark Rune."),
        ],
        "fixes": [
            ("Watch Threat in Phase 3:", "On Fight 1 you died to Melee x3 at 9:16 — watch threat after Bellowing Roar / Knock Away resets."),
            ("Add Greater Strength / Firewater:", "Stacking Elixir of Giants/Greater Strength or Winterfall Firewater alongside Mongoose is cheap melee DPS."),
        ],
        "notes_f2": "515.6 DPS (64p, +16.0% ilvl), 0 deaths",
        "notes_f1": "293.0 DPS; died 9:16 Melee",
    },
    {
        "name": "Love Mesexy",
        "overall": "B+",
        "overall_note": "+10.1% iLvl · 9:21 Death",
        "strip": [
            ("Output vs iLvl", ("A-", "+10.1% vs ±2 med (55p)")),
            ("Survivability", ("C+", "Died 9:21 Melee (MT down)")),
            ("Mechanics", ("B+", "85.7% act · top F1 DPS")),
            ("Consumables", ("B+", "Mongoose + Str + Food")),
        ],
        "summary": "506.5 DPS (+10.1% vs ±2 ilvl Fury median, 55 parse) and #1 raw DPS on the wipe (497.0 DPS!), only losing the last 75 seconds of the kill when Onyxia pivoted after Aludra's 9:17 death.",
        "well": [
            ("Consistent Fury Pumping:", "506.5 DPS (+10.1% vs 460.2 ±2 ilvl Fury med, n=160, 55 parse) on the kill and 497.0 DPS (94.5% active) on the 13:58 wipe."),
            ("Clean Melee Elixirs:", "Elixir of the Mongoose, Greater Strength, Well Fed, and a Healing Potion."),
        ],
        "fixes": [
            ("LIP / Defensive Stance When MT Drops:", "Four seconds after Aludra died at 9:17, Onyxia turned and deleted you with 2 melee hits (7,437 in 1.8s). Keep a Limited Invulnerability Potion or Shield Wall macro ready when the MT drops."),
            ("Add Winterfall Firewater:", "Easy attack power boost to stack with Mongoose + Greater Strength."),
        ],
        "notes_f2": "506.5 DPS (+10.1%); melee'd 9:21 post-MT",
        "notes_f1": "497.0 DPS (#1 F1), 94.5% act; died 13:55",
    },
    {
        "name": "Exige Grimshadow",
        "overall": "B+",
        "overall_note": "+1.0% iLvl · Top Prep",
        "strip": [
            ("Output vs iLvl", ("B", "+1.0% vs ±2 med (45p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "95.3% act · 0 deaths")),
            ("Consumables", ("S", "Flask + 7 elixirs + 8 pots")),
        ],
        "summary": "499.9 DPS (+1.0% vs ±2 ilvl Affliction median), 95.3% active, zero kill deaths, and a walking Gadgetzan pharmacy (Flask of Supreme Power + 7 elixirs + 2 Spellblasting Pots + Healthstones) — steady, reliable profit.",
        "well": [
            ("Above-Median Affliction & High Uptime:", "499.9 DPS (318.1k, +1.0% vs 494.7 ±2 ilvl med, n=74, 45 parse) with 95.3% active time and zero kill deaths."),
            ("Best Caster Consumable Prep in Raid:", "Flask of Supreme Power, Burning Shadow, Greater Arcane, Fire Power, Shadow Power, Elixir of the Owl, Greater Mageblood, Greater Armor, Well Fed, Fire Protection, 2x Major Spellblasting Potion, and 3x Healthstones."),
        ],
        "fixes": [
            ("Turn Full Consumables Into 550+ DPS:", "With Supreme Power + Greater Arcane + Shadow Power + 2 Spellblasting Pots, 499.9 DPS means DoT uptime or Phase 2 multi-dotting (Onyxia + Lair Guards + whelps) has room to climb."),
            ("Spread Faster in Phase 2:", "Fight 1's 3:11 Fireball death cut you to 120 DPS — stay 8+ yards clear during air phase."),
        ],
        "notes_f2": "499.9 DPS (+1.0% ilvl), 95.3% act, full cons",
        "notes_f1": "120.0 DPS; died 3:11 Fireball",
    },
    {
        "name": "Lumbro Jack",
        "overall": "B",
        "overall_note": "-0.2% iLvl · Controller",
        "strip": [
            ("Output vs iLvl", ("B", "-0.2% vs ±2 med (47p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("B", "87.1% act · thumbsticks")),
            ("Consumables", ("C", "Well Fed only · 0 pots")),
        ],
        "summary": "404.0 DPS (-0.2% vs ±2 ilvl Feral med, 47 parse) and zero kill deaths — somehow matching the median on a gnomish twin-stick controller while bringing nothing but a plate of food.",
        "well": [
            ("Dead-Even With the ±2 iLvl Median:", "404.0 DPS vs 404.7 ±2 ilvl Feral median (n=144, -0.2%, 47 parse) with zero kill deaths — impressive thumbstick gymnastics."),
            ("Clean Phase 2 Adjustment:", "Died to Fireball at 4:27 on Fight 1, then stayed completely alive for all 10:36 of Fight 2."),
        ],
        "fixes": [
            ("Ditch the Gnomish Controller or Bind Elixirs to L1/R1:", "Fellow ilvl 61 Feral Kaya Wolfe hit 524.0 DPS (+29.5%) in the same junk gear — 120 DPS ahead of you! Half of that gap is your 87.1% active time from steering with thumbsticks, and the other half is bringing ONLY Well Fed to a 40-man raid."),
            ("Buy Mongoose + Greater Strength:", "No Mongoose, no Strength, no Firewater — even a goblin intern with joysticks can click two elixirs before pull."),
        ],
        "notes_f2": "404.0 DPS (-0.2% ilvl), 0 deaths; food only",
        "notes_f1": "132.0 DPS; died 4:27 Fireball",
    },
    {
        "name": "Kolz Kash",
        "overall": "B-",
        "overall_note": "-5.0% iLvl · 9:29 Death",
        "strip": [
            ("Output vs iLvl", ("B-", "-5.0% vs ±2 med (39p)")),
            ("Survivability", ("C+", "Died 9:29 Melee (MT down)")),
            ("Mechanics", ("B+", "89.7% act · 4x Heal Pot")),
            ("Consumables", ("B", "Mongoose + Str + 4x Pot")),
        ],
        "summary": "437.4 DPS (-5.0% vs ±2 ilvl Fury median, 39 parse) at 89.7% active with Mongoose + Greater Strength + 4 Healing Potions, only dropping at 9:29 during the post-Aludra threat scramble.",
        "well": [
            ("Steady Two-Pull Effort:", "437.4 DPS (-5.0% vs 460.2 ±2 ilvl Fury med, n=160) on the kill and a strong 447.5 DPS (94.0% active) on the 13:58 wipe."),
            ("Self-Sufficient Survival Instinct:", "Popped 4 Healing Potions across the night alongside Mongoose and Greater Strength."),
        ],
        "fixes": [
            ("Don't Pull Aggro When the MT Drops:", "Died 12 seconds after Aludra fell (9:29, 7,865 melee in 1.8s) — throttle or pop LIP/Defensive Stance when the main tank dies."),
            ("Add Food + Firewater:", "No Well Fed buff logged; adding food + Winterfall Firewater closes the 5% gap to the Fury median immediately."),
        ],
        "notes_f2": "437.4 DPS (-5.0%); melee'd 9:29 post-MT",
        "notes_f1": "447.5 DPS, 94.0% act; died 13:15 enrage",
    },
    {
        "name": "Freaky Nasus",
        "overall": "C+",
        "overall_note": "-11.4% iLvl · Pirate Food",
        "strip": [
            ("Output vs iLvl", ("C+", "-11.4% vs ±2 med (33p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "97.8% act · 0 deaths")),
            ("Consumables", ("D+", "0 buff cons (Deviate!) · 3p")),
        ],
        "summary": "97.8% active and zero kill deaths for 410.7 DPS (-11.4% vs ±2 ilvl Shadow med), but brought Savory Deviate Delight instead of actual Shadow Power or Arcane Elixirs — Zazzik doesn't pay for pirate costumes.",
        "well": [
            ("High Uptime & Zero Kill Deaths:", "97.8% active time (#2 DPS uptime) with zero deaths on the kill, rebounding from Fight 1's 5:06 Deep Breath."),
            ("Used Mana & Health Tools:", "2x Dark Rune and 1x Healing Potion kept casting rolling through the 10:36 kill."),
        ],
        "fixes": [
            ("Swap Pirate Costumes for Real Elixirs:", "Zero combat buff consumables logged (only Savory Deviate Delight!). Elixir of Shadow Power + Greater Arcane Elixir + Well Fed would immediately erase the -11.4% gap vs the 463.5 ±2 ilvl Shadow median (n=121)."),
            ("Watch Phase 2 Breath Walls:", "Ate Deep Breath at 5:06 on Fight 1 (6,029 1-shot) — hug the side walls early when Onyxia repositions."),
        ],
        "notes_f2": "410.7 DPS (-11.4%), 97.8% act; 0 buff cons",
        "notes_f1": "168.1 DPS; 1-shot Deep Breath 5:06",
    },
    {
        "name": "Astijr Qc",
        "overall": "C",
        "overall_note": "-27.9% iLvl · 97% Act",
        "strip": [
            ("Output vs iLvl", ("C", "-27.9% vs ±3 med (15p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("A", "97.3% act · 0 deaths")),
            ("Consumables", ("C", "Greater Agi only · 0 pots")),
        ],
        "summary": "At ilvl 57 (lowest gear in the raid), stayed 97.3% active with zero kill deaths, but 342.9 DPS (-27.9% vs ±3 ilvl Marks med, 15 parse) shows rotation and buff gaps that gear alone can't excuse.",
        "well": [
            ("Rock-Solid Survivability & Uptime:", "97.3% active on the kill with zero deaths, and 96.3% active on the wipe (last raider standing at 13:58!)."),
            ("Consistent Output Across Both Pulls:", "358.7 DPS on the wipe and 342.9 DPS on the kill — steady, reliable presence."),
        ],
        "fixes": [
            ("Tighten Aimed/Multi/Auto Clipping:", "Even matched against ±3 ilvl Marks Hunters (475.4 med, n=15), 342.9 DPS is -27.9% behind — check shot weaving so Aimed Shot isn't clipping Auto Shots, and keep pet alive on Onyxia/adds."),
            ("Upgrade Consumables:", "Only Greater Agility logged — add Well Fed, Elixir of the Mongoose, and a mana potion/rune for 10-minute fights."),
        ],
        "notes_f2": "342.9 DPS (-27.9% vs ±3 med), 97.3% act",
        "notes_f1": "358.7 DPS, 96.3% act; last dead 13:58",
    },
    {
        "name": "Astraeos Starfall",
        "overall": "C",
        "overall_note": "-28.7% iLvl · ilvl 64!",
        "strip": [
            ("Output vs iLvl", ("C", "-28.7% vs ±2 med (15p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("B+", "92.0% act · 0 deaths")),
            ("Consumables", ("C", "Burning Shadow only · 0p")),
        ],
        "summary": "Highest item level in the entire 32-man raid (ilvl 64!) yet posted 353.6 DPS (-28.7% vs ±2 ilvl Affliction med, 15 parse) with only Burning Shadow — Zazzik's ±2 ilvl scale shows gear isn't the excuse.",
        "well": [
            ("Zero Kill Deaths & High Endurance:", "92.0% active and zero deaths on the kill, plus 96.0% active on the wipe (survived until 13:57 enrage)."),
        ],
        "fixes": [
            ("Same Junk Gear, No Excuses — Close the 146 DPS Gap:", "At ilvl 64, you outgear Exige Grimshadow (ilvl 60, 499.9 DPS) by 4 item levels yet trailed by 146 DPS. Audit DoT uptimes (Corruption, Curse, Agony/Immolate), Shadow Bolt fillers, and Phase 2 multi-dotting."),
            ("Bring Real Raid Consumables:", "Only Burning Shadow logged (no Well Fed, no Shadow Power, no Greater Arcane, no Flask) — throwing away ~70+ spell power in a 40-man raid."),
        ],
        "notes_f2": "ilvl 64 (#1 gear) but 353.6 DPS (-28.7%)",
        "notes_f1": "333.5 DPS, 96.0% act; died 13:57 enrage",
    },
    {
        "name": "Jmidski Swiftmane",
        "overall": "C-",
        "overall_note": "-33.5% iLvl · 15 Parse",
        "strip": [
            ("Output vs iLvl", ("C-", "-33.5% vs ±2 med (15p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("B", "87.5% act · 0 deaths")),
            ("Consumables", ("B-", "Owl + Mageblood + Food")),
        ],
        "summary": "Zero kill deaths and brought Owl + Mageblood + Well Fed, but 329.6 DPS (-33.5% vs ±2 ilvl Balance median, 15 parse) at 87.5% active left 166 DPS on the cavern floor.",
        "well": [
            ("Clean Kill Survival:", "Rebounded from a 3:24 Fireball death on Fight 1 to play Fight 2 completely deathless."),
            ("Basic Caster Buffs Present:", "Elixir of the Owl, Greater Mageblood Elixir, and Well Fed."),
        ],
        "fixes": [
            ("Audit Balance Rotation & Uptime:", "329.6 DPS vs the 495.7 ±2 ilvl Balance median (n=55) is -33.5% with zero deaths — tighten Starfire/Wrath/Moonfire cadence, minimize Phase 2 movement gaps (87.5% active), and multi-dot Lair Guards."),
            ("Add Greater Arcane Elixir:", "Owl + Mageblood helps mana, not spell power — Greater Arcane Elixir or Flask of Supreme Power is where the DPS lives."),
        ],
        "notes_f2": "329.6 DPS (-33.5% ilvl, 15p), 0 deaths",
        "notes_f1": "86.0 DPS; died 3:24 Fireball",
    },
    {
        "name": "Andreas Téknontheo",
        "overall": "D+",
        "overall_note": "-40.4% iLvl · 7:16 Death",
        "strip": [
            ("Output vs iLvl", ("D", "-40.4% vs ±2 med (15p)")),
            ("Survivability", ("C", "Died 7:16 Tail+Breath")),
            ("Mechanics", ("D+", "58.8% act · 2 pulls dead")),
            ("Consumables", ("C+", "Str + Food + 1x Heal Pot")),
        ],
        "summary": "Ate Tail Sweep into Flame Breath at 7:16 on the kill (after dying to Fireball at 4:24 on the wipe), finishing at 273.4 DPS (-40.4% vs ±2 ilvl Fury med) and 58.8% active.",
        "well": [
            ("Basic Melee Prep:", "Brought Greater Strength, Well Fed, and a Healing Potion."),
        ],
        "fixes": [
            ("Stay Off the Tail AND Out of the Breath:", "At 7:16 you ate Tail Sweep AND Flame Breath (7,742 dmg over 16.5s) — stand strictly on Onyxia's mid-side flank, never behind the tail or in front of her head."),
            ("Fix 58.8% Active Time:", "Even accounting for the 7:16 death (~68% of the fight), 58.8% active means significant Phase 2 downtime — cleave whelps/Lair Guards while she's airborne and add Elixir of the Mongoose."),
        ],
        "notes_f2": "273.4 DPS (-40.4%), 58.8% act; died 7:16",
        "notes_f1": "105.6 DPS; died 4:24 Fireball",
    },
    {
        "name": "Noxis Silverbane",
        "overall": "D+",
        "overall_note": "-40.7% iLvl · 5:26 Death",
        "strip": [
            ("Output vs iLvl", ("D", "-40.7% vs ±2 med (11p)")),
            ("Survivability", ("C", "Died 5:26 Fireball x2")),
            ("Mechanics", ("D+", "51.1% act · P2 death")),
            ("Consumables", ("A-", "Shadow + GrArc + SpellPot")),
        ],
        "summary": "Brought great Shadow consumables (Shadow Power, Greater Arcane, Mageblood, Major Spellblasting Pot), then ate two Fireballs in 6 seconds at 5:26 — turning a luxury buff stack into 274.9 DPS (-40.7%).",
        "well": [
            ("Strong Consumable Investment:", "Shadow Power, Greater Arcane Elixir, Greater Mageblood, Well Fed, and a Major Spellblasting Potion (plus Mongoose)."),
            ("Solid Fight 1 Pace:", "352.2 DPS over 72.7% active on the wipe before dying at 10:04."),
        ],
        "fixes": [
            ("Spread & Shield on Phase 2 Fireballs:", "Died at 5:26 to Fireball x2 (6,388 over 6.0s) — stay >8 yards from teammates, pop Power Word: Shield + Fade/Fire Protection when targeted, and don't let 5 minutes of Phase 3 go uncast."),
            ("Drop Mongoose on a Shadow Priest:", "Elixir of the Mongoose does nothing for Shadow spells — save that gold for Flask of Supreme Power or Fire Protection Potions!"),
        ],
        "notes_f2": "274.9 DPS (-40.7%), 51.1% act; died 5:26",
        "notes_f1": "352.2 DPS, 72.7% act; died 10:04 Melee",
    },
    {
        "name": "Holy Pit",
        "overall": "D+",
        "overall_note": "-43.5% iLvl · 0 Deaths",
        "strip": [
            ("Output vs iLvl", ("D", "-43.5% vs ±2 med (9p)")),
            ("Survivability", ("S", "0 kill deaths")),
            ("Mechanics", ("C-", "74.1% act · 0 deaths")),
            ("Consumables", ("C", "Well Fed only · 0 pots")),
        ],
        "summary": "Survived all 10:36 with zero deaths, yet only cast 74.1% of the fight for 261.9 DPS (-43.5% vs ±2 ilvl Shadow med, 9 parse) — over two and a half minutes of standing around admiring Onyxia's scales.",
        "well": [
            ("Zero Kill Deaths:", "Learned from Fight 1's 5:06 Deep Breath 1-shot and stayed alive for the entire kill."),
        ],
        "fixes": [
            ("Fix 74.1% Active Time:", "Dying explains low DPS; staying alive all fight at 74.1% active does not. Keep Shadow Word: Pain, Mind Blast, and Mind Flay rolling nonstop — especially on Onyxia and Lair Guards in Phase 2."),
            ("Bring Shadow Power + Mana Tools:", "Only Well Fed logged (zero elixirs, zero runes/pots). If mana forced the 26% idle time, bring Dark Runes + Greater Mageblood + Elixir of Shadow Power."),
        ],
        "notes_f2": "261.9 DPS (-43.5%, 9p), 74.1% act, 0 dth",
        "notes_f1": "119.3 DPS; 1-shot Deep Breath 5:06",
    },
    {
        "name": "Kaze Moonstalker",
        "overall": "D+",
        "overall_note": "-47.7% iLvl · 4:54 Death",
        "strip": [
            ("Output vs iLvl", ("D", "-47.7% vs ±2 med (8p)")),
            ("Survivability", ("C", "Died 4:54 Fireball x2")),
            ("Mechanics", ("D+", "45.3% act · F1 MVP!")),
            ("Consumables", ("C+", "Mongoose + Demonic Rune")),
        ],
        "summary": "Carried Fight 1 as Wipe MVP (495.6 DPS, only survivor of the 13:58 wipe!), then ate back-to-back Fireballs at 4:54 on the kill — slashing Fight 2 to 249.4 DPS (-47.7% vs ±2 ilvl med, 8 parse).",
        "well": [
            ("Fight 1 Wipe MVP:", "495.6 DPS at 89.8% active and the ONLY player in the 32-man raid with zero deaths on the 13:58 wipe (textbook Feign Death)."),
            ("Elite Pace While Alive:", "249.4 DPS across only 45.3% active implies ~550 DPS while alive — you were on pace for a 75+ parse before 4:54."),
        ],
        "fixes": [
            ("Spread & Feign/Pot in Phase 2:", "At 4:54 you ate two Fireballs in 3.0s (6,918 dmg, only 272 healing) — spread >8 yards from other ranged and keep a Fire Protection Potion or Healthstone ready at 65%."),
            ("Add Food + Agility/Strength Buffs:", "Only Mongoose + 1 Demonic Rune logged; grab Well Fed before pull."),
        ],
        "notes_f2": "249.4 DPS (-47.7%, 8p); Fireball x2 4:54",
        "notes_f1": "WIPE MVP: 495.6 DPS, 0 deaths (sole survivor!)",
    },
    {
        "name": "Torine Tore",
        "overall": "F",
        "overall_note": "0:21 Flame Breath · 0p",
        "strip": [
            ("Output vs iLvl", ("F", "-96.7% vs ±2 med (0p)")),
            ("Survivability", ("F", "1-shot 0:21 Flame Breath")),
            ("Mechanics", ("F", "2.1% act · Frontal cone")),
            ("Consumables", ("A", "Supreme Power + 5 elixirs")),
        ],
        "summary": "Burned a Flask of Supreme Power and five elixirs just to stand in front of Onyxia's face 21 seconds into the pull and eat a 7,259 Flame Breath 1-shot — 14.8 DPS, 0 parse.",
        "well": [
            ("Great Fight 1 Pace & Full Prep:", "471.7 DPS on Fight 1 with Flask of Supreme Power, Greater Arcane, Fire Power, Mageblood, Greater Fortitude, and Well Fed — you clearly know how to pump when you're not standing in the boss's mouth."),
        ],
        "fixes": [
            ("Never Stand in Front of a Dragon on Pull:", "0:21 Flame Breath 1-shot (7,259 dmg) ended your kill after 2.1% active time. Wait for Aludra to turn Onyxia north before stepping into casting range, and always stand at her sides."),
            ("Stop Drinking Mongoose on a Mage:", "Elixir of the Mongoose was active — Agility/melee crit does nothing for Arcane Blast! Save that gold."),
        ],
        "notes_f2": "1-shot Flame Breath 0:21 (7,259); 0 parse",
        "notes_f1": "471.7 DPS, 64.7% act; died 9:52 Melee",
    },
    {
        "name": "Daemon Grimveil",
        "overall": "F",
        "overall_note": "0:21 Flame Breath · 0p",
        "strip": [
            ("Output vs iLvl", ("F", "-99.8% vs ±2 med (0p)")),
            ("Survivability", ("F", "1-shot 0:21 Flame Breath")),
            ("Mechanics", ("F", "0.2% act · Frontal cone")),
            ("Consumables", ("A-", "Supreme Power + Food")),
        ],
        "summary": "Popped a Flask of Supreme Power, walked straight into Onyxia's 0:21 Flame Breath for a 6,753 1-shot, and contributed 1.1 DPS (-99.8% vs ±2 ilvl med) — the most expensive nap in Dustwallow Marsh.",
        "well": [
            ("Flasked Up:", "Brought Flask of Supreme Power and Well Fed to the raid."),
        ],
        "fixes": [
            ("Check the Dragon's Facing Before Casting:", "Died at 0:21 with 0.2% active time alongside three other raiders in the exact same Flame Breath cone. Let the Main Tank establish north facing first."),
            ("Add Greater Arcane Elixir & Mana Pots:", "On Fight 1 you only hit 285.4 DPS (58.1% active) before dying at 9:21 — stack Greater Arcane Elixir with your flask and keep casting."),
        ],
        "notes_f2": "1-shot Flame Breath 0:21 (6,753); 1.1 DPS",
        "notes_f1": "285.4 DPS, 58.1% act; died 9:21 Melee",
    },
    {
        "name": "Sorry Apslar",
        "overall": "F",
        "overall_note": "0:21 Flame Breath · 0p",
        "strip": [
            ("Output vs iLvl", ("F", "-99.8% vs ±2 med (0p)")),
            ("Survivability", ("F", "1-shot 0:21 Flame Breath")),
            ("Mechanics", ("F", "1.7% act · Frontal cone")),
            ("Consumables", ("A-", "Mongoose+Juju+Firewater")),
        ],
        "summary": "Fully buffed with Mongoose, Juju Power, and Firewater, then sprinted into Onyxia's 0:21 Flame Breath for a 7,242 1-shot — 0.7 DPS (-99.8% vs ±2 ilvl Combat med), and ate Flame Breath on Fight 1 too (6:49)!",
        "well": [
            ("Proper Melee Buff Stack:", "Elixir of the Mongoose, Juju Power, Winterfall Firewater, Well Fed, Dense Dynamite, and Healing Potion."),
        ],
        "fixes": [
            ("Flame Breath Hit You on BOTH Pulls:", "1-shot by Flame Breath at 6:49 on Fight 1 AND 0:21 on Fight 2! As a melee Rogue, you should NEVER be in front of Onyxia's head — wait 3 seconds on pull for Aludra to turn her completely before engaging her flank."),
            ("Save Sprint/Evasion for Repositioning:", "If Onyxia turns during a pull or fear, immediately swing around her hind legs instead of greedily swinging in front."),
        ],
        "notes_f2": "1-shot Flame Breath 0:21 (7,242); 0.7 DPS",
        "notes_f1": "203.1 DPS; 1-shot Flame Breath 6:49",
    },
    {
        "name": "Geezy Longshanks",
        "overall": "F",
        "overall_note": "BALL DROPPER · 0.0 DPS",
        "strip": [
            ("Output vs iLvl", ("F", "0.0 DPS (-100% vs med)")),
            ("Survivability", ("F", "1-shot 0:21 Flame Breath")),
            ("Mechanics", ("F", "0.0% act · Zero damage")),
            ("Consumables", ("F", "0 buff cons · 0 pots")),
        ],
        "summary": "FIGHT 2 BALL DROPPER: Zero consumables, zero active time, zero damage dealt (0.0 DPS), and 1-shot by Flame Breath at 0:21 for 6,809 — Zazzik checked the ledger twice and you literally paid a repair bill to watch.",
        "well": [
            ("Showed Up to the Lair:", "At least you remembered your Drakefire Amulet and made it through the portal; landed 208.3 DPS on Fight 1 before Lava Eruption at 9:00."),
        ],
        "fixes": [
            ("Don't Stand in Front of Onyxia at 0:21:", "You died 21 seconds into the kill before landing a single point of damage (0.0 DPS). Stand on the sides, wait for the MT to turn her, and watch the boss facing."),
            ("Bring Actual Raid Consumables:", "Zero buff consumables and zero potions logged across the entire raid — bring Well Fed, Greater Arcane Elixir, and at minimum a Fire Protection Potion next lockout."),
        ],
        "notes_f2": "BALL DROPPER: 0.0 DPS, 0:21 Flame Breath",
        "notes_f1": "208.3 DPS; died 9:00 Lava Eruption",
    },
]

# Verify all 32 Onyxia players are covered!
f2_names = {p["name"] for p in F2["players"]}
coded_names = {p["name"] for p in ONYXIA_PLAYERS}
assert f2_names == coded_names, f"Mismatch! Missing: {f2_names - coded_names}, Extra: {coded_names - f2_names}"

# ---------------------------------------------------------------------------
# UBRS 10-PLAYER DATA (Fight 23 — 44:08 vs 41:54 median; no WCL rankings yet)
# ---------------------------------------------------------------------------
UBRS_PLAYERS = [
    {
        "name": "Gördan Cole", "role": "DPS", "cls": "Rogue", "spec": "Combat", "ilvl": 61, "guild": True,
        "overall": "S", "ti": None,
        "summary": "UBRS MVP: Swapped to Combat and shredded the spire at 319.0 DPS (+30.1% vs UBRS med), 0 deaths, 10 trash interrupts, and 532.3 DPS (76.9k) to solo-carry the Drakkisath bloodbath!",
        "well": "319.0 overall DPS (+30.1% vs 245.2 med), #1 on Rend (746.5), #1 on Drakkisath (532.3, 76.9k), 10 interrupts, 0 deaths.",
        "fixes": "Clean sweep — keep that Combat cleave spec handy for every dungeon run.",
    },
    {
        "name": "Richey Edwards", "role": "DPS", "cls": "Shaman", "spec": "Elemental", "ilvl": 63, "guild": False,
        "overall": "A", "ti": None,
        "summary": "Top pug mercenary: 262.2 DPS (+7.3% vs UBRS med), #1 on Emberseer (756.6) and The Beast (575.0), and survived the Drakkisath wipe-scare at 365.7 DPS with 0 deaths.",
        "well": "262.2 overall DPS (+7.3% vs 244.4 med), #1 on Emberseer & Beast, 52.9k on Drakkisath, 0 deaths.",
        "fixes": "Only 1 trash interrupt logged — weave Earth Shock on caster packs to match your Shaman peers.",
    },
    {
        "name": "Aludra Vashai", "role": "Tank", "cls": "Warrior", "spec": "Protection", "ilvl": 61, "guild": True,
        "overall": "B+", "ti": 82,
        "summary": "Tank Index 82/100 (B+): Solo-tanked a 44:08 10-man UBRS at 146.3 DPS (+5.6% vs UBRS Prot med), zero deaths through Emberseer/Rend/Beast, only falling at 42:39 on Drakkisath (20.9k dmg over 22.1s).",
        "well": "146.3 DPS (+5.6% vs 138.5 Prot med), 59% active, 0 deaths on all trash and first 3 bosses, 2 interrupts.",
        "fixes": "On Drakkisath (42:39 death, 20.9k dmg), roll Shield Wall/Last Stand before Conflagration + Melee overlaps.",
    },
    {
        "name": "Void Khryses", "role": "Healer", "cls": "Priest", "spec": "Holy", "ilvl": 61, "guild": False,
        "overall": "A-", "ti": None,
        "summary": "Clutch pug healer: 169.0 overall HPS (-8.1% vs med across low-damage trash), then went nuclear on The Beast (524.8 HPS) and Drakkisath (494.6 HPS, 18.5% OH!) with 0 deaths.",
        "well": "0 deaths, 494.6 HPS at a surgical 18.5% overheal on Drakkisath, 524.8 HPS on The Beast.",
        "fixes": "Try to catch Aludra's 42:39 Drakkisath spike earlier (only 11.4k healed across 22.1s of 20.9k incoming).",
    },
    {
        "name": "Pill Papa", "role": "Healer", "cls": "Priest", "spec": "Holy", "ilvl": 62, "guild": True,
        "overall": "B+", "ti": None,
        "summary": "Zero deaths, #1 healer on The Beast (546.8 HPS, 30.2% OH), 3 boss dispels, and 365.2 HPS on Drakkisath — overall 154.9 HPS (-15.8% vs med) only dipped because trash barely hurt.",
        "well": "0 deaths, 546.8 HPS on The Beast, 365.2 HPS on Drakkisath, 3 boss dispels, 72% active.",
        "fixes": "Keep Flash Heal pre-cast on the solo tank during Drakkisath's Conflagration windows so Aludra doesn't drop at 42:39.",
    },
    {
        "name": "Drayks Ham", "role": "DPS", "cls": "Shaman", "spec": "Enhancement", "ilvl": 55, "guild": False,
        "overall": "B+", "ti": None,
        "summary": "Ilvl 55 pug who earned every copper: 216.9 DPS (-2.0% vs UBRS med), #1 interrupter in the run (13 trash kicks!), and 644.9 DPS on Rend before dying at 43:12 after the tank fell on Drakkisath.",
        "well": "13 interrupts (#1 in run!), 216.9 DPS (-2.0% vs 221.3 med) in ilvl 55 gear, 644.9 DPS on Rend.",
        "fixes": "Watch Drakkisath cleave/melee once the tank drops (43:12 death).",
    },
    {
        "name": "Lumbro Jack", "role": "DPS", "cls": "Druid", "spec": "Feral", "ilvl": 61, "guild": True,
        "overall": "B", "ti": None,
        "summary": "167.4 DPS (+2.5% vs UBRS Feral med) with 511.2 on Emberseer and 468.9 on Rend, then heroically soaked 21.7k damage (2x Conflagration + Thunderclap) trying to off-tank Drakkisath on a controller before dying at 43:16.",
        "well": "+2.5% vs 163.3 Feral med, strong Emberseer/Rend/Beast boss damage, stepped in to soak Drakkisath after Aludra fell.",
        "fixes": "37% overall active time screams controller-induced pull lag — get into melee faster on trash packs instead of steering with joysticks!",
    },
    {
        "name": "Exige Grimshadow", "role": "DPS", "cls": "Warlock", "spec": "Affliction", "ilvl": 60, "guild": True,
        "overall": "B-", "ti": None,
        "summary": "Strong boss killer (622.4 on Rend, 512.7 on Emberseer, 325.8 / 47.1k on Drakkisath), dragged down to 187.2 overall (-11.3% vs med) by 40% active on fast-dying trash and a 43:18 post-tank melee death.",
        "well": "622.4 DPS on Rend, 512.7 on Emberseer, #3 damage on Drakkisath (47.1k) before dying at 43:18.",
        "fixes": "Trash packs die too fast for full DoT ramps — weave Hellfire/Shadowburn/direct casts to push 40% active higher.",
    },
    {
        "name": "Sirena Celese", "role": "DPS", "cls": "Paladin", "spec": "Retribution", "ilvl": 61, "guild": True,
        "overall": "C+", "ti": None,
        "summary": "Solid through the first 3 bosses (523.9 on Rend, 427.3 on Beast, 203.9 overall / -8.9% vs med), then kicked off the Drakkisath bloodbath by dying first at 42:00 (Strike/Melee, 13.4 DPS).",
        "well": "205.2 trash DPS, 523.9 on Rend, 427.3 on The Beast, 0 deaths until Drakkisath.",
        "fixes": "UBRS Drakkisath Ball Dropper: pulled melee/Strike aggro at 42:00 (14.3k dmg over 15.6s) — watch threat on pull and use Divine Shield before dying!",
    },
    {
        "name": "Sicish Thunderballs", "role": "DPS", "cls": "Shaman", "spec": "Enhancement", "ilvl": 60, "guild": False,
        "overall": "C+", "ti": None,
        "summary": "Great utility with 7 trash interrupts and 457.5 DPS on The Beast, but 188.5 overall DPS (-14.8% vs med) trailed ilvl 55 Enhance pug Drayks Ham by 28 DPS and ate Drakkisath melee/Flamestrike at 43:26.",
        "well": "7 interrupts (#3 in run), #3 DPS on The Beast (457.5), 35.5k on Drakkisath.",
        "fixes": "Keep Windfury/Stormstrike uptime rolling on trash and Rend (376.8 vs Drayks's 644.9) and step out of Drakkisath Flamestrikes.",
    },
]

# ---------------------------------------------------------------------------
# Save ilvl_medians.json
# ---------------------------------------------------------------------------
ilvl_summary = {
    "total_players": len(ANALYSIS["ilvl_results"]),
    "within_2": sum(1 for r in ANALYSIS["ilvl_results"] if not r.get("fallback") and r.get("window") == 2),
    "within_3": sum(1 for r in ANALYSIS["ilvl_results"] if not r.get("fallback") and r.get("window") == 3),
    "within_4": sum(1 for r in ANALYSIS["ilvl_results"] if not r.get("fallback") and r.get("window") == 4),
    "fallbacks": sum(1 for r in ANALYSIS["ilvl_results"] if r.get("fallback")),
    "min_n": min(r["n"] for r in ANALYSIS["ilvl_results"] if r.get("n")),
    "max_n": max(r["n"] for r in ANALYSIS["ilvl_results"] if r.get("n")),
    "median_n": sorted(r["n"] for r in ANALYSIS["ilvl_results"] if r.get("n"))[len(ANALYSIS["ilvl_results"]) // 2],
}
json.dump({
    "report": "34tMWaV7XzCR28nm",
    "method": (
        "WCL Forever zone 3001 statistics have no item-level bracket filter. For each Onyxia player/kill/played spec+role, "
        "take the top-200 WCL character ranking rows (ilvl = mean equipped itemLevel excluding ilvl<=1 and tabards). "
        "Drop null-ilvl and duplicate rows. Bracket = rows within ±2 ilvl (widen to ±3, ±4 if n<15; else all-ilvl fallback). "
        "ilvl factor = median(bracket)/median(all). ilvl-adjusted median = all-ilvl 50th-percentile median x factor. "
        "vs ilvl % = player amount / ilvl-adjusted median x 100. UBRS has no WCL rankings open yet, so all-ilvl UBRS medians (boss 10255) are used."
    ),
    "summary": ilvl_summary,
    "results": ANALYSIS["ilvl_results"],
}, open(ILVL_OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------------------
# HTML / CSS BUILDER (Clean, crisp 21-page layout, zero overflow!)
# ---------------------------------------------------------------------------
CSS = """
@page { size: letter portrait; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Inter", "DejaVu Sans", Arial, sans-serif; color: #1e293b; background: #fff; font-size: 7.5pt; line-height: 1.32; }
.page { width: 8.5in; height: 11in; position: relative; page-break-after: always; overflow: hidden; background: #fff; }
.page.last-page { page-break-after: auto; }
.page-inner { padding: 0.36in 0.42in 0.44in 0.42in; height: 100%; display: flex; flex-direction: column; }

/* Cover Banner */
.cover-banner { background: linear-gradient(135deg, #0f291e 0%, #143d2c 55%, #1c4d35 100%); color: #fff; border-radius: 8px; padding: 11px 14px; display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid #d4a017; margin-bottom: 8px; }
.cover-kicker { font-size: 6.3pt; text-transform: uppercase; letter-spacing: 1.2px; color: #f5d061; font-weight: 700; margin-bottom: 2px; }
.cover-title { font-size: 15.5pt; font-weight: 800; letter-spacing: -0.3px; line-height: 1.1; }
.cover-sub { font-size: 7.3pt; color: #cbd5e1; margin-top: 3px; }
.auditor-stamp { background: rgba(212, 160, 23, 0.14); border: 1.5px solid #d4a017; border-radius: 6px; padding: 6px 10px; text-align: right; min-width: 175px; }
.stamp-label { font-size: 5.5pt; letter-spacing: 1px; color: #f5d061; font-weight: 700; }
.stamp-name { font-size: 10.5pt; font-weight: 800; color: #fff; }
.stamp-role { font-size: 5.8pt; color: #e2e8f0; }

/* Summary KPI Cards */
.summary-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; margin-bottom: 7px; }
.kpi { background: #f8fafc; border: 1px solid #e2e8f0; border-top: 2.5px solid #14532d; border-radius: 6px; padding: 6px 8px; }
.kpi.gold { border-top-color: #d4a017; }
.kpi.red { border-top-color: #b91c1c; }
.kpi-label { font-size: 5.8pt; text-transform: uppercase; letter-spacing: 0.6px; color: #64748b; font-weight: 700; }
.kpi-val { font-size: 11.5pt; font-weight: 800; color: #0f172a; margin-top: 1px; }
.kpi-sub { font-size: 5.9pt; color: #475569; margin-top: 1px; }

/* Cover Roast & Method Box */
.cover-roast { background: #fffbeb; border: 1px solid #fcd34d; border-left: 3.5px solid #d4a017; border-radius: 5px; padding: 7px 10px; font-size: 7.0pt; line-height: 1.35; margin-bottom: 7px; color: #1e293b; }
.opener-tag { font-size: 6.0pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.7px; color: #92400e; }
.method-strip { background: #f0fdf4; border: 1px solid #bbf7d0; border-left: 3.5px solid #15803d; border-radius: 5px; padding: 6px 9px; font-size: 6.6pt; line-height: 1.32; margin-bottom: 7px; color: #14532d; }

/* Section titles */
.sec-title { font-size: 8.6pt; font-weight: 800; color: #0f291e; border-bottom: 1.5px solid #d4a017; padding-bottom: 2px; margin: 6px 0 5px 0; text-transform: uppercase; letter-spacing: 0.5px; }

/* Tables */
table.score-table { width: 100%; border-collapse: collapse; font-size: 6.5pt; margin-bottom: 6px; }
table.score-table th { background: #0f291e; color: #fff; font-weight: 700; padding: 3.5px 4px; text-align: center; font-size: 6.0pt; line-height: 1.15; }
table.score-table th.left, table.score-table td.left { text-align: left; }
table.score-table td { padding: 3px 4px; border-bottom: 1px solid #e2e8f0; text-align: center; vertical-align: middle; }
table.score-table tr:nth-child(even) td { background: #f8fafc; }
table.score-table tr.role-sep td { background: #ecfdf5; color: #065f46; font-weight: 800; font-size: 6.0pt; text-transform: uppercase; letter-spacing: 0.6px; text-align: left; padding: 2.5px 5px; }

/* Grade Pills */
.gp { display: inline-block; min-width: 21px; padding: 1px 4px; border-radius: 3px; font-weight: 800; font-size: 6.3pt; text-align: center; }
.g-s { background: #fef08a; color: #854d0e; border: 1px solid #eab308; }
.g-a { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
.g-b { background: #dbeafe; color: #1e40af; border: 1px solid #93c5fd; }
.g-c { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
.g-d { background: #ffedd5; color: #9a3412; border: 1px solid #fdba74; }
.g-f { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
.pos { color: #15803d; font-weight: 700; }
.neg { color: #b91c1c; font-weight: 700; }

/* Role Badges */
.rbadge { display: inline-block; padding: 1px 5px; border-radius: 3px; font-size: 5.8pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.4px; }
.badge-tank { background: #dbeafe; color: #1e3a8a; }
.badge-heal { background: #dcfce7; color: #14532d; }
.badge-dps { background: #fee2e2; color: #7f1d1d; }

/* Boss Cards */
.boss-card { border: 1px solid #cbd5e1; border-left: 4px solid #14532d; border-radius: 6px; padding: 7px 10px; margin-bottom: 7px; background: #fff; }
.boss-card.wipe-card { border-left-color: #b91c1c; background: #fef2f2; }
.boss-card-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; border-bottom: 1px solid #e2e8f0; padding-bottom: 3px; }
.boss-card-title { font-size: 9.0pt; font-weight: 800; color: #0f172a; }
.boss-card-meta { font-size: 6.7pt; color: #475569; }
.speed-pill { display: inline-block; padding: 1px 5px; border-radius: 3px; font-weight: 700; font-size: 6.2pt; }
.speed-slow { background: #fee2e2; color: #991b1b; }
.speed-fast { background: #dcfce7; color: #166534; }
.speed-na { background: #e2e8f0; color: #334155; }
.boss-story { font-size: 6.9pt; line-height: 1.34; color: #1e293b; margin-bottom: 5px; }
.boss-callouts { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.boss-mvp { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 4px 7px; font-size: 6.4pt; }
.boss-drop { background: #fef2f2; border: 1px solid #fecaca; border-radius: 4px; padding: 4px 7px; font-size: 6.4pt; }
.tag-mvp { display: inline-block; background: #15803d; color: #fff; font-size: 5.5pt; font-weight: 800; padding: 1px 4px; border-radius: 2px; margin-right: 4px; }
.tag-drop { display: inline-block; background: #b91c1c; color: #fff; font-size: 5.5pt; font-weight: 800; padding: 1px 4px; border-radius: 2px; margin-right: 4px; }

.method-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 4px; }
.method-card { background: #f8fafc; border: 1px solid #cbd5e1; border-top: 2.5px solid #14532d; border-radius: 5px; padding: 6px 8px; font-size: 6.4pt; line-height: 1.32; }
.method-card.gold { border-top-color: #d4a017; background: #fffbeb; }
.method-title { font-weight: 800; font-size: 6.8pt; color: #0f291e; margin-bottom: 2px; }

/* 2-Up Player Cards (Onyxia) */
.player-card { border: 1px solid #cbd5e1; border-radius: 7px; padding: 7px 9px; margin-bottom: 8px; background: #fff; flex: 1; display: flex; flex-direction: column; justify-content: space-between; overflow: hidden; }
.player-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1.5px solid #d4a017; padding-bottom: 3px; margin-bottom: 4px; }
.player-name { font-size: 10.5pt; font-weight: 800; color: #0f291e; }
.player-meta { font-size: 6.7pt; color: #475569; margin-left: 6px; font-weight: 600; }
.player-overall { display: flex; align-items: center; gap: 5px; }
.player-overall-lbl { font-size: 5.8pt; color: #64748b; text-transform: uppercase; font-weight: 700; }
.player-overall-pill { font-size: 9.5pt; font-weight: 800; padding: 1.5px 7px; border-radius: 4px; }

.one-liner { background: #fffbeb; border-left: 3px solid #d4a017; padding: 4px 7px; font-size: 6.6pt; font-style: italic; color: #1e293b; margin-bottom: 4px; border-radius: 0 4px 4px 0; }

.cat-strip { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; margin-bottom: 4px; }
.cat-card { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 4px; padding: 3px 4px; text-align: center; }
.cat-name { font-size: 5.3pt; text-transform: uppercase; color: #64748b; font-weight: 700; }
.cat-pill { display: inline-block; font-size: 7.0pt; font-weight: 800; padding: 0.5px 5px; border-radius: 3px; margin: 1px 0; }
.cat-note { font-size: 5.2pt; color: #475569; line-height: 1.15; }

/* Tank Index Box */
.ti-box { background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 5px; padding: 4px 6px; margin-bottom: 4px; }
.ti-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px; }
.ti-title { font-size: 6.1pt; font-weight: 800; color: #1e3a8a; text-transform: uppercase; }
.ti-pillars { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; }
.ti-p { background: #fff; border: 1px solid #dbeafe; border-radius: 3px; padding: 2.5px 4px; }
.ti-pn { font-size: 5.1pt; font-weight: 700; color: #1e40af; }
.ti-ps { font-size: 6.6pt; font-weight: 800; color: #0f172a; }
.ti-pd { font-size: 5.0pt; color: #475569; line-height: 1.15; }

/* Per-Boss Numbers Table */
table.pb { width: 100%; border-collapse: collapse; font-size: 5.8pt; margin-bottom: 4px; }
table.pb th { background: #1e293b; color: #fff; padding: 2.5px 2px; font-size: 5.1pt; text-align: center; line-height: 1.1; }
table.pb th.left, table.pb td.left { text-align: left; }
table.pb td { padding: 2.5px 2px; border-bottom: 1px solid #e2e8f0; text-align: center; vertical-align: middle; }
table.pb tr.wipe td { background: #fef2f2; color: #475569; }
table.pb td.boss { font-weight: 700; text-align: left; white-space: nowrap; }
table.pb td.note { text-align: left; font-size: 5.4pt; }
table.pb .nb { display: block; font-size: 4.8pt; color: #64748b; font-weight: 600; }

/* Well & Fixes 2-col */
.wf-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.wf-box { border-radius: 4px; padding: 4px 7px; font-size: 6.1pt; line-height: 1.28; }
.wf-well { background: #f0fdf4; border: 1px solid #bbf7d0; }
.wf-fix { background: #fef2f2; border: 1px solid #fecaca; }
.wf-title { font-size: 6.0pt; font-weight: 800; text-transform: uppercase; letter-spacing: 0.4px; margin-bottom: 2px; }
.wf-well .wf-title { color: #166534; }
.wf-fix .wf-title { color: #991b1b; }
.wf-box ul { padding-left: 11px; }
.wf-box li { margin-bottom: 2px; }

/* UBRS compact cards */
.ubrs-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.ubrs-card { border: 1px solid #cbd5e1; border-radius: 5px; padding: 5px 7px; font-size: 6.0pt; line-height: 1.25; background: #fff; }
.ubrs-card-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0; padding-bottom: 2px; margin-bottom: 3px; }
.ubrs-syn-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-bottom: 6px; }
.ubrs-syn { border: 1px solid #cbd5e1; border-left: 3px solid #14532d; border-radius: 5px; padding: 5px 7px; font-size: 6.1pt; line-height: 1.28; }
.ubrs-syn.blood { border-left-color: #b91c1c; background: #fef2f2; }

/* Footer */
.page-footer { position: absolute; bottom: 0.16in; left: 0.42in; right: 0.42in; display: flex; justify-content: space-between; font-size: 5.8pt; color: #64748b; border-top: 1px solid #e2e8f0; padding-top: 3px; }
"""

FOOT = "Zazzik Wizenblatt Performance Audit (v3 · ±2 iLvl Scale) · WoW Forever 1.60.1 · Log 34tMWaV7XzCR28nm · Dec 30, 2026"

def build_ledger_row(p_entry):
    nm = p_entry["name"]
    r = ILVL_BY_PLAYER[nm]
    role = r["role"]
    spec = r["spec"]
    ilvl = r["ilvl"]
    amt = r["amount"] or 0.0
    unit = "HPS" if role == "Healer" else "DPS"
    vs_imed = fmt_ratio(r["ilvl_pct"])
    dth = fmt_death(F2, nm)
    cg = p_entry["strip"][3][1][0]
    og = p_entry["overall"]
    if role == "Tank":
        ti = p_entry["tank_index"]
        col1 = f"<span class='gp {grade_class(ti['grade'])}'>{ti['grade']}</span> <span style='font-size:5.6pt;color:#1e40af'>({ti['score']})</span>"
    else:
        og_out = p_entry["strip"][0][1][0]
        col1 = f"<span class='gp {grade_class(og_out)}'>{og_out}</span>"
    surv_g = p_entry["strip"][1][1][0]
    mech_g = p_entry["strip"][2][1][0]
    pstr = str(r["parse_pct"]) if r["parse_pct"] is not None else "—"
    return (
        f"<tr>"
        f"<td class='left'><strong>{esc(nm)}</strong> <span style='color:#64748b;font-size:5.8pt'>({esc(spec)} · {ilvl})</span></td>"
        f"<td>{amt:.1f} {unit}</td>"
        f"<td>{vs_imed}</td>"
        f"<td>{pstr}</td>"
        f"<td>{col1}</td>"
        f"<td><span class='gp {grade_class(surv_g)}'>{surv_g}</span></td>"
        f"<td><span class='gp {grade_class(mech_g)}'>{mech_g}</span></td>"
        f"<td><span class='gp {grade_class(cg)}'>{cg}</span></td>"
        f"<td>{dth}</td>"
        f"<td><span class='gp {grade_class(og)}'>{og}</span></td>"
        f"<td class='left' style='font-size:5.8pt'>{esc(p_entry['overall_note'])}</td>"
        f"</tr>"
    )

def build_pb_rows(p_entry):
    nm = p_entry["name"]
    r = ILVL_BY_PLAYER[nm]
    role, cls, spec, ilvl = r["role"], r["class"], r["spec"], r["ilvl"]
    key = f"{cls}:{spec}"
    star = "*" if role == "Tank" else ""
    unit = "HPS" if role == "Healer" else "DPS"
    spec_s = f"{spec} ({'Heal' if role=='Healer' else 'Tank'})" if role in ("Healer","Tank") else spec

    # Fight 2 (Kill)
    if role == "Healer":
        d2 = F2["healing"].get(nm, {})
        v2 = d2.get("hps")
        act2 = d2.get("active_pct")
    else:
        d2 = F2["damage_done"].get(nm, {})
        v2 = d2.get("dps")
        act2 = d2.get("active_pct")
    med2 = r["all_ilvl_median"]
    wtxt = "" if r["window"] == 2 else f"±{r['window']} "
    adj_s = f"{r['ilvl_adjusted_median']:.1f}{star}<span class='nb'>{wtxt}n={r['n']}</span>" if not r.get("fallback") else f"{med2:.1f}<span class='nb'>no bracket</span>"
    parse_s = str(r["parse_pct"]) if r["parse_pct"] is not None else "—"
    out2_s = f"{v2:.1f} {unit}" if v2 is not None else f"0.0 {unit}"
    act2_s = f"{act2:.1f}%" if act2 is not None else "0.0%"
    vs_m2 = fmt_pct(v2 if v2 is not None else 0.0, med2)
    vs_i2 = fmt_ratio(r["ilvl_pct"]) if v2 is not None else "<span class='neg'>-100.0%</span>"

    row_kill = (
        f"<tr><td class='boss'>Onyxia (Kill 10:36)</td><td>{esc(spec_s)}</td><td>{ilvl}</td>"
        f"<td><strong>{out2_s}</strong></td><td>{med2:.1f}{star}</td><td>{vs_m2}</td><td>{parse_s}</td>"
        f"<td>{adj_s}</td><td>{vs_i2}</td><td>{act2_s}</td><td>{fmt_death(F2, nm)}</td>"
        f"<td class='note'>{esc(p_entry['notes_f2'])}</td></tr>"
    )

    # Fight 1 (Wipe 6.0%, 13:58)
    if role == "Healer":
        d1 = F1["healing"].get(nm, {})
        v1 = d1.get("hps")
        act1 = d1.get("active_pct")
    else:
        d1 = F1["damage_done"].get(nm, {})
        v1 = d1.get("dps")
        act1 = d1.get("active_pct")
    out1_s = f"{v1:.1f} {unit}" if v1 is not None else f"0.0 {unit}"
    act1_s = f"{act1:.1f}%" if act1 is not None else "0.0%"
    row_wipe = (
        f"<tr class='wipe'><td class='boss'>Onyxia (Wipe 6% · 13:58)</td><td>{esc(spec_s)}</td><td>{ilvl}</td>"
        f"<td>{out1_s}</td><td>{med2:.1f}{star}</td><td>{fmt_pct(v1, med2)}</td><td>—</td>"
        f"<td>—</td><td>—</td><td>{act1_s}</td><td>{fmt_death(F1, nm)}</td>"
        f"<td class='note'>{esc(p_entry['notes_f1'])}</td></tr>"
    )
    return row_kill + row_wipe

def render_player_card(p_entry):
    nm = p_entry["name"]
    r = ILVL_BY_PLAYER[nm]
    role, cls, spec, ilvl = r["role"], r["class"], r["spec"], r["ilvl"]
    og = p_entry["overall"]
    cats_html = "".join(
        f"<div class='cat-card'><div class='cat-name'>{esc(cn)}</div><div class='cat-pill {grade_class(g)}'>{esc(g)}</div><div class='cat-note'>{esc(nt)}</div></div>"
        for cn, (g, nt) in p_entry["strip"]
    )
    cats_html += f"<div class='cat-card'><div class='cat-name'>Overall</div><div class='cat-pill {grade_class(og)}'>{esc(og)}</div><div class='cat-note'>{esc(p_entry['overall_note'])}</div></div>"

    ti_html = ""
    if p_entry.get("tank_index"):
        ti = p_entry["tank_index"]
        ps = "".join(
            f"<div class='ti-p'><div class='ti-pn'>{esc(a)}</div><div class='ti-ps'>{esc(b)}</div><div class='ti-pd'>{esc(c)}</div></div>"
            for a, b, c in ti["pillars"]
        )
        ti_html = f"""
        <div class='ti-box'>
          <div class='ti-head'>
            <span class='ti-title'>Zazzik Tank Index — {esc(ti['scope'])}</span>
            <span class='gp {grade_class(ti['grade'])}'>{ti['score']} / 100 · {ti['grade']}</span>
          </div>
          <div class='ti-pillars'>{ps}</div>
        </div>"""

    well_li = "".join(f"<li><strong>{esc(t)}</strong> {esc(b)}</li>" for t, b in p_entry["well"])
    fix_li = "".join(f"<li><strong>{esc(t)}</strong> {esc(b)}</li>" for t, b in p_entry["fixes"])
    return f"""
    <div class='player-card'>
      <div>
        <div class='player-head'>
          <div>
            <span class='player-name'>{esc(nm)}</span>
            <span class='rbadge {role_class(role)}'>{esc(role)}</span>
            <span class='player-meta'>{esc(cls)} · {esc(spec)} · ilvl {ilvl}</span>
          </div>
          <div class='player-overall'>
            <span class='player-overall-lbl'>Overall</span>
            <span class='player-overall-pill {grade_class(og)}'>{esc(og)}</span>
          </div>
        </div>
        <div class='one-liner'>"{esc(p_entry['summary'])}"</div>
        <div class='cat-strip'>{cats_html}</div>
        {ti_html}
        <table class='pb'>
          <thead><tr>
            <th class='left'>Boss / Pull</th><th>Played Spec</th><th>iLvl</th><th>Output</th>
            <th>All-iLvl<br>Med</th><th>vs Med</th><th>Parse<br>%</th><th>±2 iLvl<br>Med (n)</th>
            <th>vs iLvl<br>Med</th><th>Active</th><th>Deaths</th><th class='left'>Notes &amp; Receipts</th>
          </tr></thead>
          <tbody>{build_pb_rows(p_entry)}</tbody>
        </table>
      </div>
      <div class='wf-grid'>
        <div class='wf-box wf-well'><div class='wf-title'>What They Did Well</div><ul>{well_li}</ul></div>
        <div class='wf-box wf-fix'><div class='wf-title'>Biggest Fixes</div><ul>{fix_li}</ul></div>
      </div>
    </div>"""

# Assemble all pages!
pages = []
TOTAL_PAGES = 21

# --- PAGE 1: Cover + Executive Summary + Methodology + Onyxia Tanks & Healers Ledger ---
tanks_heals_rows = "<tr class='role-sep'><td colspan='11'>Tanks (3) — Graded on Zazzik Tank Index (0–100)</td></tr>"
tanks_heals_rows += "".join(build_ledger_row(p) for p in ONYXIA_PLAYERS if ILVL_BY_PLAYER[p["name"]]["role"] == "Tank")
tanks_heals_rows += "<tr class='role-sep'><td colspan='11'>Healers (7) — Graded on HPS vs ±2 iLvl Class/Spec Median</td></tr>"
tanks_heals_rows += "".join(build_ledger_row(p) for p in ONYXIA_PLAYERS if ILVL_BY_PLAYER[p["name"]]["role"] == "Healer")

pages.append(f"""
<section class='page'>
  <div class='page-inner'>
    <div class='cover-banner'>
      <div>
        <div class='cover-kicker'>Steamwheedle Cartel Certified Raid &amp; Dungeon Audit · Report v3 (±2 Item-Level Scale)</div>
        <div class='cover-title'>Onyxia's Lair &amp; UBRS Performance Roast</div>
        <div class='cover-sub'>Wed Dec 30, 2026 · 9:18–11:37 PM CT · WoW Forever 1.60.1 · Warcraft Logs: 34tMWaV7XzCR28nm (32 Onyxia Raiders + 10-Man UBRS)</div>
      </div>
      <div class='auditor-stamp'>
        <div class='stamp-label'>CERTIFIED AUDIT BY</div>
        <div class='stamp-name'>Zazzik Wizenblatt</div>
        <div class='stamp-role'>Senior Auditor · Booty Bay &amp; Gadgetzan</div>
      </div>
    </div>

    <div class='summary-grid'>
      <div class='kpi'>
        <div class='kpi-label'>Onyxia Kill Time</div>
        <div class='kpi-val'>10:36 <span style='font-size:7.5pt;color:#b91c1c'>(+1:54)</span></div>
        <div class='kpi-sub'>vs 8:42 Forever median (46,287 kills)</div>
      </div>
      <div class='kpi red'>
        <div class='kpi-label'>Onyxia Wipe (Pull 1)</div>
        <div class='kpi-val'>6.0% <span style='font-size:7.5pt;color:#b91c1c'>(13:58)</span></div>
        <div class='kpi-sub'>35 deaths · Past 12:00 hard enrage</div>
      </div>
      <div class='kpi gold'>
        <div class='kpi-label'>Kill Deaths / 0:21 Cone</div>
        <div class='kpi-val'>12 <span style='font-size:7.5pt;color:#92400e'>(4 at 0:21!)</span></div>
        <div class='kpi-sub'>0 Deep Breath deaths on the kill</div>
      </div>
      <div class='kpi'>
        <div class='kpi-label'>UBRS Bonus Run</div>
        <div class='kpi-val'>44:08 <span style='font-size:7.5pt;color:#475569'>(41:54 med)</span></div>
        <div class='kpi-sub'>4/4 bosses · 6 deaths (all on Drakk)</div>
      </div>
    </div>

    <div class='cover-roast'>
      <span class='opener-tag'>Zazzik Wizenblatt's Executive Audit — "Same Junk Gear, No Excuses"</span><br>
      Listen up, you gold-bleeding mercenaries! My goblin interns scraped the ledgers from Booty Bay and what a circus: on Pull 1 you let seven Phase 2 Fireballs and a triple Deep Breath drag Onyxia past her <strong>12:00 hard enrage</strong> until she swept the floor at <strong>6.0%</strong>. On Pull 2 you cleaned up Phase 2 with <strong>ZERO Deep Breath deaths</strong> — right after <strong>FOUR DPS stood in front of her face at 0:21</strong> and got turned into charcoal before Geezy Longshanks could cast a single spell! Credit where gold is due: <strong>Honk Shoe (+32.9% vs ilvl med)</strong>, <strong>Batmañ Darkñight (80 parse)</strong>, <strong>Kaya Wolfe (+29.5%)</strong>, <strong>Pill Papa (+28.8%)</strong>, <strong>Gördan Cole (623.5 #1 DPS)</strong>, and <strong>Death Morph (90/100 Tank Index)</strong> dragged this 32-man roster over the finish line. Afterward, ten of you took a 44:08 victory lap through UBRS (covered on pages 20–21). Read your own repair bill!
    </div>

    <div class='method-strip'>
      <strong>Zazzik's ±2 Item-Level Scale (Methodology):</strong> Warcraft Logs Forever has <strong>no item-level bracket filter</strong>, so Zazzik built his own scale! For every Onyxia raider, we pulled the top-200 WCL Forever character rankings for their exact class/spec, extracted each parse's equipped ilvl, bracketed parses within <strong>±2 ilvl</strong> (widening to ±3 or ±4 only if n&lt;15), and scaled the 2-week 50th-percentile median by <code>median(bracket) ÷ median(all)</code>. Across all 32 raiders, sample sizes ran <strong>n=15 to 168 (median n=121)</strong>: 29 specs hit n≥15 inside ±2, 2 widened to ±3 (Mor Dekai n=41, Astijr Qc n=15), 1 widened to ±4 (Thorrn Forever n=36), and <strong>zero fallbacks</strong> were needed. Same junk gear, no excuses! <em>(UBRS has no WCL rankings open yet, so the UBRS section uses all-ilvl UBRS medians.)</em>
    </div>

    <div class='sec-title'>Onyxia Overall Ledger (Part 1 of 2) — Tanks &amp; Healers (10 of 32 Raiders)</div>
    <table class='score-table'>
      <thead><tr>
        <th class='left' style='width:22%'>Player (Spec · iLvl)</th><th>Kill Output</th><th>vs ±2<br>iLvl Med</th><th>Parse<br>%</th>
        <th>Tank Idx /<br>Output</th><th>Surv</th><th>Mech</th><th>Raid<br>Cons</th><th>Kill<br>Dth</th><th>Over-<br>all</th><th class='left' style='width:18%'>Key Highlight</th>
      </tr></thead>
      <tbody>{tanks_heals_rows}</tbody>
    </table>
    <div style='font-size:5.9pt;color:#64748b;margin-top:2px;'>
      * Tanks are graded strictly on the <strong>Zazzik Tank Index (0–100)</strong> and compared against tank-spec ±2 ilvl medians — never against pure DPS. Raid Consumables are weighted <strong>90% buff consumables / 10% potions</strong> (verified across Buffs, Auras, and Casts). Full 22-DPS Onyxia ledger continues on Page 2.
    </div>
    <footer class='page-footer'><span>{FOOT}</span><span>Page 1 of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

# --- PAGE 2: Onyxia Overall Ledger (Part 2 of 2 — All 22 DPS) ---
dps_rows = "<tr class='role-sep'><td colspan='11'>DPS (22) — Ranked by Overall Grade &amp; vs ±2 iLvl Class/Spec Median</td></tr>"
dps_rows += "".join(build_ledger_row(p) for p in ONYXIA_PLAYERS if ILVL_BY_PLAYER[p["name"]]["role"] == "DPS")

pages.append(f"""
<section class='page'>
  <div class='page-inner'>
    <div class='sec-title' style='margin-top:0'>Onyxia Overall Ledger (Part 2 of 2) — All 22 DPS Raiders</div>
    <table class='score-table'>
      <thead><tr>
        <th class='left' style='width:22%'>Player (Spec · iLvl)</th><th>Kill Output</th><th>vs ±2<br>iLvl Med</th><th>Parse<br>%</th>
        <th>Output<br>Grade</th><th>Surv</th><th>Mech</th><th>Raid<br>Cons</th><th>Kill<br>Dth</th><th>Over-<br>all</th><th class='left' style='width:19%'>Key Highlight</th>
      </tr></thead>
      <tbody>{dps_rows}</tbody>
    </table>
    <div class='cover-roast' style='margin-top:4px;'>
      <span class='opener-tag'>Zazzik's DPS Ledger Verdict</span><br>
      Notice the two completely different raids happening inside the same 32-man group: the top nine DPS (<strong>Honk Shoe, Batmañ Darkñight, Kaya Wolfe, Gördan Cole, Thorrn Forever, Sirena Celese, Love Mesexy, Exige Grimshadow, and even Lumbro Jack on a controller</strong>) all hit within 0.2% to +32.9% of their ±2 ilvl medians. Meanwhile, <strong>four DPS died at 0:21 to Flame Breath</strong> (Torine, Daemon, Sorry, Geezy — combining for 16.6 DPS total!) and another four died mid-fight to Phase 2 Fireballs or Phase 3 positioning. Keep the 0:21 quartet alive and this 10:36 kill instantly beats the 8:42 Forever median!
    </div>
    <footer class='page-footer'><span>{FOOT}</span><span>Page 2 of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

# --- PAGE 3: Onyxia Boss-by-Boss Ledger & Synopses ---
pages.append(f"""
<section class='page'>
  <div class='page-inner'>
    <div class='sec-title' style='margin-top:0'>Onyxia's Lair — Boss-by-Boss Ledger (Zone 3001 · 32 Raiders)</div>
    <table class='score-table'>
      <thead><tr>
        <th class='left'>Encounter / Pull</th><th>Result</th><th>Duration</th><th>Forever<br>Median</th><th>Kill Speed vs Median</th><th class='left'>Tanking &amp; Role Verification</th>
      </tr></thead>
      <tbody>
        <tr>
          <td class='left'><strong>Pull 1 · Onyxia (Wipe)</strong></td>
          <td><strong class='neg'>Wipe (6.0%)</strong></td>
          <td>13:58</td><td>8:42</td>
          <td><span class='speed-pill speed-slow'>Past 12:00 Enrage</span></td>
          <td class='left' style='font-size:6.0pt'>MT: Aludra Vashai (431.2k DT) · Co-Tank/Adds: Death Morph (280.1k) · OT: Nvek Josben (152.1k)</td>
        </tr>
        <tr>
          <td class='left'><strong>Pull 2 · Onyxia (Kill)</strong></td>
          <td><strong class='pos'>KILL (0%)</strong></td>
          <td>10:36</td><td>8:42</td>
          <td><span class='speed-pill speed-slow'>+1:54 slower (+21.8%)</span></td>
          <td class='left' style='font-size:6.0pt'>MT: Aludra Vashai (249.1k DT, fell 9:17) · Co-Tank/P3 Save: Death Morph (192.0k) · OT: Nvek Josben (172.3k)</td>
        </tr>
      </tbody>
    </table>

    <div class='sec-title'>Per-Boss Synopses — Fight Breakdown, MVP &amp; Ball Dropper</div>

    <div class='boss-card wipe-card'>
      <div class='boss-card-head'>
        <span class='boss-card-title'>Pull 1 — Onyxia (Wipe at 6.0% HP Remaining)</span>
        <span class='boss-card-meta'>35 Deaths · <strong>13:58</strong> · <span class='speed-pill speed-slow'>12:00 Hard Enrage Wipe</span></span>
      </div>
      <div class='boss-story'>
        <strong>What killed the 6.0% attempt:</strong> Early Phase 2 attrition dragged the raid straight into Onyxia's Forever-specific <strong>12:00 hard enrage timer</strong>. Between 2:43 and 4:38, <strong>seven raiders died to Phase 2 Fireballs</strong> (Thorrn Forever twice, Exige, Jmidski, Kaya, Gördan, Andreas, Lumbro), followed by a <strong>triple Deep Breath 1-shot at 5:06</strong> (Righteous Zarceous, Freaky Nasus, Holy Pit). Phase 3 bled another eight raiders to Lava Eruptions, Flame Breaths, and melee aggro (6:38–10:04). With half the DPS dead, Onyxia crossed 12:00 enraged and systematically cleaved/breathed the last 14 survivors from 12:42 to 13:58 with 6.0% HP left.
      </div>
      <div class='boss-callouts'>
        <div class='boss-mvp'><span class='tag-mvp'>MVP</span><strong>Kaze Moonstalker</strong> — 495.6 DPS (89.8% act) and the <strong>sole survivor (0 deaths)</strong> of a 35-death enrage wipe. Co-honors: <strong>Love Mesexy</strong> (497.0 DPS) &amp; <strong>Pill Papa</strong> (267.7 HPS).</div>
        <div class='boss-drop'><span class='tag-drop'>BALL DROPPER</span><strong>Thorrn Forever</strong> — <strong>3 deaths</strong> (2:43 Fireball, 4:38 Fireball, 6:38 Lava Eruption), 29.1% active, 144.0 DPS (-69.1% vs med), spearheading the P2 DPS bleed-out.</div>
      </div>
    </div>

    <div class='boss-card'>
      <div class='boss-card-head'>
        <span class='boss-card-title'>Pull 2 — Onyxia (KILL · 10:36)</span>
        <span class='boss-card-meta'>12 Deaths · <strong>10:36</strong> · vs 8:42 median: <span class='speed-pill speed-slow'>+1:54 slower (+21.8%)</span></span>
      </div>
      <div class='boss-story'>
        <strong>How the fight went:</strong> A comedy of errors at <strong>0:21</strong> instantly deleted <strong>four DPS to a single Flame Breath</strong> (Daemon Grimveil 6,753, Geezy Longshanks 6,809, Sorry Apslar 7,242, Torine Tore 7,259) before the fight even settled. From there, the remaining 28 raiders locked in: <strong>ZERO Deep Breath deaths</strong> in Phase 2 (only 2 Fireball deaths: Kaze 4:54, Noxis 5:26), clean whelp/Lair Guard control by Death Morph (421 Swipes) and Nvek Josben (85 Cleaves, 119 Thunder Claps), and strong Bellowing Roar fear-breaking from Aludra (22 Berserker Rages). At <strong>9:17</strong>, Aludra ate an 11,229 Knock Away + Flame Breath + Cleave burst (only 829 healing received), briefly dropping Love Mesexy (9:21) and Kolz Kash (9:29) before Death Morph and Nvek anchored the final 75 seconds for the 10:36 kill.
      </div>
      <div class='boss-callouts'>
        <div class='boss-mvp'><span class='tag-mvp'>MVP</span><strong>Honk Shoe</strong> — 585.3 DPS (<strong>+32.9% vs ±2 ilvl med</strong>, #1 gear-adjusted in raid, 97.8% act, 0 deaths) while all 3 other Arcane Mages died at 0:21! Co-honors: <strong>Batmañ Darkñight</strong> (80 parse, +30.0%) &amp; <strong>Pill Papa</strong> (302.3 HPS, +28.8%).</div>
        <div class='boss-drop'><span class='tag-drop'>BALL DROPPER</span><strong>Geezy Longshanks</strong> — <strong>0.0 DPS (-100.0%)</strong>, 0% active, zero consumables, 1-shot by Flame Breath at 0:21 before dealing a single point of damage (leading the 0:21 quartet with Daemon 1.1, Sorry 0.7, Torine 14.8 DPS).</div>
      </div>
    </div>

    <div class='method-grid'>
      <div class='method-card'>
        <div class='method-title'>Zazzik Tank Index Formula (0–100 → F to S+)</div>
        Tanks are never penalized for not doing DPS-class damage. Every tank is scored on four log-verifiable pillars:
        <strong>Threat &amp; Boss Control (30%)</strong>, <strong>Mitigation &amp; Survivability (30%)</strong>,
        <strong>Raid Protection &amp; Utility (20%)</strong>, and <strong>Tempo &amp; Tank-Spec Output vs ±2 iLvl Tank Median (20%)</strong>.
        Off-tanks (Death Morph, Nvek Josben) are graded on add/whelp control and P3 backup duty.
      </div>
      <div class='method-card gold'>
        <div class='method-title'>Raid Consumables Policy (90% Buffs / 10% Potions)</div>
        Onyxia is a real 40-man raid, so consumables count — weighted <strong>90% buff consumables</strong> (Flasks, Elixirs, Well Fed, Firewater, Juju, Oils) and only <strong>10% combat potions</strong>. We verified every raider across Buffs, Auras, and Casts (no bogus Fs). <strong>UBRS is not a raid</strong> and carries zero potion penalties.
      </div>
    </div>

    <div style='font-size:6.1pt;color:#475569;margin-top:8px;'>
      <strong>Note on Onyxia Forever Mechanics (1.60.1):</strong> 12-minute hard enrage timer; Phase 2 spawns two Onyxian Lair Guards alongside whelps; Greater Fire Protection Potion lasts 2 minutes (combat pot, not 1-hour pre-pot). Per-player audits for all 32 raiders follow on Pages 4–19 (2 per page), followed by the 10-man UBRS audit on Pages 20–21.
    </div>
    <footer class='page-footer'><span>{FOOT}</span><span>Page 3 of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

# --- PAGES 4–19: All 32 Onyxia Players (2 per page = 16 pages) ---
for idx in range(0, len(ONYXIA_PLAYERS), 2):
    p_num = 4 + (idx // 2)
    pair = ONYXIA_PLAYERS[idx:idx+2]
    cards_html = "".join(render_player_card(p) for p in pair)
    pages.append(f"""
<section class='page'>
  <div class='page-inner'>
    {cards_html}
    <footer class='page-footer'><span>{FOOT}</span><span>Page {p_num} of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

# --- PAGE 20: UBRS Section Overview, Roster Grade Table & Boss Synopses ---
ubrs_rows_html = ""
for u in UBRS_PLAYERS:
    nm, role, cls, spec = u["name"], u["role"], u["cls"], u["spec"]
    key = f"{cls}:{spec}"
    if role == "Healer":
        val = F23["healing"].get(nm, {}).get("hps") or 0
        act = F23["healing"].get(nm, {}).get("active_pct") or 0
        med = MEDIANS[10255]["hps"].get(key, {}).get("median") or 0
        unit = "HPS"
    elif role == "Tank":
        val = F23["damage_done"].get(nm, {}).get("dps") or 0
        act = F23["damage_done"].get(nm, {}).get("active_pct") or 0
        med = MEDIANS[10255]["tank_dps"].get(key, {}).get("median") or 0
        unit = "DPS*"
    else:
        val = F23["damage_done"].get(nm, {}).get("dps") or 0
        act = F23["damage_done"].get(nm, {}).get("active_pct") or 0
        med = MEDIANS[10255]["dps"].get(key, {}).get("median") or 0
        unit = "DPS"
    dth = fmt_death(F23, nm)
    kicks = UBRS_SEGS[-2]["interrupts"].get(nm, 0)
    tag = "" if u["guild"] else " <span style='font-size:5.2pt;color:#64748b'>[PUG]</span>"
    ti_s = f"TI {u['ti']}" if u["ti"] else "—"
    ubrs_rows_html += (
        f"<tr><td class='left'><strong>{esc(nm)}</strong>{tag} <span style='font-size:5.6pt;color:#64748b'>({esc(spec)} · {u['ilvl']})</span></td>"
        f"<td><span class='rbadge {role_class(role)}'>{role[:1]}</span></td>"
        f"<td><strong>{val:.1f}</strong> {unit}</td><td>{med:.1f}</td><td>{fmt_pct(val, med)}</td>"
        f"<td>{act:.0f}%</td><td>{kicks}</td><td>{dth}</td><td>{ti_s}</td>"
        f"<td><span class='gp {grade_class(u['overall'])}'>{u['overall']}</span></td></tr>"
    )

pages.append(f"""
<section class='page'>
  <div class='page-inner'>
    <div class='cover-banner' style='padding:8px 12px;margin-bottom:6px;'>
      <div>
        <div class='cover-kicker'>Bonus Dungeon Audit · Fight 23 · Continuous 10-Man Run</div>
        <div class='cover-title' style='font-size:13pt'>Upper Blackrock Spire (UBRS) — 44:08 Clear</div>
        <div class='cover-sub'>6 Guildies (Aludra, Gördan [Combat swap!], Sirena, Exige, Lumbro, Pill Papa) + 4 Pugs · Forever Median: 41:54 (+2:14 slower)</div>
      </div>
      <div class='auditor-stamp' style='min-width:155px;padding:4px 8px;'>
        <div class='stamp-label'>DUNGEON RULES</div>
        <div class='stamp-name' style='font-size:8.5pt'>No Potion Penalties</div>
        <div class='stamp-role'>All-iLvl Medians (No WCL Rankings Yet)</div>
      </div>
    </div>

    <div class='method-strip' style='margin-bottom:5px;'>
      <strong>UBRS Audit Note:</strong> UBRS is a 10-man dungeon, <strong>not a raid</strong> — zero potion penalties here (save your gold!). Warcraft Logs Forever has <strong>no UBRS rankings open yet</strong>, so there are no ±2 ilvl ranking rows; every player is compared against the <strong>all-ilvl UBRS 50th-percentile median</strong> (<code>zone 3000 / boss 10255</code>). Note Gördan Cole's smart <strong>Subtlety → Combat</strong> spec swap for dungeon cleave!
    </div>

    <div class='sec-title'>UBRS Overall Grade Table (All 10 Players · Fight 23)</div>
    <table class='score-table'>
      <thead><tr>
        <th class='left' style='width:27%'>Player (Spec · iLvl)</th><th>Role</th><th>Overall Out</th><th>UBRS<br>All-iLvl Med</th>
        <th>vs Med</th><th>Act</th><th>Trash<br>Kicks</th><th>Deaths</th><th>Tank<br>Idx</th><th>Grade</th>
      </tr></thead>
      <tbody>{ubrs_rows_html}</tbody>
    </table>

    <div class='sec-title'>UBRS Per-Boss Synopses (4 Killed · 1 Not Summoned · 6 Total Deaths)</div>
    <div class='ubrs-syn-grid'>
      <div class='ubrs-syn'>
        <strong>1. Pyroguard Emberseer — Clean Kill (0 Deaths)</strong><br>
        Smooth opener once the room event cleared (pulls 12 &amp; 14). <strong>MVP: Richey Edwards</strong> (756.6 DPS, 11.5k) &amp; <strong>Gördan Cole</strong> (622.1 DPS); Void Khryses led healing (230.2 HPS). <strong>Ball Dropper: None</strong> — clean execution across the board.
      </div>
      <div class='ubrs-syn'>
        <strong>2. Warchief Rend Blackhand — Clean Kill (0 Deaths)</strong><br>
        Fast burn with zero casualties. <strong>MVP: Gördan Cole</strong> (746.5 DPS, 23.8k) ahead of Richey (667.2), Drayks (644.9), and Exige (622.4). <strong>Ball Dropper: Sicish Thunderballs</strong> (376.8 DPS — trailed ilvl 55 Enhance pug Drayks by 268 DPS).
      </div>
      <div class='ubrs-syn'>
        <strong>3. The Beast — Clean Kill (0 Deaths)</strong><br>
        Heavy healing check handled cleanly with zero deaths. <strong>MVP: Pill Papa</strong> (546.8 HPS, 30.2% OH) &amp; <strong>Void Khryses</strong> (524.8 HPS, 26.7% OH), backed by Richey (575.0) and Gördan (528.6). <strong>Ball Dropper: None</strong> (Drayks dipped to 368.9 DPS).
      </div>
      <div class='ubrs-syn'>
        <strong>4. Lord Valthalak — Not Summoned (Skipped)</strong><br>
        Optional Tier 0.5 Legacy Challenge boss was not summoned in this run (WCL segment &amp; buffs table empty — no grades applied). <strong>Trash (Phase -2):</strong> 0 deaths! Led by Gördan (294.2 DPS, 707.9k, 10 kicks) and Drayks Ham (13 interrupts!).
      </div>
    </div>
    <div class='ubrs-syn blood'>
      <strong>5. General Drakkisath — Bloodbath Kill (6 Deaths — ALL 6 Deaths of the Entire Run!)</strong><br>
      What started clean turned into a Goblin Shredder malfunction at the finish line: <strong>Sirena Celese</strong> pulled Strike/Melee aggro and died first at <strong>42:00</strong> (13.4 DPS, 1.9k total), then solo-tank <strong>Aludra Vashai</strong> fell to Melee x3 at <strong>42:39</strong> (20,902 dmg over 22.1s). With the tank down, Drakkisath mowed through Drayks (43:12), Lumbro (43:16 — heroically soaking 21.7k dmg on a controller!), Exige (43:18), and Sicish (43:26). <strong>MVP: Gördan Cole</strong> (532.3 DPS, 76.9k, 0 deaths) &amp; <strong>Void Khryses</strong> (494.6 HPS, 18.5% OH, 0 deaths) dragged the corpse over the line! <strong>BALL DROPPER: Sirena Celese</strong> (dead at 42:00, 13.4 DPS).
    </div>

    <footer class='page-footer'><span>{FOOT}</span><span>Page 20 of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

# --- PAGE 21: UBRS Per-Player Compact Breakdowns (All 10 Players) ---
ubrs_cards_html = ""
for u in UBRS_PLAYERS:
    nm, role = u["name"], u["role"]
    def seg_val(ph):
        s = UBRS_SEGS[ph]
        if role == "Healer":
            v = s["healing"].get(nm, {}).get("hps")
            return f"{v:.0f}" if v else "—"
        v = s["damage_done"].get(nm, {}).get("dps")
        return f"{v:.0f}" if v else "—"
    unit = "HPS" if role == "Healer" else "DPS"
    tag = "" if u["guild"] else " [PUG]"
    ubrs_cards_html += f"""
    <div class='ubrs-card'>
      <div class='ubrs-card-head'>
        <div><strong>{esc(nm)}</strong><span style='color:#64748b;font-size:5.4pt'>{tag} · {esc(u['spec'])} ({u['ilvl']})</span></div>
        <span class='gp {grade_class(u['overall'])}'>{u['overall']}</span>
      </div>
      <div style='font-size:5.5pt;color:#0f291e;font-weight:700;margin-bottom:2px;'>
        Ember: {seg_val(1)} · Rend: {seg_val(2)} · Beast: {seg_val(3)} · Drakk: {seg_val(5)} · Trash: {seg_val(-2)} ({unit})
      </div>
      <div style='font-style:italic;color:#334155;margin-bottom:2px;'>"{esc(u['summary'])}"</div>
      <div><strong style='color:#166534'>Well:</strong> {esc(u['well'])}</div>
      <div><strong style='color:#991b1b'>Fix:</strong> {esc(u['fixes'])}</div>
    </div>"""

pages.append(f"""
<section class='page last-page'>
  <div class='page-inner'>
    <div class='sec-title' style='margin-top:0'>UBRS Per-Player Audits — All 10 Runners (Per-Boss Numbers, Strengths &amp; Fixes)</div>
    <div class='ubrs-grid'>{ubrs_cards_html}</div>
    <div class='cover-roast' style='margin-top:6px;margin-bottom:0;'>
      <span class='opener-tag'>Zazzik's Closing Ledger Sign-Off</span><br>
      Time is money, friend! Fix two things next week and you'll cut two full minutes off Onyxia and breeze through Drakkisath: <strong>(1) Nobody stands in front of Onyxia's head at 0:21</strong>, and <strong>(2) Main Tank Aludra Vashai brings a Flask + food</strong> so 9:17 Knock Away combos don't turn Phase 3 into musical chairs. Oh, and Lumbro — Zazzik still wants to know how you bind Elixir of the Mongoose to a thumbstick. See you at the Booty Bay docks!
    </div>
    <footer class='page-footer'><span>{FOOT}</span><span>Page 21 of {TOTAL_PAGES}</span></footer>
  </div>
</section>""")

full_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Zazzik Wizenblatt — Onyxia &amp; UBRS Audit (Dec 30, 2026)</title>
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""

open(HTML_PATH, "w", encoding="utf-8").write(full_html)
print("Wrote HTML:", HTML_PATH, "pages:", len(pages))
res = subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--print-to-pdf-no-header", f"--print-to-pdf={PDF_PATH}", f"file://{HTML_PATH}"
], capture_output=True, text=True)
if res.returncode != 0:
    print("CHROME ERROR:", res.stderr)
    sys.exit(res.returncode)
print("Wrote PDF:", PDF_PATH, "bytes:", os.path.getsize(PDF_PATH))
