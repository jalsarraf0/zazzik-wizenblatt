#!/usr/bin/env python3
"""
Zazzik Wizenblatt graded roast (v2) — WoW Forever Barrow Deeps raid, Tue Dec 22, 2026.
WCL Forever report vwdmXjQR84Z9nrTp ("Barrow Deeps 2.0"): 5/5 open-wing bosses killed,
6 Well of Sorrow wipes before the Fight 54 kill. 11 participants (Los Pants -> Pill Papa healer swap).

v2 Upgrades:
- Zero Loot Goblin section or mentions anywhere in the PDF.
- Front-of-report Page 2: Boss-by-Boss Ledger & Per-Boss Synopses (fight narrative, kill speed vs real
  Forever 50th-percentile median with exact delta, MVP, and BALL DROPPER).
- Raid Consumables graded honestly from auras_and_consumables.json (90% Buff Consumables / 10% Potions),
  crediting real flasks, elixirs, food, Firewater, Juju, Anti-Venom, and potions with zero potion fixation.
- Zazzik Tank Index (0-100 -> F to S+) using the 4-pillar formula for Aludra Vashai (all 5 kills),
  Nvek Josben (tank bosses F6/22/32; Fury DPS on F38/54), and Lumbro Jack (F54 Dire Bear OT stint).
- Verified per-boss tank roles (including Fight 54 shared tanking: Aludra boss MT + add, Lumbro Dire Bear OT).
- Mandatory player roasts: Lumbro Jack (controller) & Sylvie Stormrider (falling asleep w/ real activity receipts).
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, "/workspace")
import generate_zazzik_graded_pdfs as base
from generate_zazzik_graded_pdfs import grade_class, ROLE_CLASS
import generate_ubrs_2026_12_21_zazzik_roast as ubrs

DATA = "/workspace/wcl-vwdmXjQR84Z9nrTp"
PDF = "/workspace/barrow-deeps-2026-12-22-zazzik-roast-v2.pdf"
OUT_DIR = "/workspace/bd1222_v2"
os.makedirs(OUT_DIR, exist_ok=True)
HTML = f"{OUT_DIR}/barrow-deeps-2026-12-22-zazzik-roast-v2.html"

med = json.load(open(f"{DATA}/medians.json"))["bosses"]
pb = json.load(open(f"{DATA}/per_boss_players.json"))
deaths = json.load(open(f"{DATA}/deaths.json"))["fights"]
kill_med = json.load(open(f"{DATA}/kill_time_medians.json"))["bosses"]

BOSS_KEY = {"6": "Chillhowl", "22": "Amethrax", "32": "Elder Tangleclaw", "38": "Khalith the Dreadspinner", "54": "Well of Sorrow"}
BOSS_LABEL = {"6": "Chillhowl", "22": "Amethrax", "32": "Elder Tangleclaw", "38": "Khalith &amp; Arrax", "54": "Well of Sorrow"}
BOSS_DUR = {"6": "3:27", "22": "3:15", "32": "4:17", "38": "4:11", "54": "3:24"}
BOSS_MED_DUR = {"6": "2:45", "22": "3:25", "32": "3:40", "38": "3:40", "54": "3:17"}
BOSS_DELTA_STR = {"6": "+42s slower", "22": "-10s faster", "32": "+37s slower", "38": "+31s slower", "54": "+7s slower"}

SHORT = {"Kaze": "Kaze Moonstalker", "Gordan": "Gördan Cole", "Sorry": "Sorry Apslar", "Lumbro": "Lumbro Jack",
         "Daemon": "Daemon Grimveil", "Sirena": "Sirena Celese", "Aludra": "Aludra Vashai", "Nvek": "Nvek Josben",
         "Sylvie": "Sylvie Stormrider", "Pill Papa": "Pill Papa", "Los Pants": "Los Pants"}

# Verified per-boss spec & role actually played on each kill
def played(p, f):
    d = {
        "Gördan Cole": ("Combat", "Rogue Combat", "dps", "DPS"),
        "Sorry Apslar": ("Combat", "Rogue Combat", "dps", "DPS"),
        "Kaze Moonstalker": ("BM", "Hunter Beast Mastery", "dps", "DPS"),
        "Lumbro Jack": ("Feral", "Druid Feral", "dps", "DPS"),
        "Daemon Grimveil": ("Arcane", "Mage Arcane", "dps", "DPS"),
        "Sirena Celese": ("Ret", "Paladin Retribution", "dps", "DPS"),
        "Nvek Josben": ("Prot", "Warrior Protection", "tank_dps", "Tank"),
        "Aludra Vashai": ("Prot", "Warrior Protection", "tank_dps", "Tank"),
        "Sylvie Stormrider": ("Resto", "Druid Restoration", "hps", "Healer"),
        "Pill Papa": ("Holy", "Priest Holy", "hps", "Healer"),
        "Los Pants": ("Holy", "Priest Holy", "hps", "Healer"),
    }[p]
    if f == "38":
        if p == "Gördan Cole": d = ("Subtlety", "Rogue Subtlety", "dps", "DPS")
        if p == "Daemon Grimveil": d = ("Frost", "Mage Frost", "dps", "DPS")
        if p == "Nvek Josben": d = ("Fury", "Warrior Fury", "dps", "DPS")
    if f == "54":
        if p == "Nvek Josben": d = ("Fury", "Warrior Fury", "dps", "DPS")
        if p == "Aludra Vashai": d = ("Prot (MT)", "Warrior Protection", "tank_dps", "Tank")
        if p == "Lumbro Jack": d = ("Bear/Cat (OT)", "Druid Guardian", "tank_dps", "Off-Tank")
    return d

def kill_value(p, f):
    k = pb["kills"][f]
    if p in ("Sylvie Stormrider", "Pill Papa", "Los Pants"):
        for n, v in k["hps"].items():
            if SHORT.get(n, n) == p:
                return v[0], v[1].replace(" OH", "")
        return None, None
    for n, v in k["dps"].items():
        if SHORT.get(n, n) == p:
            return v, None
    return None, None

def player_deaths(p):
    out = {}
    for f, lst in deaths.items():
        out[f] = [(x["killing_blow"], x["time"]) for x in lst if x["player"] == p]
    return out

WIPES = ["47", "49", "50", "51", "52", "53"]
WIPE_PCT = {"47": "68%", "49": "59%", "50": "44%", "51": "54%", "52": "18%", "53": "5.4%"}

def fmt_d(lst):
    if not lst:
        return "—"
    return "<br>".join(f"{kb} {t}" for kb, t in lst)

def pct(v, m):
    return (v / m - 1) * 100

def dpct(x):
    cls = "delta-pos" if x >= 0 else "delta-neg"
    return f"<span class='{cls}'>{x:+.1f}%</span>"

# ---------------------------------------------------------------------------
# Per-Boss Synopses for Page 2 (Front of Report)
# ---------------------------------------------------------------------------
BOSS_SYNOPSES = [
    {
        "fid": "6", "boss": "Chillhowl", "dur": "3:27", "med": "2:45", "delta": "+42s slower", "fast": False,
        "deaths": "2 deaths (Daemon 0:08, Kaze 3:08)",
        "tanks": "Dual-tank: Nvek (15.9k melee) + Aludra (11.3k melee)",
        "story": "One-shot kill dragged 42 seconds past median by an immediate faceplant: Daemon Grimveil ate two melee swings at 0:08 and spent the whole fight inspecting the frost, forcing a 9-man burn. Kaze caught a Snowlder Toss at 3:08 with 19s left. Tanks split boss melee cleanly (47.7% / 37.2% mitigated), while Sylvie carried 70% of raid healing.",
        "mvp": "<strong>Sylvie Stormrider</strong> — 655.0 HPS (<strong>+9.6%</strong> vs Resto median, 18.9% OH, 98.6% active) carrying healing while Los Pants lagged at 283 HPS; co-MVP <strong>Gördan Cole</strong> (530.7 DPS, +5.3%, #1 DPS).",
        "dropper": "<strong>Daemon Grimveil</strong> — died 0:08 into the pull to two melee hits (<strong>23.0 DPS, -95.2%</strong> vs Arcane median), turning a clean opener into a 9-man slog that cost 42 seconds.",
    },
    {
        "fid": "22", "boss": "Amethrax", "dur": "3:15", "med": "3:25", "delta": "-10s faster", "fast": True,
        "deaths": "0 deaths",
        "tanks": "Dual-tank: Nvek (23.9k melee) + Aludra (21.7k melee)",
        "story": "Cleanest fight of the night and the only boss killed faster than Forever median (-10s). Pill Papa subbed in for Los Pants and stabilized healing immediately (439.8 HPS, 20.6% OH). Both tanks split boss melee cleanly with 51–64% Shield Block uptime, and zero raiders touched the floor.",
        "mvp": "<strong>Kaze Moonstalker</strong> — 621.9 DPS (<strong>+12.3%</strong> vs BM median, #1 DPS by 47.5 DPS) with zero deaths, leading the raid's only faster-than-median kill.",
        "dropper": "<strong>Sirena Celese</strong> — 321.7 DPS (<strong>-35.6%</strong> vs Ret median), trailing every other DPS by over 180 DPS on a zero-death, clean execution fight.",
    },
    {
        "fid": "32", "boss": "Elder Tangleclaw", "dur": "4:17", "med": "3:40", "delta": "+37s slower", "fast": False,
        "deaths": "0 deaths",
        "tanks": "Aludra MT (64.3k boss + 5.9k add) · Nvek OT adds (9.7k)",
        "story": "Another zero-death one-shot, but 37 seconds slower than median. Aludra locked down the boss (67.5% mitigated, 65.7% Shield Block, 73.2% Thunder Clap) while Nvek wrangled Raging Rumbler adds. Safe execution, held back by below-median melee cleave.",
        "mvp": "<strong>Kaze Moonstalker</strong> — 563.3 DPS (<strong>+17.4%</strong> vs BM median, #1 DPS by 87.1 DPS); tank co-MVP <strong>Aludra Vashai</strong> (67.5% mitigated, 45 Shield Blocks, 0 deaths).",
        "dropper": "<strong>Sirena Celese</strong> — 374.7 DPS (<strong>-31.1%</strong> vs Ret median) on a cleave-friendly encounter where Retribution median climbs to 543.8 DPS.",
    },
    {
        "fid": "38", "boss": "Khalith the Dreadspinner", "dur": "4:11", "med": "3:40", "delta": "+31s slower", "fast": False,
        "deaths": "3 late deaths (Aludra & Gördan 4:10, Sorry 4:11)",
        "tanks": "Aludra solo-tank (63.7k melee) · Nvek swapped Fury DPS",
        "story": "Scraped across the finish line on pull one: Aludra solo-tanked boss melee (76.1% Shield Block, 98.1% Thunder Clap, 2 Nature Protection + 3 Anti-Venom) while the raid pumped 47 poison dispels (Sylvie 21, Lumbro 8, Sirena 8). Three raiders dropped in the final two seconds (4:10–4:11) as Ruinous Blight spiked right before the kill.",
        "mvp": "<strong>Kaze Moonstalker</strong> — 526.1 DPS (<strong>+15.1%</strong> vs BM median, #1 DPS, 0 deaths, 2 Anti-Venoms); huge utility shoutout to <strong>Sylvie Stormrider</strong> (21 dispels, 98.2% active).",
        "dropper": "<strong>Nvek Josben</strong> — swapped to Fury DPS for the solo-tank fight and hit <strong>294.2 DPS (-38.2%</strong> vs Fury median), joined closely by Sirena (-38.4%) and Gördan's Subtlety swap (-32.4% + 4:10 death).",
    },
    {
        "fid": "54", "boss": "Well of Sorrow", "dur": "3:24", "med": "3:17", "delta": "+7s slower", "fast": False,
        "deaths": "0 deaths on kill (after 6 wipes: 68%→5.4%)",
        "tanks": "Shared tank: Aludra MT (53.3k boss + adds) · Lumbro Dire Bear OT (40.8k Tear) · Nvek Fury",
        "story": "The raid's wall: six wipes (68%, 59%, 44%, 54%, 18%, and a gut-punch 5.4% wipe #6) racked up repair bills while Sylvie dipped to 64.8% active on Wipe 1 and died on all 6 wipes, and Nvek died 3x on Wipe 6. On Pull #7 everything clicked—zero deaths, shared tanking between Aludra on the boss and Lumbro in Dire Bear Form (53.1%) on Corrupted Tear, and 870+ HPS from both healers.",
        "mvp": "<strong>Sorry Apslar</strong> — 951.5 DPS (<strong>+13.4%</strong> vs Combat median, #1 DPS by 110 DPS, 0 deaths on kill); shared-tank co-MVPs <strong>Lumbro Jack</strong> (+35.3% vs Guardian median on Tear) &amp; <strong>Aludra Vashai</strong> (MT, 0 deaths).",
        "dropper": "<strong>Nvek Josben</strong> — <strong>324.1 DPS (-53.3%</strong> vs Fury median, dead last among DPS by 115+ DPS on the kill) after logging <strong>8 deaths</strong> across the wipes including 3 deaths on Wipe #6 alone.",
    },
]

# ---------------------------------------------------------------------------
# Players — No Loot Goblin anywhere; Tank Index on Tanks/OT; Honest 90/10 Consumables
# ---------------------------------------------------------------------------
PLAYERS = [
{
 "name": "Kaze Moonstalker", "spec": "Beast Mastery Hunter", "ilvl": "ilvl 63", "role": "RANGED",
 "tank_index": None,
 "grades": [("Output vs Median", "A", "avg <strong>+12.3%</strong> vs BM median; above on 4 of 5 kills"),
            ("Survivability", "B+", "<strong>4 deaths</strong>—fewest of any raider; alive on 3 of 6 WoS wipes"),
            ("Mechanics / Execution", "A-", "Snowlder Toss death on Chillhowl; 2 Khalith dispels; Elune's Light 4/5"),
            ("Raid Consumables", "A-", "Mongoose &amp; Well Fed 5/5, Distilled Wisdom 3/5, Mana/HP pots, Anti-Venom x2")],
 "overall": "A",
 "opener": "“Finally—a contractor who earns their Steamwheedle retainer! <strong>+12.3%</strong> over the BM median on average, raid-best or near it on four kills, only <strong>4 deaths</strong> all night, and actual Mongoose + Well Fed + Flask prep on the ledger. You still ate a telegraphed snowball on Chillhowl like an amateur, so don't ask for a raise yet.”",
 "well": [
   ("Best sustained damage in the raid:", "Above the BM Hunter median on <strong>Amethrax (+12.3%, 621.9)</strong>, <strong>Elder Tangleclaw (+17.4%, 563.3)</strong>, <strong>Khalith (+15.1%, 526.1)</strong>, and the <strong>Well of Sorrow kill (+17.4%, 793.8 DPS)</strong>; Chillhowl was a near-tie at -0.8%."),
   ("The raid's sturdiest body:", "Only <strong>4 deaths</strong> across 11 boss pulls—nobody else finished under 6. Still standing when Well of Sorrow wipes #1, #2, and #5 ended."),
   ("Solid raid prep &amp; Khalith utility:", "Maintained <strong>Elixir of the Mongoose</strong> and <strong>Well Fed</strong> on all 5 kills, ran <strong>Flask of Distilled Wisdom</strong> on F22/32/38 (plus <strong>Elixir of Resistance</strong> on F54), used <strong>2x Powerful Anti-Venom</strong> on Khalith, and popped <strong>Restore Mana</strong> (4 kills) + a <strong>Healing Potion</strong> on the WoS kill."),
 ],
 "fixes": [
   ("Dodge the snowball (Chillhowl, 3:08):", "You died to <strong>Snowlder Toss</strong> with 19 seconds left on the kill. The toss telegraphs with a visible shadow on the ground—step off it and save the repair gold."),
   ("Keep Flask uptime through the final boss:", "Your Flask of Distilled Wisdom covered Amethrax, Tangleclaw, and Khalith, then dropped before Chillhowl/Well of Sorrow (you swapped to Elixir of Resistance on F54). Refreshing a raid flask for the hardest fight pays for itself."),
   ("Violent Swell &amp; Power Overwhelming on WoS wipes:", "Died to Power Overwhelming at 2:20 on wipe #3 and Violent Swell at 4:13 on wipe #6 (5.4%). Spread &gt;8 yards, clear PO in a slime puddle before stacks cook you, and make sure melee stays in range of the Well."),
 ],
},
{
 "name": "Aludra Vashai", "spec": "Protection Warrior (Main Tank — All 5 Kills)", "ilvl": "ilvl 61", "role": "TANK",
 "tank_index": {"score": 84, "grade": "B+", "scope": "All 5 Kills (MT)",
                "pillars": [("Threat & Boss Control", "26/30", "MT on all 5 kills (solo F38, shared MT F54); Shield Slam/Revenge/Sunder/Taunts steady"),
                            ("Mitigation & Survivability", "26/30", "48–67% dmg mitigated; Shield Block 32–76%; Shield Wall 4/5 & Last Stand 3/5; 1 kill death"),
                            ("Raid Protection & Utility", "18/20", "Sunder 64–98%, TClap 48–98%, Demo Shout active, 3 Anti-Venom + 2 Nature Prot on Khalith"),
                            ("Tempo & Tank-Spec Output", "14/20", "High-tempo MT pace (+4.6% Amethrax, -19.9% avg vs Prot median; 16 Executes on WoS)")]},
 "grades": [("Zazzik Tank Index", "B+", "<strong>84/100</strong> — Threat 26/30 · Mit 26/30 · Util 18/20 · Tempo 14/20"),
            ("Survivability", "B", "<strong>1 kill death</strong> (4:10 Khalith Blight) + 6 WoS wipe deaths; 48–67% mitigated"),
            ("Mechanics / Execution", "A-", "Solo-tanked Khalith (76% Block, 98% TClap); MT'd WoS kill (87% Def, 98% Sunder)"),
            ("Raid Consumables", "S", "<strong>Titans + Phalanx + Mongoose 5/5</strong>, Well Fed 4/5, HP pots 3/5, Nat Prot x2 + Anti-Venom x3")],
 "overall": "A-",
 "opener": "“Now THAT is how you keep my repair bills down! <strong>84/100 (B+)</strong> on the Zazzik Tank Index, <strong>S-grade</strong> raid consumables with Flask of the Titans + Phalanx + Mongoose on every single kill, solo-tanked Khalith with <strong>76% Shield Block</strong>, and main-tanked the Well of Sorrow kill with zero deaths. Keep pushing Shield Slam/Revenge tempo on single-target pulls and you'll hit A-tier Tank Index.”",
 "well": [
   ("Rock-solid Main Tanking across all 5 kills:", "Dual-tanked Chillhowl &amp; Amethrax, main-tanked Elder Tangleclaw (64.3k boss melee, <strong>67.5% mitigated</strong>, 45 Shield Blocks / 65.7% uptime), solo-tanked Khalith (63.7k melee, <strong>76.1% Shield Block</strong>, 98.1% Thunder Clap), and main-tanked Well of Sorrow (53.3k boss melee + 4.5k Hydraulic Press adds, 0 deaths, 87.1% Def Stance + Battle Stance 16 Executes to close it out)."),
   ("Gold-standard Raid Consumables (Grade S):", "<strong>Flask of the Titans</strong>, <strong>Elixir of the Phalanx</strong>, and <strong>Elixir of the Mongoose</strong> at 99–100% uptime on all 5 kills, <strong>Well Fed</strong> on 4/5, <strong>Elixir of Brute Force</strong> (F6) &amp; <strong>Elixir of Greater Fortitude</strong> (F54), <strong>Healing Potions</strong> on F6/32/54, plus <strong>2x Nature Protection</strong> &amp; <strong>3x Powerful Anti-Venom</strong> on Khalith."),
   ("Active cooldowns &amp; raid debuffs:", "Popped <strong>Shield Wall</strong> on 4 of 5 kills (F6, F32, F38, F54) and <strong>Last Stand</strong> on 3 of 5 (F6, F32, F38), while keeping <strong>Sunder Armor</strong> at 94.2% (F6) and 98.2% (F54) and <strong>Thunder Clap</strong> at 48–98%."),
 ],
 "fixes": [
   ("Clean up opener aggro on Chillhowl (0:08):", "Daemon Grimveil ate two melee swings at 0:08 and died instantly. Make sure both tanks establish immediate pull snap before casters open up—losing a mage at 8 seconds cost the raid 42 seconds."),
   ("Close the last-second gap on Khalith (4:10):", "You survived 4 minutes and 10 seconds of solo-tanking Khalith before Ruinous Blight clipped you 1 second from the kill (causing Sorry to eat a 4:11 melee swing). Your 3 Anti-Venoms and 2 Nature Protections were great—coordinate one final dispel/external at sub-5%."),
   ("Tighten Tank-Spec Output vs Prot median (-19.9% avg):", "You beat the Prot median on Amethrax (+4.6%), but lagged on Chillhowl (-33.4% dual-tank split) and Well of Sorrow (-28.1% vs Prot median, though you had 69 Sunders &amp; 98 Heroic Strikes). Weaving more Shield Slams and Revenges on cooldown pushes Tank Index into the 90s."),
 ],
},
{
 "name": "Lumbro Jack", "spec": "Feral Druid → Dire Bear Off-Tank (Well of Sorrow Kill)", "ilvl": "ilvl 60", "role": "MELEE",
 "tank_index": {"score": 84, "grade": "B+", "scope": "Fight 54 (Dire Bear OT)",
                "pillars": [("Threat & Boss Control", "26/30", "Corrupted Tear melee 40.8k (75 swings/65 hits) + 8k boss melee; 40 Swipes, 6 Mauls, 1 Challenging Roar"),
                            ("Mitigation & Survivability", "23/30", "0 deaths on WoS kill (77.5k dmg taken, 33.6% mitigated, 379.1 DTPS); 53.1% Dire Bear / 46.6% Cat"),
                            ("Raid Protection & Utility", "15/20", "Clean Tear pickup off healers/DPS, 4x Faerie Fire, Challenging Roar; no Demo Roar logged"),
                            ("Tempo & Tank-Spec Output", "20/20", "534.9 DPS = +35.3% above WCL Forever Guardian tank median (395.32)")]},
 "grades": [("Output vs Median", "B+", "avg <strong>+4.3%</strong> overall (Feral -3.4% F6–38; <strong>+35.3%</strong> vs Guardian on F54)"),
            ("Zazzik Tank Index", "B+", "<strong>84/100</strong> on Fight 54 OT stint (53.1% Dire Bear Form on Corrupted Tear)"),
            ("Survivability", "B-", "<strong>0 deaths</strong> on all 5 kills; 6 deaths on WoS wipes"),
            ("Raid Consumables", "B+", "Mongoose &amp; Well Fed 5/5, <strong>Distilled Wisdom 4/5</strong>, Nat Prot + Mana Pot F38")],
 "overall": "B+",
 "opener": "“You play World of Warcraft on a <strong>CONTROLLER</strong>—a literal thumbstick contraption like some gnomish arcade toy—and yet you STILL jumped into <strong>Dire Bear Form (53.1%)</strong> on Well of Sorrow to tank Corrupted Tear while pumping <strong>+35.3%</strong> over the Guardian median! Imagine what you'd do with a real keyboard and mouse, you stubborn furball.”",
 "well": [
   ("Clutch Dire Bear Off-Tanking on Well of Sorrow (Tank Index 84/100):", "Shared tanking duties with Aludra on Fight 54—spending <strong>53.1% in Dire Bear Form</strong> (46.6% Cat) to soak <strong>40.8k Corrupted Tear melee</strong> (75 swings/65 hits) plus 8.0k boss melee using <strong>40 Swipes, 6 Mauls, and 1 Challenging Roar</strong> with zero deaths and <strong>534.9 DPS (+35.3% vs Guardian median)</strong>."),
   ("Zero deaths on all 5 boss kills + strong Khalith utility:", "Alive at the end of every kill, logged <strong>8 Khalith dispels</strong> (12 Cure Poisons cast), maintained <strong>Faerie Fire</strong> across all 5 bosses, and innervated on Amethrax &amp; Khalith."),
   ("Respectable raid consumables:", "Ran <strong>Elixir of the Mongoose</strong> and <strong>Well Fed</strong> on all 5 kills, kept <strong>Flask of Distilled Wisdom</strong> up for F6–F38, and used <strong>Nature Protection</strong> + <strong>Restore Mana</strong> on Khalith."),
 ],
 "fixes": [
   ("Ditch the controller (standing Zazzik mandate):", "Playing a shapeshifting Feral/Bear Druid on a <strong>controller</strong> is leaving gold on the Booty Bay docks. Your Feral DPS sat slightly below median on Chillhowl (-6.9%), Amethrax (-3.2%), and Khalith (-11.0%)—with only 1–2 Shreds on F22/38 and heavy Claw spam (46–70 Claws/fight). A keyboard lets you powershift, position behind the boss for Shred, and weave Demo Roar in Bear Form without fighting thumbsticks."),
   ("Refresh your Flask before the final boss:", "Your Flask of Distilled Wisdom lasted through Khalith but wore off before the Well of Sorrow kill (Fight 54). Re-flasking or popping a tank/agility elixir for the hardest pull is cheap insurance."),
   ("Well of Sorrow wipe survival (6/6 wipes):", "Died on every WoS wipe before the kill—mostly Melee (wipes #1, #4, #5) and Power Overwhelming (wipes #2, #3, #6). Keep Bear Form ready when Tear spawns and clear PO stacks in slime puddles early."),
 ],
},
{
 "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 58", "role": "MELEE",
 "tank_index": None,
 "grades": [("Output vs Median", "B+", "avg <strong>-0.9%</strong>; #1 DPS on WoS kill (<strong>951.5, +13.4%</strong>) &amp; Khalith (+9.0%)"),
            ("Survivability", "C", "<strong>7 deaths</strong> (1 kill death at 4:11 Khalith, 6/6 WoS wipes)"),
            ("Mechanics / Execution", "C+", "4 Power Overwhelming deaths on WoS wipes; 2 Khalith dispels; 2 Sappers"),
            ("Raid Consumables", "A", "Mongoose &amp; Firewater 5/5, Juju &amp; Well Fed 4/5, HP pots 4/5, Tea 4/5, Nat Prot x2")],
 "overall": "B+",
 "opener": "“Look at those Well of Sorrow kill numbers—<strong>951.5 DPS (+13.4%)</strong>, #1 in the raid by 110 DPS, Goblin Sapper Charges, Firewater, Juju Power, Mongoose, and Healing Potions on four kills! If you hadn't spent four Well of Sorrow wipes hugging <strong>Power Overwhelming</strong> like it owed you copper, you'd be wearing an A.”",
 "well": [
   ("Carried the Well of Sorrow kill (#1 DPS &amp; Boss MVP):", "Exploded for <strong>951.5 DPS (+13.4% vs Combat median)</strong> on Fight 54 with zero deaths, and beat the Combat median on Khalith too (<strong>523.9 DPS, +9.0%</strong>) despite ilvl 58 gear."),
   ("Excellent physical DPS consumables (Grade A):", "Kept <strong>Elixir of the Mongoose</strong> and <strong>Winterfall Firewater</strong> on all 5 kills, <strong>Juju Power</strong> &amp; <strong>Well Fed</strong> on 4/5, drank <strong>Healing Potions</strong> on 4 kills (F6, F22, F32, F54) plus <strong>Thistle Tea</strong> (4/5), popped <strong>Goblin Sapper Charges</strong> on Tangleclaw &amp; Khalith, and used <strong>2x Nature Protection + 2x Anti-Venom</strong> on Khalith."),
   ("Pitched in on Khalith poisons:", "Logged <strong>2 dispels</strong> on Khalith and only died on that kill at 4:11—literally one second after the tank dropped."),
 ],
 "fixes": [
   ("Stop dying to Power Overwhelming on Well of Sorrow (4 wipes):", "Power Overwhelming killed you on wipes #1, #2, #4, and #6. Spread &gt;8 yards from teammates and dip into a slime puddle around 20–30 stacks before it cooks you."),
   ("Close the Blade Flurry gap on Elder Tangleclaw (-16.9%):", "Your lowest relative kill was Tangleclaw (467.7 vs 563.1 median). Align Blade Flurry and Adrenaline Rush with Raging Rumbler add spawns for massive cleave value."),
   ("Add a Flask if you want the S in Consumables:", "Your elixir/food/Juju/Firewater/Sapper prep is already A-grade—only missing a raid Flask (Titans or Natural Flask) from perfection."),
 ],
},
{
 "name": "Gördan Cole", "spec": "Combat Rogue → Subtlety (Khalith Kill)", "ilvl": "ilvl 61", "role": "MELEE",
 "tank_index": None,
 "grades": [("Output vs Median", "B-", "avg <strong>-8.3%</strong> (+5.3% F6, +0.6% F22, +0.3% F54; <strong>-32.4%</strong> Sub swap F38)"),
            ("Survivability", "C", "<strong>7 deaths</strong> (4:10 Khalith Blight + 6/6 WoS wipes)"),
            ("Mechanics / Execution", "C+", "Subtlety swap tanked Khalith DPS; 3 PO/Merciless Flood wipe deaths"),
            ("Raid Consumables", "A+", "<strong>Titans 3/5</strong>, Mongoose/Juju/Firewater 5/5, Well Fed 4/5, Tea 5/5, HP pots 3/5")],
 "overall": "B",
 "opener": "“Somebody actually opened their coin purse at the Gadgetzan auction house—<strong>A+ consumables</strong> with Flask of the Titans, Mongoose, Juju Power, Firewater, and Thistle Tea on every kill! Your Combat Rogue numbers were right on median (+5.3%, +0.6%, +0.3%), right up until you swapped to Subtlety on Khalith and lit <strong>-32.4%</strong> of your damage on fire.”",
 "well": [
   ("Top-tier DPS consumable discipline (Grade A+):", "Ran <strong>Elixir of the Mongoose</strong>, <strong>Juju Power</strong>, <strong>Winterfall Firewater</strong>, and <strong>Thistle Tea (Restore Energy)</strong> on all 5 kills, <strong>Flask of the Titans</strong> on F22/32/38, <strong>Well Fed</strong> on 4/5, <strong>Healing Potions</strong> on F6/22/54, and <strong>Nature Protection</strong> on Khalith."),
   ("Consistent Combat Rogue execution:", "Topped the raid on Chillhowl (<strong>530.7 DPS, +5.3%</strong>), edged median on Amethrax (<strong>574.4, +0.6%</strong>), and pumped <strong>841.6 DPS (+0.3%)</strong> on the Well of Sorrow kill with zero deaths."),
 ],
 "fixes": [
   ("Don't swap to Subtlety on Khalith (-32.4%):", "Your Subtlety (11/8/32) swap hit 434.4 DPS against a 642.5 Subtlety median—a brutal -32.4% drop compared to Sorry's +9.0% as Combat on the exact same fight. Stick to Combat unless you're fully practiced on Sub's bleed/Ambush windows."),
   ("Elder Tangleclaw cleave (-15.4%):", "476.2 vs 563.1 median—like Sorry, sync Blade Flurry with add windows so the boss doesn't drag 37s past median."),
   ("Well of Sorrow wipe deaths (6/6) &amp; Khalith 4:10 Blight:", "Died on all 6 WoS wipes (Power Overwhelming, Merciless Flood, Violent Swell) and caught Ruinous Blight at 4:10 on Khalith. Clear PO stacks earlier and bring an Anti-Venom on Khalith."),
 ],
},
{
 "name": "Sylvie Stormrider", "spec": "Restoration Druid", "ilvl": "ilvl 61", "role": "HEALER",
 "tank_index": None,
 "grades": [("Output vs Median", "B", "avg <strong>-6.9%</strong>; carried Chillhowl (<strong>+9.6%</strong>) &amp; 875.3 HPS on WoS kill"),
            ("Survivability", "C-", "<strong>0 kill deaths</strong>, but <strong>died on all 6 Well of Sorrow wipes</strong>"),
            ("Mechanics / Execution", "C+", "<strong>21 Khalith dispels</strong> &amp; 89–99% active on kills; <strong>fell asleep on WoS wipes (64.8%!)</strong>"),
            ("Raid Consumables", "A-", "<strong>Distilled Wisdom 5/5</strong>, Greater Fort &amp; Well Fed 4/5, Mana Pots 3/5, Anti-Venom")],
 "overall": "B-",
 "opener": "“WAKE UP, DRUID! This is Barrow Deeps, not the Emerald Dream! When your eyes were open you carried Chillhowl (<strong>+9.6%</strong>), pumped <strong>21 dispels</strong> on Khalith, and hit <strong>99.1% active</strong> on the Well of Sorrow kill—but on Well of Sorrow Wipe #1 you nodded off to <strong>64.8% active time</strong> and died on all six wipes! My goblins don't pay nap wages!”",
 "well": [
   ("Elite when awake — Chillhowl MVP &amp; Khalith Dispel Machine:", "Carried Chillhowl at <strong>655.0 HPS (+9.6% vs Resto median, 18.9% OH, 98.6% active)</strong> while Los Pants struggled, fired off a raid-high <strong>21 dispels</strong> on Khalith (98.2% active, 0 deaths), and woke up for the Well of Sorrow kill at <strong>875.3 HPS (99.1% active, 33.8 CPM, 0 deaths)</strong>."),
   ("Strong healer consumables (Grade A-):", "Maintained <strong>Flask of Distilled Wisdom</strong> on all 5 kills (100% uptime), <strong>Elixir of Greater Fortitude</strong> &amp; <strong>Well Fed</strong> on 4/5, drank <strong>Mana Potions</strong> on F6/32/38, and used <strong>Powerful Anti-Venom</strong> on Khalith."),
   ("Zero deaths on all 5 kills:", "Stayed upright through every kill while keeping overhealing disciplined (18.9–25.0% on the three toughest fights)."),
 ],
 "fixes": [
   ("Stop falling asleep mid-progression (WCL Casts activity receipts):", "Your active time cratered on the Well of Sorrow wipes: <strong>64.82% active (30 casts) on Wipe #1 (Fight 47)</strong>, <strong>74.92% on Wipe #4 (Fight 51)</strong>, <strong>78.45% on Wipe #2 (Fight 49)</strong>, 82.73% on Wipe #5, and 84.05% on Wipe #3—dying on <strong>all 6 wipes</strong> (Melee x2/x3 + Power Overwhelming). Brew some Gadgetzan espresso before pull #1."),
   ("Trim overhealing on farm kills (Amethrax 30.7%, Tangleclaw 38.9%):", "High overhealing dragged effective HPS -10.8% and -12.6% below Resto median on F22/F32. Cancel-cast slow heals when Pill Papa tops targets."),
   ("Positioning on Well of Sorrow:", "You ate 2–3 Melee hits on wipes #1–#5 before dying to Power Overwhelming or Melee. Stay clear of Corrupted Tear spawn paths and clear PO stacks proactively."),
 ],
},
{
 "name": "Pill Papa", "spec": "Holy Priest (Subbed in Amethrax → Well of Sorrow)", "ilvl": "ilvl 56", "role": "HEALER",
 "tank_index": None,
 "grades": [("Output vs Median", "C+", "avg <strong>-16.6%</strong> at ilvl 56; surged to <strong>870.9 HPS (-1.4%)</strong> on WoS kill"),
            ("Survivability", "C", "<strong>0 deaths on all 4 attended kills</strong>; 6/6 WoS wipe deaths"),
            ("Mechanics / Execution", "B-", "Subbed in cleanly after F6; tight 12.8–27.5% overhealing"),
            ("Raid Consumables", "A-", "<strong>Distilled Wisdom &amp; Well Fed 4/4</strong> + <strong>6 Mana Potions</strong> across 4 kills")],
 "overall": "B-",
 "opener": "“Stepped off the zeppelin at <strong>ilvl 56</strong>, brought a <strong>Flask of Distilled Wisdom</strong>, Well Fed, and <strong>six Mana Potions</strong> across four kills, and matched Sylvie heal-for-heal on the Well of Sorrow kill (<strong>870.9 HPS, -1.4%</strong>)! Your earlier kills lagged the median by 19–25%, sure, but for an ilvl 56 relief pitcher you saved this raid's wallet.”",
 "well": [
   ("Clutched up on Well of Sorrow kill:", "Pumped <strong>870.9 HPS (-1.4% vs Holy Priest median, 27.5% OH)</strong> with zero deaths—virtually tying ilvl 61 Sylvie (875.3 HPS) on the raid's hardest healing check."),
   ("Consistent 4/4 raid consumables (Grade A-):", "100% uptime on <strong>Flask of Distilled Wisdom</strong> and <strong>Well Fed</strong> on every single attended kill (F22, F32, F38, F54), backed by <strong>6 Mana Potions</strong> (1, 2, 2, 1)."),
   ("Zero kill deaths &amp; disciplined mana efficiency:", "Never died on a kill and kept overhealing tight (12.8% on Khalith, 20.6% Amethrax, 23.6% Tangleclaw)."),
 ],
 "fixes": [
   ("Raise throughput on mid-tier bosses (-21.3%, -24.9%, -18.8%):", "Part of the gap is ilvl 56 gear, but pre-casting Prayer of Healing / Greater Heal on predictable raid spikes (Amethrax AoE, Tangleclaw stomps, Khalith Ruinous Blight) will close the gap toward median."),
   ("Help with Khalith dispels:", "Zero logged dispels on Khalith while Sylvie carried 21—chipping in with Abolish/Cure Disease &amp; spot triage smooths out the final phase."),
   ("Well of Sorrow wipe survival (6/6 wipes):", "Died on every wipe (Power Overwhelming, Violent Swell, Melee). Keep Fade ready on Tear spawns and step into slime puddles before PO stacks spike."),
 ],
},
{
 "name": "Daemon Grimveil", "spec": "Arcane Mage → Frost (Khalith Kill)", "ilvl": "ilvl 60", "role": "RANGED",
 "tank_index": None,
 "grades": [("Output vs Median", "C-", "avg <strong>-24.9%</strong> (-7.3% on F22–54; wrecked by <strong>0:08 Chillhowl death -95.2%</strong>)"),
            ("Survivability", "C", "<strong>7 deaths</strong> (0:08 Chillhowl melee + 6/6 WoS wipes)"),
            ("Mechanics / Execution", "C", "0:08 pull death cost 42s on Chillhowl; 3 Khalith dispels/Anti-Venom"),
            ("Raid Consumables", "B", "<strong>Supreme Power 4/5</strong>, Well Fed 2/5, Mana Pots 3/5, Mana Gems 4/5, Anti-Venom x3")],
 "overall": "C+",
 "opener": "“Eight seconds! <strong>EIGHT SECONDS</strong> into Chillhowl you ate two boss melees and took a 3-minute dirt nap at <strong>23.0 DPS (-95.2%)</strong>! Once you stopped tanking with your cloth robe you actually hovered near median (-2.5% to -13.3%) with a <strong>Flask of Supreme Power</strong>—but that Chillhowl faceplant is permanently inked in my ledger.”",
 "well": [
   ("Solid recovery after Chillhowl:", "Sat right near spec median on <strong>Amethrax (-2.5%, 502.5)</strong>, <strong>Khalith Frost swap (-4.8%, 370.7)</strong>, and <strong>Elder Tangleclaw (-8.6%, 431.2)</strong> with zero deaths on all four remaining kills."),
   ("Good flask &amp; mana management (Grade B):", "Ran <strong>Flask of Supreme Power</strong> on 4 of 5 kills (F6–F38), used <strong>2x Mana Gems (Replenish Mana)</strong> on F22/32/38/54, drank <strong>Mana Potions</strong> on F22/32/38 + <strong>Healing Potion</strong> on F54, and popped <strong>3x Powerful Anti-Venom</strong> on Khalith."),
   ("Khalith utility:", "Logged <strong>3 dispels</strong> on Khalith and stayed alive through the chaotic 4:10 finish."),
 ],
 "fixes": [
   ("Never pull aggro at 0:08 (Chillhowl Ball Dropper):", "Two melee swings over 2.4s (6,044 dmg taken) killed you at 0:08. Wait two GCDs for tank threat snap—or hit Ice Block / Frost Nova / Blink—so the raid isn't stuck 9-manning the boss +42s past median."),
   ("Keep Flask &amp; Well Fed active through Well of Sorrow:", "Your Flask of Supreme Power wore off before Fight 54 (where Arcane dipped to -13.3%, 542.8 vs 626.0), and you only had Well Fed on F38 &amp; F54. Keep food + spell elixirs/flask rolling on every pull."),
   ("Well of Sorrow wipe survival (6/6 wipes):", "Died on all 6 wipes, including 0:43 Melee on Wipe #1. Watch threat on pull and clear Power Overwhelming stacks in slime puddles early."),
 ],
},
{
 "name": "Nvek Josben", "spec": "Prot Warrior (F6/22/32) → Fury DPS (F38/54)", "ilvl": "ilvl 56", "role": "TANK",
 "tank_index": {"score": 69, "grade": "C+", "scope": "Tank Bosses F6/22/32",
                "pillars": [("Threat & Boss Control", "22/30", "Dual-tanked F6 (15.9k) & F22 (23.9k), OT adds F32 (9.7k); Shield Slam 18–23, Taunt 4–7"),
                            ("Mitigation & Survivability", "22/30", "100% Def Stance, 51–64% Shield Block, Wall+Last Stand F32, 0 kill deaths; docked for 8 wipe deaths"),
                            ("Raid Protection & Utility", "16/20", "Demo Shout 37–72%, TClap 40–56%, Sunder 94% F22, Battle Shout 2–4x"),
                            ("Tempo & Tank-Spec Output", "9/20", "Prot DPS -22.0% F6, -28.0% F22, -47.2% F32 (-32.4% avg; ilvl 56 gear penalty)")]},
 "grades": [("Zazzik Tank Index", "C+", "<strong>69/100</strong> on tank bosses F6/22/32 (Fury DPS on F38/54: <strong>D-</strong>, -38%/-53%)"),
            ("Survivability", "F", "<strong>8 deaths</strong>—most in raid; <strong>died 3 times on WoS wipe #6</strong>"),
            ("Mechanics / Execution", "D+", "0 deaths on tank kills &amp; solo-tanked Wipe #5 to 18%; Hydraulic Press wipe #6"),
            ("Raid Consumables", "A-", "<strong>Titans + Phalanx 4/5</strong>, Mongoose 5/5, Well Fed 3/5, Firewater F54, Nat Prot x2")],
 "overall": "C-",
 "opener": "“Good news: your raid prep was actually <strong>A-</strong> (Flask of the Titans, Phalanx, Mongoose, Rumsey Rum, Firewater) and you earned a respectable <strong>69/100 (C+) Tank Index</strong> on your three tank kills with zero deaths! Bad news: you died <strong>EIGHT times</strong> on Well of Sorrow wipes (three times on Wipe #6 alone!) and your Fury DPS swap hit <strong>-53.3%</strong> on the kill. Stick to the shield, kid.”",
 "well": [
   ("Honest Tank Index (69/100, C+) on F6, F22 &amp; F32:", "100% Defensive Stance, solid <strong>Shield Block (58.3% / 64.0% / 50.8%)</strong>, <strong>Demo Shout (37–72%)</strong>, <strong>Thunder Clap (40–56%)</strong>, <strong>94.2% Sunder</strong> on Amethrax, Shield Wall + Last Stand on Tangleclaw, and zero deaths on all 3 tank kills—plus solo-tanked WoS Wipe #5 down to 18%."),
   ("Strong raid consumables (Grade A-):", "Ran <strong>Flask of the Titans</strong> + <strong>Elixir of the Phalanx</strong> on F6–F38, <strong>Elixir of the Mongoose</strong> on all 5 kills, <strong>Rumsey Rum Black Label</strong> (F6), <strong>Well Fed</strong> (3/5), <strong>Winterfall Firewater</strong> + <strong>Healing Potion</strong> (F54), and <strong>2x Nature Protection</strong> on Khalith."),
 ],
 "fixes": [
   ("Fix the Fury DPS rotation &amp; gear gap (-38.2% Khalith, -53.3% WoS):", "Graded strictly as Fury DPS on F38 (294.2 vs 476.0) and F54 (324.1 vs 693.3), you trailed every other DPS by 115+ DPS. You cast Bloodthirst (27x) and Whirlwind (17–19x), but ilvl 56 weapons + only 3 Heroic Strikes &amp; 9 Executes on WoS left huge rage/damage unused."),
   ("Stop chaining graveyard runs on Well of Sorrow (8 deaths):", "Three deaths on Wipe #6 alone (1:36, 1:53 Hydraulic Press, 2:19) made you the raid's #1 gold sink. Dodge Hydraulic Press telegraphs, don't eat cleave in Berserker Stance, and clear Power Overwhelming in slime puddles."),
   ("Drop Rend for Heroic Strike / Revenge while tanking:", "You cast 10–14 Rends per tank boss while only casting 1–2 Heroic Strikes and 4–8 Revenges. Swap Rend GCDs into Revenge and Heroic Strike to push your Tank Index from C+ to B+."),
 ],
},
{
 "name": "Sirena Celese", "spec": "Retribution Paladin", "ilvl": "ilvl 57", "role": "MELEE",
 "tank_index": None,
 "grades": [("Output vs Median", "D", "avg <strong>-35.8%</strong> vs Ret median (-27.8% to -46.1% across all 5 kills)"),
            ("Survivability", "C+", "<strong>0 deaths on all 5 kills</strong>; 6/6 WoS wipe deaths"),
            ("Mechanics / Execution", "C", "<strong>8 Khalith dispels</strong>, BoP on WoS, went Prot on Wipe #4; weak Ret DPS"),
            ("Raid Consumables", "C-", "Mongoose 3/5, Well Fed 1/5, <strong>no Flask/Firewater/Juju</strong>; Mana/HP pots + Nat Prot x2")],
 "overall": "C-",
 "opener": "“You survived all five kills, pitched in <strong>8 dispels</strong> on Khalith, and even put on a shield for Wipe #4—I respect a team player. Problem is, your Retribution damage sat <strong>28% to 46% below median</strong> on every single boss, and you showed up with the thinnest buff ledger in the full-run roster. Light doesn't pay the bills, Paladin!”",
 "well": [
   ("Zero kill deaths &amp; team-first utility:", "Finished every boss kill standing, logged <strong>8 dispels</strong> on Khalith (tied for #2 in raid), cast <strong>Blessing of Protection</strong> on the Well of Sorrow kill, and swapped to Protection for the 3-tank Wipe #4 attempt."),
   ("Decent situational potions:", "Used <strong>2x Nature Protection Potions</strong> on Khalith, <strong>Mana Potions</strong> on F6/22/32, and a <strong>Healing Potion</strong> on the Well of Sorrow kill."),
 ],
 "fixes": [
   ("Overhaul Retribution output (-46.1%, -35.6%, -31.1%, -38.4%, -27.8%):", "You were Boss Ball Dropper on Amethrax and Elder Tangleclaw. In WoW Forever, Judgement does not consume your Seal—keep Judgement on cooldown, maintain 100% Seal uptime, drop Consecration on multi-target adds (Tangleclaw &amp; WoS), and upgrade ilvl 57 weapon slots."),
   ("Bring actual buff consumables (Grade C-):", "Zero Flasks, zero Winterfall Firewater, zero Juju Power, and Well Fed on only 1 of 5 kills (Mongoose on 3/5). Under the 90% Buff Consumables weight, stacking Strength/AP buffs + food + a Flask is free DPS you left in Booty Bay."),
   ("Well of Sorrow wipe survival (6/6 wipes):", "Died to Power Overwhelming (wipe #2) and Merciless Flood (wipe #4). Use Divine Shield proactively to clear stacks or survive Flood."),
 ],
},
{
 "name": "Los Pants", "spec": "Holy Priest (Chillhowl Only — Subbed Out After F6)", "ilvl": "ilvl 59", "role": "HEALER",
 "tank_index": None,
 "grades": [("Output vs Median", "D", "<strong>283.0 HPS (-47.2%</strong> vs Holy median) on Chillhowl"),
            ("Survivability", "B", "<strong>0 deaths</strong> on 1 attended boss pull"),
            ("Mechanics / Execution", "C-", "Only 30% of raid healing on Chillhowl; replaced by Pill Papa for F22+"),
            ("Raid Consumables", "C", "Well Fed + <strong>2x Mana Potions</strong> on Chillhowl; no Flask or Elixir")],
 "overall": "C-",
 "opener": "“One boss, zero deaths, two Mana Potions, and then you vanished like a goblin with an unpaid tab! <strong>283.0 HPS (-47.2%)</strong> left Sylvie carrying 70% of Chillhowl on her back—thank the Cartel that Pill Papa stepped in for the rest of the wing.”",
 "well": [
   ("Zero deaths &amp; low overhealing on Chillhowl:", "Stayed alive through the 3:27 kill with disciplined <strong>16.6% overhealing</strong>."),
   ("Showed up fed with Mana Potions:", "Had <strong>Well Fed</strong> active (100%) and drank <strong>2x Mana Potions (Restore Mana)</strong> during the fight."),
 ],
 "fixes": [
   ("Close the -47.2% Holy Priest throughput gap:", "283.0 HPS vs 535.8 median (while Sylvie pulled 655.0 HPS) means too many idle GCDs. Keep Renew rolling on both dual-tanks (Nvek &amp; Aludra) and pre-cast Heal/Greater Heal into Chillhowl melee swings."),
   ("Bring a Flask or Mana/Healing Elixir for raid pulls:", "Well Fed + 2 Mana Potions got you a C, but a Flask of Distilled Wisdom (like Sylvie and Pill Papa ran) is standard raid prep for Barrow Deeps."),
 ],
},
]

# ---------------------------------------------------------------------------
# Per-boss notes on individual player pages
# ---------------------------------------------------------------------------
EXTRA_NOTE = {
 ("Kaze Moonstalker", "6"): "Snowlder Toss death 3:08; Mongoose/Well Fed + Mana Pot",
 ("Kaze Moonstalker", "22"): "Boss MVP (#1 DPS); Distilled Wisdom + Mongoose + Mana Pot",
 ("Kaze Moonstalker", "32"): "Boss MVP (#1 DPS); Distilled Wisdom + Mongoose + Mana Pot",
 ("Kaze Moonstalker", "38"): "Boss MVP (#1 DPS); 2 Anti-Venom + Mana Pot + Elune's Light",
 ("Kaze Moonstalker", "54"): "0 deaths; Resistance + Mongoose + Well Fed + Healing Pot",
 ("Aludra Vashai", "6"): "Dual-tank (11.3k melee, 39% Block, 94% Sunder, Wall+LS); Titans+Phalanx",
 ("Aludra Vashai", "22"): "Dual-tank (21.7k melee, 51% Block, 55% TClap); Titans+Phalanx",
 ("Aludra Vashai", "32"): "Main Tank (64.3k boss, 67.5% mit, 66% Block, Wall+LS); HP Pot",
 ("Aludra Vashai", "38"): "Solo Tank (63.7k boss, 76% Block, 98% TClap); 2 Nat Prot + 3 Anti-Venom",
 ("Aludra Vashai", "54"): "Shared MT (53.3k boss + adds, 87% Def, 98% Sunder, 16 Exec); 0 deaths",
 ("Lumbro Jack", "6"): "Feral DPS (47 Claws); Distilled Wisdom + Mongoose + Well Fed",
 ("Lumbro Jack", "22"): "Feral DPS + Innervate; Distilled Wisdom + Mongoose + Well Fed",
 ("Lumbro Jack", "32"): "Feral DPS (+7.4% vs median); Distilled Wisdom + Mongoose",
 ("Lumbro Jack", "38"): "8 dispels (12 Cure Poison) + Innervate; Nat Prot + Mana Pot",
 ("Lumbro Jack", "54"): "Dire Bear OT (53.1% Bear, 40.8k Tear melee, 40 Swipes, 6 Mauls, Roar)",
 ("Sorry Apslar", "6"): "Mongoose + Firewater + Juju + Healing Pot + Tea",
 ("Sorry Apslar", "22"): "Mongoose + Firewater + Juju + Well Fed + Healing Pot + Tea",
 ("Sorry Apslar", "32"): "Mongoose + Firewater + Juju + Sapper + Healing Pot",
 ("Sorry Apslar", "38"): "2 dispels; 2 Nat Prot + 2 Anti-Venom + Sapper; died 1s after tank",
 ("Sorry Apslar", "54"): "Boss MVP (#1 DPS by 110); 0 deaths; Mongoose+Firewater+HP Pot",
 ("Gördan Cole", "6"): "#1 DPS on Chillhowl (+5.3%); Mongoose+Firewater+Juju+HP Pot+Tea",
 ("Gördan Cole", "22"): "Titans + Mongoose + Firewater + Juju + Well Fed + HP Pot + Tea",
 ("Gördan Cole", "32"): "Titans + Mongoose + Firewater + Juju + Well Fed + Tea",
 ("Gördan Cole", "38"): "Subtlety swap (-32.4%); Titans + Nat Prot; died 4:10 Blight",
 ("Gördan Cole", "54"): "0 deaths; Mongoose + Firewater + Juju + Well Fed + HP Pot + Tea",
 ("Sylvie Stormrider", "6"): "Boss MVP (98.6% active, 18.9% OH); Distilled Wisdom + Mana Pot",
 ("Sylvie Stormrider", "22"): "91.3% active, 30.7% OH; Distilled Wisdom + Greater Fort + Well Fed",
 ("Sylvie Stormrider", "32"): "89.5% active, 38.9% OH; Distilled Wisdom + Greater Fort + Mana Pot",
 ("Sylvie Stormrider", "38"): "21 dispels (98.2% active, 18.9% OH); Anti-Venom + Mana Pot",
 ("Sylvie Stormrider", "54"): "99.1% active (33.8 CPM), 25.0% OH, 0 deaths; Distilled Wisdom",
 ("Pill Papa", "22"): "Subbed in; 20.6% OH; Distilled Wisdom + Well Fed + Mana Pot",
 ("Pill Papa", "32"): "23.6% OH; Distilled Wisdom + Well Fed + 2x Mana Pot",
 ("Pill Papa", "38"): "12.8% OH; Distilled Wisdom + Well Fed + 2x Mana Pot",
 ("Pill Papa", "54"): "Matched Sylvie (870.9 HPS, -1.4%, 27.5% OH); 0 deaths",
 ("Daemon Grimveil", "6"): "Ball Dropper — died 0:08 to melee (x2); Supreme Power",
 ("Daemon Grimveil", "22"): "Clean recovery (-2.5%); Supreme Power + Mana Pot + 2x Mana Gem",
 ("Daemon Grimveil", "32"): "Supreme Power + Mana Pot + 2x Mana Gem",
 ("Daemon Grimveil", "38"): "Frost swap (-4.8%); 3 Anti-Venom + Mana Pot + 2x Mana Gem",
 ("Daemon Grimveil", "54"): "0 deaths; Well Fed + Healing Pot + 2x Mana Gem (Flask expired)",
 ("Nvek Josben", "6"): "Dual-tank (15.9k melee, 58% Block, 100% Def); Titans+Phalanx+Rum",
 ("Nvek Josben", "22"): "Dual-tank (23.9k melee, 64% Block, 94% Sunder); Titans+Phalanx",
 ("Nvek Josben", "32"): "Add OT (9.7k melee, 51% Block, 72% Demo, Wall+LS); Titans+Phalanx",
 ("Nvek Josben", "38"): "Fury swap (-38.2%); Titans+Phalanx+Mongoose+Well Fed + 2 Nat Prot",
 ("Nvek Josben", "54"): "Ball Dropper (Fury -53.3%); Mongoose+Firewater+Well Fed+HP Pot",
 ("Sirena Celese", "6"): "Mana Pot only (no buff consumables logged); 0 deaths",
 ("Sirena Celese", "22"): "Ball Dropper (-35.6%); Mongoose + Mana Pot; 0 deaths",
 ("Sirena Celese", "32"): "Ball Dropper (-31.1%); Mongoose + Mana Pot; 0 deaths",
 ("Sirena Celese", "38"): "8 dispels; Mongoose + 2x Nature Protection; 0 deaths",
 ("Sirena Celese", "54"): "Blessing of Protection; Well Fed + Healing Pot; 0 deaths",
 ("Los Pants", "6"): "16.6% OH, 30% of raid heals; Well Fed + 2x Mana Pot; left after F6",
}

SYLVIE_WIPE_ACT = {"47": "64.8% active (30 casts)", "49": "78.5% active", "50": "84.1% active",
                   "51": "74.9% active", "52": "82.7% active", "53": "93.8% active"}

HIGHLIGHT = {
 "Kaze Moonstalker": "Best DPS (+12.3% avg), 3x Boss MVP, fewest deaths (4)",
 "Aludra Vashai": "MT all 5 kills (Tank Index 84 · B+), Grade S consumables",
 "Lumbro Jack": "Controller Druid! F54 Dire Bear OT (84 · B+, +35.3% vs bear)",
 "Sorry Apslar": "WoS Boss MVP (#1 DPS, 951.5, +13.4%); Grade A consumables",
 "Gördan Cole": "Grade A+ consumables; solid Combat (+5.3% F6), rough Sub swap",
 "Sylvie Stormrider": "Chillhowl MVP & 21 dispels; fell asleep on WoS wipes (64.8%!)",
 "Pill Papa": "ilvl 56 relief hero: 870.9 HPS (-1.4%) on WoS kill, A- cons.",
 "Daemon Grimveil": "Chillhowl 0:08 death (-95.2%); solid -7.3% avg on F22–54",
 "Nvek Josben": "C+ Tank Index (69) on F6–32; 8 wipe deaths & -53% Fury F54",
 "Sirena Celese": "0 kill deaths, 8 Khalith dispels; -35.8% Ret DPS & C- cons.",
 "Los Pants": "Chillhowl only (-47.2% HPS); 0 deaths, replaced by Pill Papa",
}

FOOT = "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · Barrow Deeps (Dec 22, 2026) · Report vwdmXjQR84Z9nrTp"

EXTRA_CSS = ubrs.EXTRA_CSS + """
  .cover-page .cover-roast { font-size: 6.7pt; line-height: 1.32; padding: 6px 9px; margin-bottom: 6px;
     background: #fffbeb; border: 1px solid #fcd34d; border-left: 4px solid #d97706; border-radius: 5px; }
  .cover-page .cover-roast .opener-tag { font-size: 6pt; }
  table.score-table { width: 100%; border-collapse: collapse; font-size: 6.35pt; border: 1px solid #cbd5e1; margin-bottom: 4px; }
  table.score-table thead th { background: #0f172a; color: #fff; font-size: 5.4pt; font-weight: 700; text-transform: uppercase;
     letter-spacing: 0.3px; padding: 3.5px 3.5px; text-align: center; line-height: 1.15; }
  table.score-table thead th.left { text-align: left; }
  table.score-table tbody td { padding: 3px 3.5px; border-bottom: 1px solid #e2e8f0; text-align: center; vertical-align: middle; line-height: 1.2; }
  table.score-table tbody tr:nth-child(even) td { background: #f8fafc; }
  table.score-table td.left { text-align: left; }
  table.score-table td.hl { text-align: left; font-size: 5.95pt; color: #334155; }
  table.score-table .sp { display: block; font-size: 5.5pt; color: #64748b; }
  table.score-table .grade-pill { font-size: 6.1pt; padding: 0.8px 3.5px; min-width: 20px; }
  .ti-badge { display: inline-block; font-size: 5.8pt; font-weight: 800; padding: 1px 4px; border-radius: 4px; white-space: nowrap; }
  .ti-sub { display: block; font-size: 5.1pt; color: #475569; margin-top: 1px; }

  /* Page 2: Boss Ledger & Per-Boss Synopses */
  .boss-syn-grid { display: flex; flex-direction: column; gap: 6px; margin-bottom: 7px; }
  .boss-card { border: 1px solid #cbd5e1; border-radius: 6px; padding: 6px 9px; background: #ffffff; border-left: 4px solid #1e3a5f; }
  .boss-card.fast { border-left-color: #059669; }
  .boss-card.wall { border-left-color: #dc2626; }
  .boss-card-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 3px; border-bottom: 1px solid #e2e8f0; padding-bottom: 2.5px; }
  .boss-card-title { font-size: 8.4pt; font-weight: 800; color: #0f172a; }
  .boss-card-meta { font-size: 6.3pt; color: #475569; font-weight: 600; }
  .speed-pill { display: inline-block; font-size: 6pt; font-weight: 800; padding: 1px 5px; border-radius: 8px; margin-left: 5px; }
  .speed-fast { background: #dcfce7; color: #065f46; border: 1px solid #86efac; }
  .speed-slow { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
  .boss-story { font-size: 6.8pt; line-height: 1.32; color: #1e293b; margin-bottom: 4px; }
  .boss-callouts { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  .boss-mvp { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 3.5px 6px; font-size: 6.35pt; line-height: 1.28; color: #14532d; }
  .boss-drop { background: #fef2f2; border: 1px solid #fecaca; border-radius: 4px; padding: 3.5px 6px; font-size: 6.35pt; line-height: 1.28; color: #7f1d1d; }
  .tag-mvp { display: inline-block; font-size: 5.5pt; font-weight: 800; text-transform: uppercase; background: #16a34a; color: #fff; padding: 0.5px 4px; border-radius: 3px; margin-right: 4px; }
  .tag-drop { display: inline-block; font-size: 5.5pt; font-weight: 800; text-transform: uppercase; background: #dc2626; color: #fff; padding: 0.5px 4px; border-radius: 3px; margin-right: 4px; }

  /* Tank Index breakdown box on Tank player pages */
  .ti-box { background: #f8fafc; border: 1px solid #94a3b8; border-left: 4px solid #0f172a; border-radius: 5px; padding: 5px 8px; margin-bottom: 6px; }
  .ti-box-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 3.5px; }
  .ti-box-title { font-size: 7pt; font-weight: 800; color: #0f172a; text-transform: uppercase; letter-spacing: 0.3px; }
  .ti-pillars { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
  .ti-pillar { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 4px; padding: 3px 5px; }
  .ti-p-name { font-size: 5.6pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .ti-p-score { font-size: 7.4pt; font-weight: 800; color: #0f172a; margin: 1px 0; }
  .ti-p-note { font-size: 5.5pt; line-height: 1.22; color: #334155; }

  table.pb { width: 100%; border-collapse: collapse; font-size: 6.7pt; border: 1px solid #cbd5e1; margin-bottom: 2px; }
  table.pb th { background: #1e293b; color: #fff; font-size: 5.7pt; text-transform: uppercase; letter-spacing: 0.3px; padding: 3px 4px; text-align: center; }
  table.pb th.left { text-align: left; background: #0f172a; }
  table.pb td { padding: 2.5px 4px; text-align: center; border-bottom: 1px solid #e2e8f0; border-right: 1px solid #f1f5f9; vertical-align: middle; line-height: 1.22; }
  table.pb td.left { text-align: left; }
  table.pb td.boss { text-align: left; font-weight: 700; background: #f1f5f9; white-space: nowrap; }
  table.pb tr.wipe td { background: #fef2f2; }
  table.pb tr.absent td { color: #94a3b8; font-style: italic; }
  table.pb td.note { text-align: left; font-size: 6.1pt; color: #334155; }
  table.pb .swap { display:inline-block; font-size: 5.2pt; font-weight: 800; background: #fef3c7; color: #92400e; border: 1px solid #fbbf24; border-radius: 6px; padding: 0 3px; margin-left: 3px; }
  .pb-note { font-size: 6pt; color: #64748b; line-height: 1.28; }
  .swap-box { font-size: 6.35pt; line-height: 1.3; padding: 5px 8px; margin-bottom: 5px; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #1e3a5f; border-radius: 5px; }
  .method-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-bottom: 5px; }
  .method-card { background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0f172a; border-radius: 5px; padding: 5px 8px; font-size: 6.2pt; line-height: 1.3; color: #1e293b; }
  .method-card.gold { border-left-color: #d97706; background: #fffbeb; border-color: #fde68a; }
  .method-title { font-size: 6.7pt; font-weight: 800; color: #0f172a; margin-bottom: 2px; text-transform: uppercase; letter-spacing: 0.25px; }

  .player-page ul.well-list li, .player-page ol.fix-list li { font-size: 7.3pt; line-height: 1.3; margin-bottom: 3px; }
  .player-page .opener-box { font-size: 7.5pt; line-height: 1.32; padding: 6px 9px; margin-bottom: 6px; }
  .player-page .section { margin-bottom: 6px; }
  .player-page .grade-strip { margin-bottom: 6px; }
  .player-page .player-header { margin-bottom: 6px; padding-bottom: 5px; }
  .cat-card .cat-note { font-size: 5.5pt; }
  .cover-page { padding-top: 0.28in; padding-bottom: 0.24in; }
  .cover-page .page-inner > * { flex-shrink: 0; }
  .cover-page .cover-banner { padding: 9px 14px; margin-bottom: 7px; }
  .cover-page .cover-title { font-size: 13.8pt; }
  .cover-page .summary-grid { margin-bottom: 7px; }
  .cover-page .stat-card { padding: 5px 8px; }
  .cover-page .cover-sec-title { margin-top: 5px; margin-bottom: 3px; }
  .cover-page table.ledger-table tbody td { padding: 2px 5px; font-size: 6.35pt; }
  .cover-page .benchmark-note { margin-bottom: 5px; padding: 4px 8px; }
  .cover-page .page-footer { padding-top: 3px; }
"""

def render_pb(p_name):
    rows = []
    deltas = []
    dd = player_deaths(p_name)
    for f in ["6", "22", "32", "38", "54"]:
        spec, mkey, bucket, role = played(p_name, f)
        val, oh = kill_value(p_name, f)
        if val is None:
            rows.append(f"<tr class='absent'><td class='boss'>{BOSS_LABEL[f]}<span style='display:block;font-weight:500;color:#94a3b8;font-size:5.6pt'>{BOSS_DUR[f]} kill</span></td><td colspan='6'>Not in raid for this pull</td></tr>")
            continue
        mval = med[BOSS_KEY[f]][bucket][mkey][0]
        d = pct(val, mval)
        deltas.append(d)
        unit = "HPS" if bucket == "hps" else "DPS"
        oh_s = f"<br><span style='font-size:5.5pt;color:#64748b'>{oh} OH</span>" if oh else ""
        swap = ""
        if (p_name == "Gördan Cole" and f == "38") or (p_name == "Daemon Grimveil" and f == "38") or            (p_name == "Nvek Josben" and f in ("38", "54")) or (p_name == "Lumbro Jack" and f == "54"):
            swap = "<span class='swap'>SWAP</span>"
        dl = dd.get(f, [])
        dtxt = fmt_d(dl) if dl else "<span style='color:#065f46;font-weight:700'>0</span>"
        note = EXTRA_NOTE.get((p_name, f), "")
        rows.append(f"<tr><td class='boss'>{BOSS_LABEL[f]}<span style='display:block;font-weight:500;color:#64748b;font-size:5.6pt'>{BOSS_DUR[f]} ({BOSS_DELTA_STR[f]})</span></td><td>{spec} <span style='color:#64748b'>({role})</span>{swap}</td><td><strong>{val:.1f}</strong> {unit}{oh_s}</td><td>{mval:.1f} {unit}</td><td>{dpct(d)}</td><td>{dtxt}</td><td class='note'>{note}</td></tr>")
    # WoS wipes summary row(s) — compact so tank pages with Tank Index box fit cleanly on 1 page!
    if p_name == "Los Pants":
        rows.append("<tr class='absent'><td class='boss'>WoS wipes #1–#6</td><td colspan='6'>Not in raid (subbed out after Chillhowl)</td></tr>")
    else:
        wipe_bits = []
        wipe_deaths = 0
        for i, f in enumerate(WIPES, 1):
            dl = dd.get(f, [])
            wipe_deaths += len(dl)
            if p_name == "Sylvie Stormrider":
                kb = ", ".join(f"{k} {t}" for k, t in dl) if dl else "Survived"
                wipe_bits.append(f"<strong>#{i} ({WIPE_PCT[f]}):</strong> {SYLVIE_WIPE_ACT[f]} · {kb}")
            else:
                if dl:
                    kb = ", ".join(f"{k} {t}" for k, t in dl)
                    wipe_bits.append(f"<strong>#{i} ({WIPE_PCT[f]}):</strong> {kb}")
                else:
                    wipe_bits.append(f"<strong>#{i} ({WIPE_PCT[f]}):</strong> <span style='color:#065f46;font-weight:700'>Survived</span>")
        wrole = "Prot (W4) / Ret" if p_name == "Sirena Celese" else ("Solo Tank (W5)" if p_name == "Nvek Josben" else "Raid")
        rows.append(f"<tr class='wipe'><td class='boss'>WoS Wipes #1–#6<span style='display:block;font-weight:500;color:#991b1b;font-size:5.5pt'>68%→5.4%</span></td><td>{wrole}</td><td colspan='3' style='color:#64748b;font-size:5.9pt'>6 progression wipes before Fight 54 kill</td><td><strong>{wipe_deaths}</strong> deaths</td><td class='note'>{' · '.join(wipe_bits)}</td></tr>")
    avg = sum(deltas) / len(deltas)
    return rows, avg

def render_player(p, num, page, total):
    rows, avg = render_pb(p["name"])
    dd = player_deaths(p["name"])
    total_deaths = sum(len(v) for v in dd.values())
    ogc = grade_class(p["overall"])
    cats = "".join(f"""<div class="cat-card"><div class="cat-name">{c}</div><div class="cat-pill {grade_class(g)}">{g}</div><div class="cat-note">{n}</div></div>""" for c, g, n in p["grades"])
    cats += f"""<div class="cat-card"><div class="cat-name">Overall Grade</div><div class="cat-pill {ogc}">{p['overall']}</div><div class="cat-note">{total_deaths} deaths on boss pulls</div></div>"""

    ti_html = ""
    if p["tank_index"]:
        ti = p["tank_index"]
        tigc = grade_class(ti["grade"])
        pillars_html = "".join(
            f"""<div class="ti-pillar"><div class="ti-p-name">{pn}</div><div class="ti-p-score">{ps}</div><div class="ti-p-note">{pnote}</div></div>"""
            for pn, ps, pnote in ti["pillars"]
        )
        ti_html = f"""
      <div class="ti-box">
        <div class="ti-box-head">
          <span class="ti-box-title">Zazzik Tank Index Breakdown — {ti['scope']}</span>
          <span class="ti-badge {tigc}">{ti['score']} / 100 · {ti['grade']}</span>
        </div>
        <div class="ti-pillars">{pillars_html}</div>
      </div>"""

    well = "".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["well"])
    fixes = "".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["fixes"])
    rc = ROLE_CLASS[p["role"]]
    last = " last-page" if page == total else ""
    return f"""
  <section class="page player-page{last}">
    <div class="page-inner">
      <div class="player-header">
        <div class="player-header-left">
          <div class="player-eyebrow"><span>BARROW DEEPS 10-MAN · DEC 22, 2026 · PLAYER AUDIT #{num}</span><span class="role-badge {rc}">{p['role']}</span></div>
          <div class="player-name">{p['name']}</div>
          <div class="player-meta">{p['spec']} &nbsp;·&nbsp; {p['ilvl']}</div>
        </div>
        <div class="overall-grade-box {ogc}"><span class="og-label">Overall Grade</span><span class="og-val">{p['overall']}</span></div>
      </div>
      <div class="grade-strip" style="grid-template-columns: repeat(5, 1fr);">{cats}</div>
      <div class="opener-box"><div class="opener-tag">Zazzik Wizenblatt's One-Line Verdict</div><br>{p['opener']}</div>{ti_html}
      <div class="section">
        <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Per-Boss Numbers — Graded Against Actual Spec &amp; Role Played on Each Boss</h2>
        <table class="pb">
          <thead><tr><th class="left">Boss / Pull</th><th>Spec / Role Played</th><th>Output</th><th>WCL 50th% Median</th><th>vs Median</th><th>Deaths</th><th class="left">Mechanics &amp; Consumables Receipts</th></tr></thead>
          <tbody>{''.join(rows)}</tbody>
        </table>
        <div class="pb-note">Medians: live WCL Forever 2-week 50th-percentile (tank DPS medians for tanks, HPS for healers; no ilvl bracket on WCL Forever). Average vs spec median on attended kills: <strong>{avg:+.1f}%</strong>. Consumables verified from Buffs + Casts tables (90% Buff Consumables / 10% Potions).</div>
      </div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What They Did Well</h2><ul class="well-list">{well}</ul></div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-red"></span>Biggest Fixes — Zazzik's Roast (WoW Forever 1.60.1)</h2><ol class="fix-list">{fixes}</ol></div>
      <footer class="page-footer"><span>{FOOT}</span><span>Page {page} of {total}</span></footer>
    </div>
  </section>"""

def render_cover(total):
    roster_rows = []
    for p in PLAYERS:
        gmap = {c: g for c, g, _ in p["grades"]}
        out_g = gmap.get("Output vs Median", "—")
        surv_g = gmap.get("Survivability", "—")
        mech_g = gmap.get("Mechanics / Execution", "—")
        cons_g = gmap.get("Raid Consumables", "—")
        if p["tank_index"]:
            ti = p["tank_index"]
            ti_cell = f"<span class='grade-pill {grade_class(ti['grade'])}'>{ti['score']}·{ti['grade']}</span><span class='ti-sub'>{ti['scope']}</span>"
        else:
            ti_cell = "<span style='color:#94a3b8'>—</span>"
        out_cell = f"<span class='grade-pill {grade_class(out_g)}'>{out_g}</span>" if out_g != "—" else "<span style='color:#64748b;font-size:5.6pt'>See Tank Index</span>"
        if p["name"] == "Nvek Josben":
            out_cell = f"<span class='grade-pill {grade_class('D-')}'>D-</span><span class='ti-sub'>Fury F38/54</span>"
        if p["name"] == "Lumbro Jack":
            mech_g = "B+"
        roster_rows.append(
            f"<tr>"
            f"<td class='left'><strong>{p['name']}</strong><span class='sp'>{p['spec']} · {p['ilvl']}</span></td>"
            f"<td>{out_cell}</td>"
            f"<td>{ti_cell}</td>"
            f"<td><span class='grade-pill {grade_class(surv_g)}'>{surv_g}</span></td>"
            f"<td><span class='grade-pill {grade_class(mech_g)}'>{mech_g}</span></td>"
            f"<td><span class='grade-pill {grade_class(cons_g)}'>{cons_g}</span></td>"
            f"<td><span class='grade-pill {grade_class(p['overall'])}'>{p['overall']}</span></td>"
            f"<td class='hl'>{HIGHLIGHT[p['name']]}</td>"
            f"</tr>"
        )

    return f"""
  <section class="page cover-page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-eyebrow">STEAMWHEEDLE CARTEL RAID AUDIT · WOW FOREVER 1.60.1 · REPORT V2 (FULL BUFFS &amp; TANK INDEX)</div>
        <div class="cover-title">Zazzik Wizenblatt's Barrow Deeps Performance Audit</div>
        <div class="cover-sub">Tue, Dec 22, 2026 &nbsp;·&nbsp; The Barrow Deeps (10-Man) &nbsp;·&nbsp; Warcraft Logs Forever <code>vwdmXjQR84Z9nrTp</code> &nbsp;·&nbsp; Tonight's Run Only</div>
      </div>

      <div class="summary-grid">
        <div class="stat-card"><div class="stat-label">Bosses Cleared</div><div class="stat-value">5 / 5</div><div class="stat-sub">4 one-shots + Well of Sorrow</div></div>
        <div class="stat-card"><div class="stat-label">Wipes (All WoS)</div><div class="stat-value" style="color:#b91c1c">6 Wipes</div><div class="stat-sub">68% → 59% → 44% → 54% → 18% → 5.4%</div></div>
        <div class="stat-card"><div class="stat-label">Kill Speed vs Median</div><div class="stat-value" style="color:#b45309">1 / 5 Faster</div><div class="stat-sub">Amethrax -10s · Others +7s to +42s</div></div>
        <div class="stat-card"><div class="stat-label">Raid Consumables</div><div class="stat-value" style="color:#065f46">90 / 10 Rule</div><div class="stat-sub">Aludra S · Gördan A+ · Sorry A</div></div>
      </div>

      <div class="cover-roast">
        <div class="opener-tag">Zazzik Wizenblatt's Executive Audit — Full Buffs, Real Tank Roles, Zero Excuses</div><br>
        “Alright, listen up you gold-bleeding mercenaries! My goblin interns finally scraped the <strong>real</strong> Buffs, Casts, and Damage Taken ledgers from Booty Bay—so nobody's getting a phony F on consumables anymore. Turns out most of you actually brought <strong>Flasks, Mongoose, Phalanx, Firewater, Juju, Well Fed, Anti-Venoms, and Potions</strong> (Aludra hit a clean <strong>S</strong>!). Better yet, we verified who actually tanked what: <strong>Aludra Vashai</strong> main-tanked all five kills (including Well of Sorrow!), <strong>Lumbro Jack</strong> jumped into <strong>Dire Bear Form (53.1%)</strong> to off-tank Corrupted Tear on a <em>controller</em>, and <strong>Sylvie Stormrider</strong> literally nodded off to <strong>64.8% active</strong> on Wipe #1 before waking up for the kill. Flip to Page 2 for the Boss-by-Boss MVPs &amp; Ball Droppers, then read your own repair bill.”
      </div>

      <div class="cover-sec-title">Full Roster Scorecard — Spec-Adjusted Grades, Zazzik Tank Index &amp; Real 90/10 Consumables</div>
      <table class="score-table">
        <thead>
          <tr>
            <th class="left" style="width:20%">Player (Spec · ilvl)</th>
            <th style="width:9%">Output vs<br>Median</th>
            <th style="width:11%">Zazzik Tank<br>Index (0–100)</th>
            <th style="width:7.5%">Surviv-<br>ability</th>
            <th style="width:7.5%">Mech /<br>Exec</th>
            <th style="width:8%">Raid<br>Cons.</th>
            <th style="width:6.5%">Over-<br>all</th>
            <th class="left" style="width:30.5%">Key Highlight</th>
          </tr>
        </thead>
        <tbody>{''.join(roster_rows)}</tbody>
      </table>

      <div class="swap-box">
        <strong>Verified Per-Boss Tank Roles &amp; Spec Swaps (Graded Against Actual Role Played):</strong>
        <strong>F6 Chillhowl:</strong> Dual-tank Nvek (15.9k melee) + Aludra (11.3k); Los Pants Holy Priest (subbed out after F6). &nbsp;|&nbsp;
        <strong>F22 Amethrax:</strong> Dual-tank Nvek (23.9k) + Aludra (21.7k); Pill Papa Holy Priest joins. &nbsp;|&nbsp;
        <strong>F32 Elder Tangleclaw:</strong> Aludra MT (64.3k boss + 5.9k add) + Nvek OT adds (9.7k). &nbsp;|&nbsp;
        <strong>F38 Khalith:</strong> Aludra solo-tank (63.7k melee); Nvek Fury DPS, Gördan Subtlety, Daemon Frost. &nbsp;|&nbsp;
        <strong>F54 Well of Sorrow:</strong> <em>Shared tanking</em> — Aludra MT (53.3k boss + 4.5k adds, 87% Def Stance), Lumbro Dire Bear OT (53.1% Bear, 40.8k Corrupted Tear), Nvek Fury DPS.
      </div>

      <div class="benchmark-note">
        <strong>Benchmarks &amp; Scope:</strong> Live Warcraft Logs Forever 2-week 50th-percentile medians (Dec 9–23, 2026) for each player's exact spec and role per boss (tank DPS medians for tanks, HPS for healers; WCL Forever has no ilvl bracket). Tonight's Dec 22 Barrow Deeps run only—no cross-run comparisons.
      </div>

      <footer class="page-footer"><span>{FOOT}</span><span>Page 1 of {total}</span></footer>
    </div>
  </section>"""

def render_boss_page(total):
    ledger_rows = []
    for b in BOSS_SYNOPSES:
        sp_cls = "speed-fast" if b["fast"] else "speed-slow"
        ledger_rows.append(
            f"<tr>"
            f"<td class='left'><strong>{b['boss']}</strong> (F{b['fid']})</td>"
            f"<td><strong>{b['dur']}</strong></td>"
            f"<td>{b['med']}</td>"
            f"<td><span class='speed-pill {sp_cls}'>{b['delta']}</span></td>"
            f"<td class='left' style='font-size:5.9pt'>{b['tanks']}</td>"
            f"<td class='left' style='font-size:5.9pt'>{b['deaths']}</td>"
            f"</tr>"
        )

    cards = []
    for b in BOSS_SYNOPSES:
        c_cls = "fast" if b["fast"] else ("wall" if b["fid"] == "54" else "")
        sp_cls = "speed-fast" if b["fast"] else "speed-slow"
        cards.append(f"""
        <div class="boss-card {c_cls}">
          <div class="boss-card-head">
            <span class="boss-card-title">{b['boss']} <span style="font-weight:500;color:#64748b;font-size:7pt">(Fight {b['fid']})</span></span>
            <span class="boss-card-meta">Kill: <strong>{b['dur']}</strong> vs Forever Median <strong>{b['med']}</strong> <span class="speed-pill {sp_cls}">{b['delta']}</span> &nbsp;·&nbsp; {b['deaths']}</span>
          </div>
          <div class="boss-story">{b['story']}</div>
          <div class="boss-callouts">
            <div class="boss-mvp"><span class="tag-mvp">MVP</span>{b['mvp']}</div>
            <div class="boss-drop"><span class="tag-drop">BALL DROPPER</span>{b['dropper']}</div>
          </div>
        </div>""")

    return f"""
  <section class="page cover-page">
    <div class="page-inner">
      <div class="cover-sec-title" style="margin-top:0">Boss-by-Boss Ledger — Kill Speed vs. Warcraft Logs Forever 50th-Percentile Median</div>
      <table class="ledger-table" style="margin-bottom:6px">
        <thead>
          <tr>
            <th class="left" style="width:19%">Boss (Fight)</th>
            <th style="width:8%">Kill Time</th>
            <th style="width:9%">50th% Med</th>
            <th style="width:12%">Speed Delta</th>
            <th class="left" style="width:30%">Verified Tank Setup</th>
            <th class="left" style="width:22%">Kill Deaths / Wipes</th>
          </tr>
        </thead>
        <tbody>{''.join(ledger_rows)}</tbody>
      </table>

      <div class="cover-sec-title" style="margin-top:2px">Per-Boss Synopses — Fight Breakdown, MVP &amp; Ball Dropper</div>
      <div class="boss-syn-grid">{''.join(cards)}</div>

      <div class="method-grid">
        <div class="method-card">
          <div class="method-title">Zazzik Tank Index Formula (0–100 → F to S+)</div>
          Tanks are never judged on raw raid DPS. Every tank/off-tank is graded on four log-verifiable pillars:
          <strong>Threat &amp; Boss Control (30%)</strong>, <strong>Mitigation &amp; Survivability (30%)</strong>,
          <strong>Raid Protection &amp; Utility (20%)</strong>, and <strong>Tempo &amp; Tank-Spec Output vs. Tank Median (20%)</strong>.
          Dual-spec tanks (Nvek on F38/54) are graded as Fury DPS on non-tank bosses.
        </div>
        <div class="method-card gold">
          <div class="method-title">Raid Consumables Weighting (90% Buffs / 10% Potions)</div>
          Verified directly from WCL Buffs + Casts tables across all 5 kills. <strong>90% weight</strong> goes to persistent buff consumables
          (Flasks of Titans/Supreme Power/Distilled Wisdom, Mongoose, Phalanx, Greater Fortitude, Firewater, Juju Power, Well Fed, Anti-Venom).
          <strong>10% weight</strong> goes to combat/health/mana potions—zero potion fixation.
        </div>
      </div>

      <footer class="page-footer"><span>{FOOT}</span><span>Page 2 of {total}</span></footer>
    </div>
  </section>"""

def build():
    total = 2 + len(PLAYERS)
    pages = "".join(render_player(p, i + 1, i + 3, total) for i, p in enumerate(PLAYERS))
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Zazzik Wizenblatt Audit v2 — Barrow Deeps (Dec 22, 2026)</title>
<style>{base.CSS}{EXTRA_CSS}</style></head><body>{render_cover(total)}{render_boss_page(total)}{pages}</body></html>"""
    with open(HTML, "w", encoding="utf-8") as fh:
        fh.write(html)
    res = subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox", "--print-to-pdf-no-header", f"--print-to-pdf={PDF}", f"file://{HTML}"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr)
    print(f"Built {PDF} ({total} expected pages)")

if __name__ == "__main__":
    build()
