#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — UBRS, Mon Dec 28, 2026 (WCL Forever gz2drmtBJpGCLxh4).
Self-contained generator reusing zazzik_v2_engine. Combines Fight 1 (Pyroguard Emberseer),
Fight 2 (main UBRS, 51 pulls), and Fight 3 (General Drakkisath kill, excluding 5:29 pre-pull downtime)
as one unified run with pull-bounded presence windows for partial-run players.
No Loot Goblin section, no potion penalties (UBRS is not a normal raid), Tank Index for Aludra & Sirena (F3)."""
import os
import sys

ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)
from zazzik_v2_engine import build

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
B = "<span class='best'>"
W = "<span class='worst'>"
E = "</span>"
NO_MED = "No WCL Forever per-boss median"


def pb(vals, notes):
    labels = [
        "Pyroguard Emberseer (F1)",
        "Solakar Flamewreath (F2 p12)",
        "Warchief Rend Blackhand (F2 p29)",
        "The Beast (F2 p41)",
        "Drakkisath Wipe #1 (F2 p47, 99.6%)",
        "Drakkisath Wipe #2 (F2 p49, 100%)",
        "General Drakkisath Kill (F3 p1)",
    ]
    out = []
    for i, l in enumerate(labels):
        v, dt = vals[i]
        cls = "wipe" if i in (4, 5) else ""
        out.append((l, [v, dt], notes[i] if i < len(notes) else "", cls))
    return out


RUN = {
    "pdf_path": f"{OUT}/ubrs-2026-12-28-zazzik-roast-v2.pdf",
    "html_path": f"{OUT}/html/ubrs-2026-12-28-zazzik-roast-v2.html",
    "doc_title": "Zazzik Wizenblatt Audit v2 — UBRS (Dec 28, 2026)",
    "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE AUDIT · WOW FOREVER 1.60.1 · REPORT V2",
    "title": "Zazzik Wizenblatt's UBRS Performance Audit",
    "subtitle": "Mon, Dec 28, 2026 · 9:16–10:13 PM CT · Upper Blackrock Spire (10-Man) · Warcraft Logs Forever gz2drmtBJpGCLxh4 · Tonight's Run Only",
    "short_name": "UBRS, Dec 28, 2026",
    "player_eyebrow": "UBRS 10-MAN · DEC 28, 2026",
    "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · UBRS (Dec 28, 2026) · Report gz2drmtBJpGCLxh4",
    "cards": [
        ("accent-navy", "Run Time vs Median", "56:13 elapsed", "Emberseer start to Drakkisath kill · +13:49 vs 42:24 WCL UBRS median"),
        ("accent-green", "Bosses Killed", "5 / 5", "2 Drakkisath trash-pile wipes · 0 deaths on kill"),
        ("accent-red", "Deaths", "19 Deaths", "18 in F2 (17 on Drakk wipes) · 1 pre-pull in F3"),
        ("accent-amber", "Consumables", "Not Graded", "UBRS is not a normal raid · no potion penalties"),
    ],
    "cover_roast": (
        "“Listen up, you gold-bleeding mercenaries! My goblin interns stitched together all three pieces of your Upper Blackrock Spire ledger — "
        "Fight 1 (Emberseer), Fight 2 (48:08 across 51 pulls), and Fight 3 (mislabeled Lower Blackrock Spire by the site, carrying your 1:45 Drakkisath kill after 5:29 of standing around). "
        "From the Emberseer pull to the Drakkisath kill, <strong>56:13</strong> elapsed — <strong>+13:49</strong> over the <strong>42:24</strong> Warcraft Logs Forever UBRS duration median (37,821 parses). That includes 5:29 of downtime in Fight 3 before the kill and the two chaotic Drakkisath trash-pile wipes, which cost 17 repair bills! "
        "<strong>Darrgen Forever</strong> (+27.9% vs Subtlety median) and <strong>Sorry Apslar</strong> (-0.1% vs Combat median, 10 of 12 interrupts) carried the ledger, while <strong>Sirena Celese</strong> swapped to Protection on Fight 3 to main-tank Drakkisath (<strong>Tank Index 86/100</strong>) beside <strong>Aludra Vashai</strong> (<strong>Tank Index 83/100</strong>) on the Chromatic Elite Guard. "
        "Meanwhile, <strong>Sylvie Stormrider</strong> cast <strong>Skinning 59 times</strong> and <strong>Turkelton Turk</strong> lagged at <strong>-55.4%</strong>. Read your own repair bills!”"
    ),
    "table_title": "Overall Roster Scorecard — Unified UBRS Run (F–S+ Scale · Zazzik Tank Index for Tanks · Presence-Adjusted)",
    "columns": [
        ("output", "Output vs<br>Median"),
        ("ti", "Tank<br>Index"),
        ("surv", "Surviva-<br>bility"),
        ("util", "Utility &amp;<br>Control"),
        ("boss", "Boss<br>Exec."),
    ],
    "swap_note": (
        "<strong>Unified Run, Partial-Presence &amp; Dual-Spec Fairness:</strong> <strong>Run time:</strong> the headline is the full elapsed time from the start of Fight 1 (Emberseer) to the end of the Drakkisath kill, 56:13. Leaving out the 5:29 of downtime in Fight 3 before the kill gives 50:44. For player rates, Fights 1, 2, and the Fight 3 Drakkisath kill are combined, and the 5:29 of Fight 3 downtime before the kill is left out of the rate windows. "
        "Full-run players use the full Fight 2 duration (48:08, no trimming 1–2 idle pulls). Three genuine partial-run players are judged strictly over their pull-bounded Fight 2 presence windows: "
        "<strong>Sgt Grape</strong> (pulls 1–31, 22:54), <strong>Glutenfree Buns</strong> (pulls 21–49, 29:04 + F3 kill), and <strong>Pill Papa</strong> (pulls 47–50, 10:00 + F3 kill); missed bosses are marked Absent. "
        "<strong>Sirena Celese</strong> played Retribution in F1+F2 (graded vs Ret median) and swapped to Protection in F3 to main-tank Drakkisath (graded on Tank Index)."
    ),
    "benchmark_note": (
        "<strong>Benchmark:</strong> Warcraft Logs Forever 2-week 50th-percentile whole-dungeon medians (UBRS boss=10255, Dec 14–28, all ilvls; group avg ilvl 59.55 in F2). "
        "Tank DPS is compared strictly to its own tank-spec median (Prot Warrior 137.88; Prot Paladin 155.58). Individual dungeon boss kill-time medians are not published by WCL Forever (HTTP 404); whole-run speed is compared to the 42:24 UBRS duration median."
    ),
    "boss_note": (
        "<strong>Kill-Time Note:</strong> Warcraft Logs Forever does not publish per-boss median kill times for dungeon bosses (all boss IDs return HTTP 404). "
        "Whole-run speed is benchmarked against the UBRS 2-week 50th-percentile median of 42:24 (37,821 parses; median 5 deaths, 1,728 DPS, 400 HPS). "
        "Both Drakkisath wipes (F2 p47 &amp; p49) included heavy surrounding trash; the log tables do not record whether Drakkisath reset during either wipe.<br><strong>Methodology:</strong> Per-boss rates cover only that pull. Whole-run uptimes include time between pulls, and slower runs lower everyone's whole-run rates."
    ),
    "cons_title": "UBRS Consumable Policy (No Potion Penalties)",
    "cons_text": (
        "Per standing Zazzik rules, <strong>UBRS is not a normal raid</strong> and potions are expensive. "
        "No player is graded or penalized on consumables or potions in this audit. Consumable grading (90% buff consumables / 10% potions) is reserved strictly for actual raids."
    ),
    "pb_cols": ["DPS / HPS", "DTPS / Deaths"],
    "pb_note": '',
    "bosses": [
        {
            "boss": "1. Pyroguard Emberseer (Fight 1 — Standalone)",
            "result": "KILL (0 deaths)",
            "dur": "0:36",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Aludra Vashai (615.1 DTPS, 22.2k DT)",
            "story": "Not flagged as a boss by WCL (logged as standalone trash before F2), but verified dead at 0:36 (50.9k damage taken). Seven players were present; Aludra soaked 22.2k (615.1 DTPS) while Los Pants (621.1 HPS) and Sylvie (454.3 HPS) kept everyone standing.",
            "mvp": "<strong>Darrgen Forever</strong> (513.6 DPS, 18.5k) &amp; <strong>Los Pants</strong> (621.1 HPS, 22.4k) — clean burst and zero deaths.",
            "dropper": "<strong>Dracula Heisman</strong> (95.3 DPS, 3.4k total) — barely woke up before Emberseer hit the floor; less than a third of tank Aludra's 345.8 DPS.",
        },
        {
            "boss": "2. Solakar Flamewreath (Fight 2, Pull 12)",
            "result": "KILL (0 deaths)",
            "dur": "0:20",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Aludra Vashai (1.5k DT; melee shared)",
            "story": "Also unflagged by WCL but verified dead in 20.5s (53.7k damage taken). Clean 9-player burn before Glutenfree Buns and Pill Papa joined the group; melee shredded Solakar before tank damage even ramped.",
            "mvp": "<strong>Sorry Apslar</strong> (798.1 DPS, 16.4k) — deleted nearly a third of the boss's health bar in 20 seconds.",
            "dropper": "<strong>Turkelton Turk</strong> (175.2 DPS, 3.6k) — lowest DPS present, less than half of fellow Ret Paladin Sirena Celese's 454.3 DPS.",
        },
        {
            "boss": "3. Warchief Rend Blackhand (Fight 2, Pull 29)",
            "result": "KILL (0 deaths)",
            "dur": "0:35",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Aludra Vashai (165.3 DTPS, 5.9k DT)",
            "story": "Crisp 35-second kill with zero deaths. All five top melee blasted 480–824 DPS while Aludra held Rend cleanly (5.9k DT) and Sylvie (178.4 HPS) + Los Pants (154.1 HPS) cruised.",
            "mvp": "<strong>Darrgen Forever</strong> (823.6 DPS, 29.3k) &amp; <strong>Sorry Apslar</strong> (755.4 DPS, 26.9k) — rogue duo melted Rend in 35 seconds.",
            "dropper": "<strong>Glutenfree Buns</strong> (142.3 DPS, 5.1k) — even accounting for ilvl 50, trailed tank Aludra's 212.5 DPS by 70 DPS.",
        },
        {
            "boss": "4. The Beast (Fight 2, Pull 41)",
            "result": "KILL (0 deaths)",
            "dur": "0:59",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Aludra Vashai (476.1 DTPS, 28.5k DT)",
            "story": "59-second clean kill after Sgt Grape's departure (9 players present). Aludra soaked 28.5k (476.1 DTPS) while Los Pants (400.8 HPS) and Sylvie (381.8 HPS) pumped 782.6 combined HPS with zero deaths.",
            "mvp": "<strong>Darrgen Forever</strong> (906.8 DPS, 54.3k!) — nearly doubled every other DPS in the raid on a 59-second single-target boss.",
            "dropper": "<strong>Glutenfree Buns</strong> (213.3 DPS, 12.8k) &amp; <strong>Turkelton Turk</strong> (258.1 DPS, 15.5k) — both finished close to tank Aludra (247.3 DPS) while Dracula ate 8.1k DT (135.4 DTPS).",
        },
        {
            "boss": "5. General Drakkisath (F2 p47 &amp; p49 Wipes → F3 p1 Kill)",
            "result": "KILL on Attempt 3 (0 deaths on kill)",
            "dur": "1:45 kill (0:33 &amp; 0:57 wipes)",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "wall",
            "tanks": "F3 Kill: Sirena Celese MT Drakk (44.3k, 54.2%), Aludra OT Guard (17.5k, 74.7%)",
            "story": "Wipe #1 (p47, 0:33, 99.58% HP, 8 deaths) pulled Rage Talon Fire Tongue (23.2k DT), Chromatic Elite Guard, Rage Talon Captain, and Blackhand Iron Guard alongside Drakkisath. Wipe #2 (p49, 0:57, 100% HP, 9 deaths) again included Rage Talon Dragon Guard, Captain, Blackhand Elite, and Iron Guard. After regrouping into Fight 3, Sirena swapped to Protection to MT Drakkisath and Aludra locked down the Chromatic Elite Guard — producing a spotless 1:45, 0-death kill!",
            "mvp": "<strong>Sirena Celese</strong> (Prot swap MT, 46.5% mit, 0 deaths) &amp; <strong>Sylvie Stormrider</strong> (578.5 HPS, 61.0k, 26.8% OH) + <strong>Darrgen Forever</strong> (578.0 DPS, 60.9k).",
            "dropper": "<strong>The F2 Trash-Pile Pulls</strong> (17 wipe deaths!) — plus <strong>Turkelton Turk</strong> (recorded 0 damage on Wipe #1 after dying on p45 trash; took 5.9k Flamestrike on the kill) and <strong>Dracula Heisman</strong> (2.8 DPS on Wipe #2).",
        },
    ],
    "players": [],
}

P = RUN["players"]

# 1. Aludra Vashai
P.append({
    "name": "Aludra Vashai",
    "spec": "Protection Warrior (MT F1–F2 · OT Guard F3)",
    "role": "TANK",
    "ilvl": "ilvl 61",
    "overall": "B+",
    "grades": {"output": ("—", ""), "surv": ("A-", "0 kill deaths"), "util": ("B-", "149 TClaps"), "boss": ("A-", "100% Guard melee")},
    "highlight": "Tank Index 83/100 (B+) · -3.8% vs Prot War median · 65.5% mit on Guard",
    "tank_index": {
        "score": 83,
        "grade": "B+",
        "scope": "MT F1–F2 · OT F3",
        "pillars": [
            ("Threat &amp; Boss Control (30%)", "25/30", "0 threat-loss kill deaths; 161 Shield Slam, 202 Revenge, 61 Taunt in F2; 100% of Chromatic Elite Guard melee on F3 kill (17.5k, 74.7% share)."),
            ("Mitigation &amp; Survivability (30%)", "25/30", "58.25% mit (F2) &amp; 65.50% mit on Guard (F3); Shield Block 239 casts in F2, 55.2% of the F3 kill; 2 Last Stands + 1 Shield Wall; 0 kill deaths."),
            ("Raid Protection &amp; Utility (20%)", "15/20", "143 Thunder Claps in F2 &amp; 6 on the F3 kill (82.2% of the kill); 4 Shield Bashes (1 listed interrupt). Demo Shout 6 casts in F2, 0 on F3; Sunder Armor 9 casts in F2, 7 on F3."),
            ("Tempo &amp; Tank Output (20%)", "18/20", "132.7 combined DPS (-3.8% vs 137.88 Prot War median); 50/51 F2 pulls; 345.8 Emberseer, 247.3 Beast. Run time slowed by F2 Drakk wipes."),
        ],
    },
    "strip": [
        ("Tank Index", ("B+", "83/100 · MT F1–2, OT F3")),
        ("Tank DPS vs Med", ("B+", "132.7 (-3.8% vs 137.9)")),
        ("Survivability", ("A-", "0 kill deaths · 58.3% mit")),
        ("Utility &amp; Debuffs", ("B-", "149 TClap · 6 Demo")),
        ("Boss Execution", ("A-", "Spotless Guard OT")),
    ],
    "opener": "“Aludra Vashai, you kept the Cartel's repair bills off the boss kills and locked down the Chromatic Elite Guard on Drakkisath like a goblin vault! <strong>Tank Index 83/100 (B+)</strong> and <strong>132.7 DPS (-3.8% vs Prot Warrior median)</strong> is solid steel — but Fight 2 shows only 6 Demoralizing Shouts and 9 Sunder Armors across 51 pulls!”",
    "pb": pb(
        [
            (f"{B}345.8 DPS{E}", "615.1 DTPS · 0d"),
            ("115.1 DPS", "72.2 DTPS · 0d"),
            ("212.5 DPS", "165.3 DTPS · 0d"),
            ("247.3 DPS", "476.1 DTPS · 0d"),
            ("162.4 DPS", "417.7 DTPS · 1d"),
            ("124.7 DPS", "306.3 DTPS · 1d"),
            ("166.1 DPS", "321.7 DTPS · 0d"),
        ],
        [
            "Solo-tanked Emberseer cleanly (22.2k DT)",
            "Fast 20s burn; melee shared",
            "Clean Rend tanking (5.9k DT)",
            "Soaked 28.5k DT cleanly",
            "Died 36:57 to Fire Blast (trash pile)",
            "Died 41:55 to Chromatic Elite Guard",
            "OT Chromatic Guard: 100% melee, 65.5% mit, 55.2% Shield Block (kill)",
        ],
    ),
    "well": [
        ("Textbook off-tanking on the Drakkisath kill (F3):", "Took 100% of Chromatic Elite Guard melee (17.5k, 74.65% share) at 65.50% mitigation, with Shield Block up for 55.16% of the kill (12 casts), Thunder Clap 82.15%, Sunder Armor 43.99%, and Last Stand 18.98% of the kill — zero deaths."),
        ("Right on the Protection Warrior UBRS median (-3.8%):", "132.7 combined DPS vs 137.88 median (130.1 / -5.6% F2+F3k) with heavy core threat volume in F2 (161 Shield Slams, 202 Revenges, 305 Heroic Strikes, 239 Shield Blocks)."),
        ("Zero deaths across all five boss kills:", "Contributed on 50 of 51 Fight 2 pulls; held Defensive Stance for 99.06% of the Drakkisath kill."),
    ],
    "fixes": [
        ('Shout at the trash, not just the General!', 'Only 6 Demoralizing Shouts and 9 Sunder Armors in all of Fight 2, where melee alone dealt you 222.7k damage. You found 7 Sunders on the Drakkisath kill, but zero Demoralizing Shouts there. Open big packs and bosses with Demoralizing Shout and put Sunder Armor on the main target!'),
        ("Time that shield for the Guard's heavy hits!", "On the Drakkisath kill, Shield Block covered 55.16% of the fight (12 casts), and you took 12.5k melee. Use Shield Block against heavy melee spikes from Drakkisath and the Chromatic Elite Guard — the Cartel doesn't insure captains who forget their own shield!"),
    ],
})

# 2. Sirena Celese
P.append({
    "name": "Sirena Celese",
    "spec": "Retribution (F1–F2, ilvl 61) · Protection MT (F3, ilvl 59)",
    "role": "TANK",
    "ilvl": "ilvl 61 / 59",
    "overall": "B+",
    "grades": {"output": ("B", "-12.0% Ret"), "surv": ("B+", "0 kill deaths"), "util": ("B", "5.5k LoH · 25 HoJ"), "boss": ("A", "Drakk MT swap")},
    "highlight": "Ret -12.0% (F1+F2) · Swapped Prot for Drakk kill → Tank Index 86/100 (A-)",
    "tank_index": {
        "score": 86,
        "grade": "A-",
        "scope": "Drakk MT (F3)",
        "pillars": [
            ("Threat &amp; Boss Control (30%)", "27/30", "Main-tanked General Drakkisath (44.3k, 54.18% share, 0 threat deaths); Righteous Fury 96.5%, Seal of Fury 81.9%, 9 Judgements, 9 Consecrations."),
            ("Mitigation &amp; Survivability (30%)", "26/30", "46.45% mit on Drakkisath (420.5 DTPS), Holy Shield 48.2% (6 casts), Shieldsworn 39.0%, Redoubt 20.1%, clean Divine Shield (1.5%), 0 deaths."),
            ("Raid Protection &amp; Utility (20%)", "16/20", "Anchored a spotless 1:45 zero-death kill after two wipes. 25 Hammer of Justice stuns in F2 helped control the packs."),
            ("Tempo &amp; Tank Output (20%)", "17/20", "147.9 DPS on the 1:45 Drakkisath kill (7 Holy Strikes, 9 Consecrations (64.2% of the kill), 2 Swift Judgements) — strong Prot output on the kill."),
        ],
    },
    "strip": [
        ("Ret Output (F1+2)", ("B", "195.9 (-12.0% vs 222.5)")),
        ("Tank Index (F3)", ("A-", "86/100 · Drakk MT")),
        ("Survivability", ("B+", "0 kill deaths · 2 wipes")),
        ("Utility", ("B", "5.5k LoH · 25 HoJ")),
        ("Boss Execution", ("A", "Clutch spec swap")),
    ],
    "opener": "“Now THAT is how you earn a Cartel bonus, Sirena Celese! After two messy Drakkisath wipes as Retribution (<strong>195.9 DPS, -12.0% vs Ret median</strong>), you strapped on a shield in Fight 3, main-tanked Drakkisath at <strong>Tank Index 86/100 (A-)</strong>, and closed the sale with zero deaths. Your Retribution output still sat 12.0% under the median, friend!”",
    "pb": pb(
        [
            ("453.7 DPS", "152.6 DTPS · 0d"),
            ("454.3 DPS", "90.1 DTPS · 0d"),
            (f"{B}480.5 DPS{E}", "30.9 DTPS · 0d"),
            ("470.7 DPS", "94.7 DTPS · 0d"),
            ("147.2 DPS", "263.6 DTPS · 1d"),
            ("49.6 DPS", "297.1 DTPS · 1d"),
            ("147.9 DPS (Prot)", "448.3 DTPS · 0d"),
        ],
        [
            "Ret: #2 DPS on Emberseer (16.4k)",
            "Ret: #3 DPS on Solakar (9.3k)",
            "Ret: 17.1k dmg, clean kill",
            "Ret: #3 DPS on The Beast (28.2k)",
            "Ret: died 37:02 to Fire Blast",
            "Ret: died 41:55 to Drakkisath Melee",
            "Prot MT: 44.3k Drakk DT (54.2%), 46.5% mit, 0 deaths",
        ],
    ),
    "well": [
        ("Clutch Protection spec swap on Fight 3 (Tank Index 86/100, A-):", "Held General Drakkisath cleanly for the entire 1:45 kill (54.18% of Drakkisath's damage, 46.45% mitigated, Righteous Fury 96.50%, Seal of Fury 81.89%, Holy Shield 48.16% of the kill) with zero deaths."),
        ("Consistent Retribution output across F1+F2:", "195.9 DPS (-12.0% vs 222.53 Ret median; 192.7 / -13.4% F2-only), hitting 453–480 DPS on every single F1–F2 boss kill with 99 Consecrations (111.1k, 20.0% of dmg), 152 Judgements, and 114 Holy Strikes."),
        ("Smart emergency Lay on Hands:", "Dropped a 5.5k Lay on Hands in F2 with only 13.86% overheal — real value, not wasted copper."),
    ],
    "fixes": [
        ("Save Holy Shield for the General's heavy hits!", "On the Drakkisath kill, Holy Shield was up for 48.16% of the fight (6 casts), and you took 47.2k damage, the most in the raid, including 19.0k melee. Use Holy Shield against the boss's heavy melee spikes — spare the healers those repair bills!"),
        ('Quit soaking melee in your Retribution boots!', "As Retribution in Fight 2 you took 41.1k melee damage across 69 hits, 42.00% of all the damage you took there, including 8.3k from Blackhand Elites and 6.7k from Drakkisath. Let the tank open each pack and stick to the tank's target; if a mob turns on you and your health is sinking, use Divine Shield!"),
        ('Stay in the fight when a boss pull turns ugly!', 'On Wipe #2 you took 16.9k damage and did only 49.6 DPS before Drakkisath melee killed you. If an enemy turns on you, run it back toward the tank so the tank can taunt it, then get straight back to Judgement and Holy Strike!'),
    ],
})

# 3. Darrgen Forever
P.append({
    "name": "Darrgen Forever",
    "spec": "Subtlety Rogue",
    "role": "DPS",
    "ilvl": "ilvl 64",
    "overall": "A",
    "grades": {"output": ("S", "+27.9%"), "surv": ("B+", "1 death"), "util": ("C-", "0 interrupts"), "boss": ("S", "#1 on 4/5")},
    "highlight": "Run DPS MVP: 283.6 DPS (+27.9% vs Sub median) · 906.8 on The Beast",
    "strip": [
        ("Output vs Median", ("S", "283.6 (+27.9% vs 221.7)")),
        ("Survivability", ("B+", "1 death · survived W2")),
        ("Utility (Kicks)", ("C-", "0 Kick casts")),
        ("Boss Execution", ("S", "#1 DPS on 4/5 kills")),
    ],
    "opener": "“Darrgen Forever, you're the only mercenary here making the Cartel actual profit! <strong>283.6 DPS (+27.9% above the Subtlety Rogue median)</strong>, #1 on four of five boss kills, and a monstrous <strong>906.8 DPS</strong> on The Beast. You recorded no Kick casts, and 105.8k damage taken in Fight 2 was the most of any DPS!”",
    "pb": pb(
        [
            ("513.6 DPS", "128.3 DTPS · 0d"),
            ("532.2 DPS", "69.6 DTPS · 0d"),
            ("823.6 DPS", "75.3 DTPS · 0d"),
            (f"{B}906.8 DPS{E}", "31.8 DTPS · 0d"),
            ("90.4 DPS", "274.3 DTPS · 1d"),
            ("157.9 DPS", "107.5 DTPS · 0d"),
            ("578.0 DPS", "143.6 DTPS · 0d"),
        ],
        [
            "#1 DPS on Emberseer (18.5k)",
            "#2 DPS on Solakar (10.9k)",
            "#1 DPS on Rend (29.3k)",
            "#1 DPS on The Beast (54.3k — nearly 2x #2!)",
            "Died during Wipe #1 chaos",
            "Survived Wipe #2 (9.0k dmg)",
            "#1 DPS on Drakkisath kill (60.9k; 15.1k DT)",
        ],
    ),
    "well": [
        ("Crushed the Subtlety Rogue UBRS median by +27.9%:", "283.6 combined DPS vs 221.67 median (280.8 / +26.7% F2+F3k) at ilvl 64, driven by 365 Hemorrhages (37.1% crit), 73 Death Marks (121.8k), 64 Garrotes (79.6k), and 71 Eviscerates."),
        ("Dominant boss killer — #1 on 4 of 5 bosses:", "Topped Emberseer (513.6), Rend (823.6), The Beast (906.8), and General Drakkisath (578.0), and finished #2 on Solakar (532.2)."),
        ("Survived Wipe #2:", "Only 1 death all night (Wipe #1); kept cool and stayed alive when 9 teammates fell on Wipe #2."),
    ],
    "fixes": [
        ('Those boots work for kicking too!', 'Not a single Kick in Fight 2 or on the Drakkisath kill! Sorry Apslar cast Kick 13 times in Fight 2 and carried 10 interrupts. Put Kick to work on enemy casts like Flamestrike, Frostbolt, and Lightning Bolt — split the labor, you greedy dagger!'),
        ('Stop letting the mobs beat the profit out of you!', 'You soaked 105.8k damage in Fight 2, the most of any DPS, and 67.2k of it was melee. Wait for the tank to grab the pack, and when enemies turn on you, use Vanish or Feint instead of billing the healers!'),
        ("Drakkisath shouldn't know your name!", "On the Drakkisath kill you took 15.1k, again the most of any DPS: 8.6k from Drakkisath and 4.4k from the Chromatic Elite Guard. A single Mortal Strike cost you 4.1k and a Cleave another 1.9k. Stay with the tank's target, and use Evasion or Vanish when an enemy turns on you instead of handing the healers a second tank!"),
    ],
})

# 4. Sorry Apslar
P.append({
    "name": "Sorry Apslar",
    "spec": "Combat Rogue",
    "role": "DPS",
    "ilvl": "ilvl 58",
    "overall": "A-",
    "grades": {"output": ("B+", "-0.1%"), "surv": ("B+", "1 death"), "util": ("S", "10 interrupts · 13 Kicks"), "boss": ("A", "#1 Solakar · #2x3")},
    "highlight": "243.9 DPS (-0.1% vs median @ ilvl 58) · 10/12 group interrupts · SnD 51.3% of Drakk kill",
    "strip": [
        ("Output vs Median", ("B+", "243.9 (-0.1% vs 244.2)")),
        ("Survivability", ("B+", "1 death · survived W1")),
        ("Utility &amp; Kicks", ("S", "10 interrupts · 13 Kicks")),
        ("Boss Execution", ("A", "#1 Solakar, #2 on 3")),
    ],
    "opener": "“Sorry Apslar, you hit the Combat Rogue median to the tenth of a DPS (<strong>243.9 vs 244.17, -0.1%</strong>) at ilvl 58 AND carried <strong>10 of the raid's 12 interrupts</strong> — Slice and Dice was up for <strong>51.33%</strong> of the Drakkisath kill — that's half a fight without your best grease, friend!”",
    "pb": pb(
        [
            ("Absent", "—"),
            (f"{B}798.1 DPS{E}", "100.0 DTPS · 0d"),
            ("755.4 DPS", "0.0 DTPS · 0d"),
            ("471.8 DPS", "93.3 DTPS · 0d"),
            ("128.6 DPS", "114.1 DTPS · 0d"),
            ("227.9 DPS", "159.3 DTPS · 1d"),
            ("524.4 DPS", "78.6 DTPS · 0d"),
        ],
        [
            "Not present for F1 Emberseer",
            "#1 DPS on Solakar (16.4k)",
            "#2 DPS on Rend (26.9k, 0 DT!)",
            "#2 DPS on The Beast (28.3k)",
            "Survived Wipe #1 cleanly",
            "#1 DPS on Wipe #2 (13.0k); died 42:02 Flamestrike",
            "#2 DPS on Drakkisath kill (55.3k)",
        ],
    ),
    "well": [
        ("Utility MVP of the UBRS run:", "Delivered 10 of the group's 12 listed interrupts in F2 (13 Kicks), and 21 Cheap Shots — doing the dirty work nobody else touched."),
        ("Dead-on Combat Rogue median at ilvl 58:", "243.9 combined DPS (-0.1% vs 244.17 median) with 353 Sinister Strikes, 129 Eviscerates, 14 Blade Flurries (72.8k cleave), and 98 Shanks."),
        ("Clean boss execution &amp; survival:", "#1 on Solakar (798.1), #2 on Rend (755.4, 0 DT!), The Beast (471.8), and Drakkisath kill (524.4); only 1 death all night (survived Wipe #1)."),
    ],
    "fixes": [
        ('Slice and Dice fell off during half the final kill!', 'On the 1:45 Drakkisath kill, Slice and Dice was up for only 51.33% of the fight (4 casts), while you spent 9 finishers on Eviscerate. Melee was your biggest damage source there (20.4k). Watch the buff and spend your next combo points on Slice and Dice whenever it drops!'),
        ('Keep your neck out of the Blackhand melee!', "You took 50.1k melee in Fight 2, with Blackhand Iron Guards (8.4k) and Blackhand Elites (8.2k) at the top of the bill, and you died in Wipe #2. Wait for the tank to grab the pack, use Vanish when a mob sticks to you, and press Evasion if several pile on. Sorry doesn't pay repair bills!"),
    ],
})

# 5. Sgt Grape
P.append({
    "name": "Sgt Grape",
    "spec": "Enhancement Shaman (Partial: F1 + F2 Pulls 1–31)",
    "role": "DPS",
    "ilvl": "ilvl 61",
    "overall": "B+",
    "grades": {"output": ("B+", "-6.3%"), "surv": ("A+", "0 deaths"), "util": ("B", "1 kick · 1 disp"), "boss": ("A-", "Clean 3/3 kills")},
    "highlight": "205.9 DPS (-6.3% vs Enh median, presence-adj) · 0 deaths · Left after p31",
    "strip": [
        ("Output vs Median", ("B+", "205.9 (-6.3% vs 219.7)")),
        ("Survivability", ("A+", "0 deaths (29 pulls)")),
        ("Utility", ("B", "1 kick · 1 dispel · WF")),
        ("Boss Execution", ("A-", "590.3 Rend · 3/3 clean")),
    ],
    "opener": "“Sgt Grape, your last recorded contribution was pull 31, just before the Drakkisath repair-bill circus — smart goblin business! Over your actual window (F1 + F2 pulls 1–31) you put up <strong>205.9 DPS (-6.3% vs Enhancement median)</strong> with <strong>zero deaths</strong> and strong cleave.”",
    "pb": pb(
        [
            ("394.8 DPS", "133.8 DTPS · 0d"),
            ("364.3 DPS", "27.3 DTPS · 0d"),
            (f"{B}590.3 DPS{E}", "36.7 DTPS · 0d"),
            ("Absent", "—"),
            ("Absent", "—"),
            ("Absent", "—"),
            ("Absent", "—"),
        ],
        [
            "#3 DPS on Emberseer (14.2k)",
            "Clean 7.5k on 20s Solakar kill",
            "#3 DPS on Rend (21.0k)",
            "Departed after pull 31",
            "Absent",
            "Absent",
            "Absent",
        ],
    ),
    "well": [
        ("Strong presence-adjusted Enhancement output (-6.3%):", "205.9 combined DPS over F1 + F2 pulls 1–31 (200.9 / -8.5% F2-only) vs 219.66 median, blending 69 Earth Shocks (51.1k), 37 Fire Novas (30.6k), 26 Magma Totems (30.6k), and 27.5k Windfury Weapon."),
        ("Zero deaths and 3-for-3 clean boss kills:", "Zero repair bills across 29 contributing pulls + Emberseer, capped by 590.3 DPS (#3) on Warchief Rend Blackhand."),
        ("Contributed group utility:", "Logged 1 interrupt, 1 dispel, Windfury Totem support for the melee stack, and a 2.3k emergency Healing Wave (0% OH)."),
    ],
    "fixes": [
        ('Save your Earth Shocks for enemy casters!', "You cast Earth Shock 69 times and got exactly 1 interrupt (Frostbolt, 3.23% of its casts). When an enemy caster starts a spell such as Lightning Bolt or Frostbolt, use Earth Shock to interrupt it; on other targets, keep using Earth Shock for damage. Even the Goblin Bank doesn't fire every bullet at the floor!"),
        ('Your opening shifts were shorter than your lunch break!', 'On the first Fight 2 pull you were active for only 30.86% of the pull and did 122.5 DPS, and during pull 15 (Rookery Whelps, 17 seconds) you recorded no damage or healing while five teammates dealt damage. On Warchief Rend you were active for 89.58% and did 590.3 DPS. Join each pack as soon as the tank has it and keep swinging like you did on Rend!'),
    ],
})

# 6. Sylvie Stormrider
P.append({
    "name": "Sylvie Stormrider",
    "spec": "Restoration Druid",
    "role": "HEALER",
    "ilvl": "ilvl 61",
    "overall": "B",
    "grades": {"output": ("B", "-10.1% HPS"), "surv": ("C+", "2 wipe deaths"), "util": ("B-", "2 disp · 59 skins!"), "boss": ("A", "578.5 Drakk MVP")},
    "highlight": "165.8 HPS (-10.1%) · Drakkisath heal MVP (578.5 HPS) · 59 Skinning casts!",
    "strip": [
        ("Output vs Median", ("B", "165.8 (-10.1% vs 184.5)")),
        ("Efficiency", ("C+", "45.2% F2 OH · 26.8% F3")),
        ("Survivability", ("C+", "2 wipe deaths")),
        ("Utility", ("B-", "2 dispels · 84% Thorns")),
        ("Boss Execution", ("A", "578.5 HPS Drakk kill!")),
    ],
    "opener": "“Sylvie Stormrider, you carried the Drakkisath kill with a massive <strong>578.5 HPS (61.0k, 26.8% overheal)</strong> — and then my interns found <strong>59 Skinning casts</strong> in your Fight 2 ledger! That's your third most-cast spell, ahead of Healing Touch (18) and Wild Growth (13). Are we raiding UBRS or opening a Booty Bay tannery?!”",
    "pb": pb(
        [
            ("454.3 HPS", "114.3 DTPS · 0d"),
            ("83.7 HPS", "27.1 DTPS · 0d"),
            ("178.4 HPS", "32.2 DTPS · 0d"),
            ("381.8 HPS", "0.0 DTPS · 0d"),
            ("164.2 HPS", "191.9 DTPS · 1d"),
            ("224.5 HPS", "115.8 DTPS · 1d"),
            (f"{B}578.5 HPS{E}", "19.5 DTPS · 0d"),
        ],
        [
            "16.4k healing, 0 deaths",
            "Light damage 20s kill",
            "#1 healer on Rend (6.3k)",
            "22.9k healing, 0 DT!",
            "First to die on Wipe #1 (36:48 Guard melee)",
            "Died 41:57 to Blackhand Elite",
            "Healer MVP: 61.0k healing, 26.8% OH, 0 deaths!",
        ],
    ),
    "well": [
        ("Healer MVP on the General Drakkisath kill (578.5 HPS):", "Pumped 60,980 effective healing with a crisp 26.81% overheal while keeping the entire raid alive for the entire 1:45 kill."),
        ("Within 10.1% of the Resto Druid median:", "165.8 combined HPS vs 184.47 median (162.3 / -12.0% F2+F3k) while splitting heals with a Holy Priest; Thorns up for 84.31% of Fight 2 and 2 dispels."),
        ("Zero deaths on all five boss kills:", "Clean 381.8 HPS (0 DT!) on The Beast and 454.3 HPS on Emberseer."),
    ],
    "fixes": [
        ('Water the wounded, not the whole bloody garden!', 'In Fight 2, Rejuvenation was 40.77% overheal (242 casts) and Regrowth 41.84% (105 casts); Healing Touch was only 5.85% (18 casts). Put Rejuvenation and Regrowth on targets who are actually hurt, and use Healing Touch for one person who needs a direct heal!'),
        ("A dead Druid doesn't collect tips!", 'You were the first to die in Wipe #1, cut down by Guard melee at 36:48. In Fight 2 you took 19.6k melee, including 6.5k from Chromatic Elite Guards. Stand farther from the pack, and when a Guard comes for you, call Aludra Vashai to taunt it back!'),
        ('Close the tannery until the General is dead!', '59 Skinning casts in Fight 2 — more than Healing Touch, Wild Growth, and Thorns combined! After a pull, regroup with the raid and move to the next one; save the leather business for after Drakkisath hits the floor.'),
    ],
})

# 7. Los Pants
P.append({
    "name": "Los Pants",
    "spec": "Holy Priest",
    "role": "HEALER",
    "ilvl": "ilvl 59",
    "overall": "C+",
    "grades": {"output": ("C", "-30.8% HPS"), "surv": ("C+", "2 wipe deaths"), "util": ("—", "<strong style='color:#334155;font-size:6pt'>Ungraded</strong>"), "boss": ("A-", "621 Ember · 414 Drakk")},
    "highlight": "127.6 HPS (-30.8%) · Strong on bosses (621/401/414) · 51.7% Renew OH",
    "strip": [
        ("Output vs Median", ("C", "127.6 (-30.8% vs 184.4)")),
        ("Efficiency", ("C+", "41.5% F2 OH · 32.3% F3")),
        ("Survivability", ("C+", "2 wipe deaths")),
        ("Utility (Dispels)", ("—", "<strong style='color:#334155;font-size:6.5pt'>Ungraded</strong>")),
        ("Boss Execution", ("A-", "Top healer Ember &amp; Beast")),
    ],
    "opener": "“Los Pants, you heal like a goblin tycoon on boss kills — <strong>621.1 HPS</strong> on Emberseer, <strong>400.8</strong> on The Beast, <strong>413.6</strong> on Drakkisath — but your trash healing lagged the boss kills! <strong>-30.8% vs Holy Priest median</strong>, <strong>51.66% Renew overheal</strong>, and 8 Rookery Egg pickups won't pass my audit!”",
    "pb": pb(
        [
            (f"{B}621.1 HPS{E}", "120.5 DTPS · 0d"),
            ("190.7 HPS", "0.0 DTPS · 0d"),
            ("154.1 HPS", "0.0 DTPS · 0d"),
            ("400.8 HPS", "22.6 DTPS · 0d"),
            ("200.1 HPS", "218.4 DTPS · 0d*"),
            ("145.4 HPS", "95.3 DTPS · 1d"),
            ("413.6 HPS", "25.5 DTPS · 0d"),
        ],
        [
            "#1 healer on Emberseer (22.4k)",
            "#1 healer on Solakar (3.9k)",
            "5.5k healing, 0 DT",
            "#1 healer on The Beast (24.0k)",
            "Died 37:16 after Wipe #1 pull ended",
            "Died 41:58 during Wipe #2",
            "43.6k healing, 32.3% OH, 0 deaths",
        ],
    ),
    "well": [
        ("Clutch healing on every real boss kill:", "Topped healing on Emberseer (621.1 HPS), Solakar (190.7), and The Beast (400.8), and delivered 413.6 HPS (43.6k, 32.29% OH) on the Drakkisath kill."),
        ("Smart Prayer of Mending &amp; Flash Heal efficiency:", "Prayer of Mending led your F2 healing (129.5k, 40.39%, 87 casts) and Flash Heal had a razor-sharp 2.40% overheal (35.0k across 29 casts)."),
        ("Zero deaths on all five boss kills:", "Only died during the two Drakkisath wipe sequences."),
    ],
    "fixes": [
        ("Renew isn't free confetti!", '173 Renew casts at 51.66% overheal in Fight 2, while Flash Heal had just 2.40% overheal across 29 casts. Put Renew on players taking steady damage, and use Flash Heal when someone needs healing right now!'),
        ('Show your lantern on the Chromatic pulls!', 'You recorded no healing during pulls 21 and 25 (Chromatic Dragonspawn), while Sylvie Stormrider healed 4.8k and 9.5k there. Both pulls happened while you were alive. Throw a Prayer of Mending or a shield on the tank as the pack is pulled!'),
        ('Shield the tank before the big packs hit!', "Power Word: Shield was one of your cleaner heals in Fight 2 (30 casts, 22.17% overheal), far below Renew's 51.66%. Put a shield on the tank at the start of every big pull — in Forever, shielding a Warrior tank doesn't cost that Warrior Rage!"),
    ],
})

# 8. Pill Papa
P.append({
    "name": "Pill Papa",
    "spec": "Shadow Priest (Late Arrival: F2 Pulls 47–50 + F3 Kill)",
    "role": "DPS",
    "ilvl": "ilvl 62",
    "overall": "B-",
    "grades": {"output": ("C-", "-53.5%* (wipes)"), "surv": ("C+", "2 wipe deaths"), "util": ("A-", "32.6k emerg heal"), "boss": ("A", "363.0 Drakk (#3)")},
    "highlight": "Arrived at Drakk Wipe #1 · #3 DPS on Drakk kill (363.0) + 32.6k wipe heals",
    "strip": [
        ("Output (Wipe-Skewed)", ("C-", "102.8 (-53.5% vs 221.1)*")),
        ("Drakk Kill Output", ("A", "363.0 DPS (#3 in raid!)")),
        ("Survivability", ("C+", "2 wipe deaths · 0 kill")),
        ("Utility / Off-Heal", ("A-", "32.6k F2 heals + 6.4k VE")),
    ],
    "opener": "“Pill Papa, you walked into UBRS at pull 47 just in time to eat two Drakkisath wipes — so your presence-adjusted <strong>102.8 DPS (-53.5%)</strong> is mostly corpse-run time! When the real pull happened, you blasted <strong>363.0 DPS (#3 in the raid)</strong> plus <strong>6.4k Vampiric Embrace</strong> healing. Just stop blowing yourself up with Shadow Word: Death!”",
    "pb": pb(
        [
            ("Absent", "—"),
            ("Absent", "—"),
            ("Absent", "—"),
            ("Absent", "—"),
            ("159.9 DPS", "190.8 DTPS · 1d"),
            ("72.2 DPS", "99.7 DTPS · 1d"),
            (f"{B}363.0 DPS{E}", "34.9 DTPS · 0d"),
        ],
        [
            "Arrived at pull 47",
            "Absent",
            "Absent",
            "Absent",
            "#3 DPS on Wipe #1 + 67.6 HPS; died 36:56",
            "Died 42:03 to Rage Talon Dragon Guard",
            "#3 DPS on Drakk kill (38.3k) + 61.0 HPS VE; 100% DT was SW:D!",
        ],
    ),
    "well": [
        ("#3 DPS on the General Drakkisath kill (363.0 DPS):", "Pumped 38.3k damage (19 Mind Flays, 9 Mind Blasts at 33.3% crit, 7 SW:P (87.9% of the kill), 4 SW:D, 2 Devouring Plagues) plus 6,427 Vampiric Embrace + DP healing — zero boss damage taken!"),
        ("Stepped up with 32.6k emergency healing during F2 wipes:", "During the pull 47–50 wipe sequence you cast 12 Renews (14.7k, 27.5% OH) and 6 Greater Heals (12.2k, 14.0% OH)."),
        ("Reliable final-boss damage:", "85.96% active on the Drakkisath kill, with Mind Flay (14.4k) and Shadow Word: Pain (10.1k, 87.89% of the kill) doing most of the work."),
    ],
    "fixes": [
        ('Quit paying for Shadow Word: Death with your own blood!', "All 3,678 damage you took on the Drakkisath kill came from your own Shadow Word: Death (4 casts), plus another 3.3k in Fight 2. It hurts you when the target survives. Save it for a target that's about to die, and never cast it when your own health is low!"),
        ('Shut the egg cart and stick with the raid!', 'You cast Collect Rookery Egg 8 times during your short Fight 2 window. Save the egg business for after the General. You died on both Drakkisath wipes, first to a Rage Talon Fire Tongue and then to a Rage Talon Dragon Guard. Stay close to the tanks when the raid pulls, and call for help as soon as trash turns on you!'),
    ],
})

# 9. Glutenfree Buns
P.append({
    "name": "Glutenfree Buns",
    "spec": "Frost Mage (Partial: F2 Pulls 21–49 + F3 Kill)",
    "role": "DPS",
    "ilvl": "ilvl 50",
    "overall": "C",
    "grades": {"output": ("C-", "-37.0% @ ilvl 50"), "surv": ("D+", "3 deaths (1 pre-pull)"), "util": ("D+", "0 CS · 1 CoC · 2 FN"), "boss": ("C+", "Clean 230.1 Drakk")},
    "highlight": "126.1 DPS (-37.0% @ ilvl 50, lowest gear) · 3 deaths · 0 DT on Drakk kill",
    "strip": [
        ("Output vs Median", ("C-", "126.1 (-37.0% @ ilvl 50)")),
        ("Survivability", ("D+", "3 deaths (F3 0:00!)")),
        ("Utility &amp; Control", ("D+", "0 CS · 1 CoC · 2 FN")),
        ("Boss Execution", ("C+", "230.1 Drakk · 0 DT")),
    ],
    "opener": "“Glutenfree Buns, I'll give you a goblin discount for showing up in <strong>ilvl 50</strong> gear — 10 ilvls below the raid — and playing a spotless <strong>0-damage-taken</strong> Drakkisath kill (230.1 DPS). Still, <strong>-37.0% vs Frost median</strong>, <strong>3 deaths</strong> (including dying at 0:00 of Fight 3 to a Scarshield Raider!), and only <strong>1 Cone of Cold</strong> all run costs you!”",
    "pb": pb(
        [
            ("Absent", "—"),
            ("Absent", "—"),
            ("142.3 DPS", "0.0 DTPS · 0d"),
            ("213.3 DPS", "0.0 DTPS · 0d"),
            ("93.8 DPS", "220.3 DTPS · 1d"),
            ("39.2 DPS", "92.6 DTPS · 1d"),
            (f"{B}230.1 DPS{E}", "0.0 DTPS · 0d*"),
        ],
        [
            "Arrived at pull 21",
            "Absent",
            "5.1k dmg (lowest DPS on Rend), 0 DT",
            "12.8k dmg, 0 DT",
            "Died 36:58 to Blackhand Iron Guard",
            "First to die on Wipe #2 (41:41 Drakk Melee)",
            "24.3k (26 Frostbolts, 31.8% crit), 0 DT (*died 0:00 pre-pull)",
        ],
    ),
    "well": [
        ("Spotless survival on all three boss kills present:", "Zero damage taken on Rend, The Beast, AND General Drakkisath (Ice Barrier up for 86.05% of the Drakkisath kill, 26 Frostbolts at 31.8% crit for 230.1 DPS)."),
        ("Blizzard cleared the trash packs:", "Even in ilvl 50 gear, the lowest in the raid, you dropped 33 Blizzards (107.4k, 51.4% of F2 dmg) on trash packs."),
        ("Out-damaged the better-dressed Warlock:", "126.1 DPS overall, ahead of ilvl 61 Dracula Heisman at 114.0 DPS, while wearing ilvl 50 gear."),
    ],
    "fixes": [
        ("Frostbolt doesn't cast itself, friend!", 'You were active for only 40.11% of Rend, where you did 142.3 DPS and trailed tank Aludra Vashai (212.5), and 63.23% of the Drakkisath kill. Start casting as soon as the tank engages, and keep Frostbolts going until the boss drops!'),
        ('Three deaths buys you the whole funeral!', 'You died 3 times, more than anyone else in the raid — first on Wipe #2, to Drakkisath melee, and again at the start of Fight 3 to a Scarshield Raider before the kill. Blink away the moment an enemy targets you, and stay with the group between pulls and on the way back after a wipe!'),
        ("Counterspell doesn't work from inside the spellbook!", 'Zero Counterspell casts in Fight 2 or on the Drakkisath kill. There were plenty of enemy casts to stop, including Frostbolt, Lightning Bolt, and Shadow Bolt. Use Counterspell on those casters and earn your keep!'),
    ],
})

# 10. Dracula Heisman
P.append({
    "name": "Dracula Heisman",
    "spec": "Destruction Warlock",
    "role": "DPS",
    "ilvl": "ilvl 61",
    "overall": "C-",
    "grades": {"output": ("D+", "-41.6%"), "surv": ("C+", "2 wipe deaths"), "util": ("B+", "47 CoE (67% F3)"), "boss": ("C", "95 Ember · 254 Drakk")},
    "highlight": "114.0 DPS (-41.6% @ ilvl 61) · 110 Life Taps (#1 cast) · Good CoE (66.9% F3)",
    "strip": [
        ("Output vs Median", ("D+", "114.0 (-41.6% vs 195.2)")),
        ("Survivability", ("C+", "2 wipe deaths · 0 DT F3")),
        ("Utility (Curses)", ("B+", "47 CoE · 66.9% of Drakk kill")),
        ("Boss Execution", ("C", "95 Ember · 254 Drakk")),
    ],
    "opener": "“Dracula Heisman, you're wearing <strong>ilvl 61</strong> gear and putting up <strong>114.0 DPS (-41.6% vs Destruction Warlock median)</strong> — behind an ilvl 50 Mage! Your #1 cast in Fight 2 was <strong>Life Tap (110 casts)</strong> while Immolate was up for <strong>48.30%</strong> of the Drakkisath kill. Thank the Trade Princes you kept Curse of the Elements up!”",
    "pb": pb(
        [
            (f"{W}95.3 DPS{E}", "51.1 DTPS · 0d"),
            ("323.1 DPS", "0.0 DTPS · 0d"),
            (f"{B}334.0 DPS{E}", "0.0 DTPS · 0d"),
            ("259.1 DPS", "135.4 DTPS · 0d"),
            ("185.7 DPS", "214.3 DTPS · 1d"),
            (f"{W}2.8 DPS{E}", "110.8 DTPS · 1d"),
            ("253.9 DPS", "0.0 DTPS · 0d"),
        ],
        [
            "Ball Dropper: only 3.4k total on Emberseer",
            "6.6k on 20s Solakar, 0 DT",
            "11.9k on Rend, 0 DT",
            "15.5k; ate 8.1k DT (highest caster DT)",
            "#1 DPS on Wipe #1 (6.3k); died 36:49 Conflag",
            "162 total dmg in 57s; died last 42:18",
            "26.8k dmg, 0 DT, 66.9% CoE uptime",
        ],
    ),
    "well": [
        ("Reliable Curse of the Elements uptime:", "47 CoE casts in F2 and 66.89% of the Drakkisath kill (plus 35.73% Bane of Havoc) — real raid support."),
        ("Clean positioning on 4 of 5 boss kills:", "Zero damage taken on Solakar, Rend, and General Drakkisath, and led Wipe #1 damage (185.7 DPS) before Conflagration hit."),
        ("Strong Rain of Fire trash cleave:", "144.5k from Rain of Fire (45.82% of F2 damage) helped clear big dragonspawn packs."),
    ],
    "fixes": [
        ('Watch whether your Immolate actually lands!', 'On the Drakkisath kill, Immolate was up for 48.30% of the fight. You cast it 8 times and 37.50% of those casts missed. Check the target after each Immolate and reapply it when it misses or falls off — fire is a product, not a suggestion!'),
        ('Put the curse back on before the casters notice!', 'Curse of the Elements covers all magic schools in Forever, yet it was up for only 66.89% of the Drakkisath kill. Refresh Curse of the Elements whenever it drops, so every caster in the raid gets what they paid for!'),
        ("162 damage in a whole wipe? That's a rounding error!", "On Wipe #2 you did 162 damage in 57 seconds (2.8 DPS) and were active for only 3.52% of the pull, even though you died last. When the raid pulls, start casting right away and keep casting Incinerate or Rain of Fire until you're dead or the fight is over!"),
    ],
})

# 11. Turkelton Turk
P.append({
    "name": "Turkelton Turk",
    "spec": "Retribution Paladin",
    "role": "DPS",
    "ilvl": "ilvl 57",
    "overall": "D+",
    "grades": {"output": ("D", "-55.4%"), "surv": ("C", "2 deaths (p45!)"), "util": ("C", "98% BoW · 0 healing"), "boss": ("C", "501 Rend · 0 dmg W1")},
    "highlight": "99.1 DPS (-55.4% vs Ret median) · Only 26 Consecrations · 11 Skins",
    "strip": [
        ("Output vs Median", ("D", "99.1 (-55.4% vs 222.5)")),
        ("Survivability", ("C", "2 deaths (p45 + W2)")),
        ("Utility", ("C", "98% BoW · 0 healing")),
        ("Boss Execution", ("C", "500.5 Rend · 0 dmg W1")),
    ],
    "opener": "“Turkelton Turk, <strong>99.1 DPS (-55.4% below the Retribution Paladin median)</strong> is the lowest full-run DPS in the entire spire — and you're playing the same spec as Sirena Celese, who nearly doubled you! Only <strong>26 Consecrations</strong> against Sirena Celese's <strong>99</strong>, <strong>0 healing</strong>, and <strong>11 Skinning casts</strong>? And 5.9k of your damage taken on the Drakkisath kill was Flamestrike!”",
    "pb": pb(
        [
            ("Absent", "—"),
            (f"{W}175.2 DPS{E}", "26.8 DTPS · 0d"),
            (f"{B}500.5 DPS{E}", "0.0 DTPS · 0d"),
            ("258.1 DPS", "28.7 DTPS · 0d"),
            (f"{W}0.0 DPS{E}", "0.0 DTPS · 0d"),
            ("93.0 DPS", "132.6 DTPS · 1d"),
            ("290.4 DPS", "82.8 DTPS · 0d"),
        ],
        [
            "Not present for F1 Emberseer",
            "Ball Dropper: 3.6k (less than half Sirena's 454.3)",
            "Best fight: #4 DPS on Rend (17.8k, 0 DT)",
            "15.5k — barely beat tank Aludra (247.3)",
            "0 damage on Wipe #1 after dying on p45 trash (34:51)",
            "5.3k; died 41:52 to Blackhand Elite",
            "#4 DPS on Drakk kill (30.6k), ate 5.9k Flamestrike!",
        ],
    ),
    "well": [
        ("Showed real burst on Warchief Rend (500.5 DPS, 0 DT):", "Finished #4 DPS on Rend (17.8k) and #4 on the General Drakkisath kill (290.4 DPS, 30.6k) — your best boss numbers of the run."),
        ("Reliable Blessing of Wisdom uptime:", "Blessing of Wisdom up for 98.40% of Fight 2 (16 casts) for the raid's casters and healers."),
    ],
    "fixes": [
        ('Consecration costs mana, not your whole soul!', "You cast Consecration 26 times in Fight 2; fellow Retribution Paladin Sirena Celese cast it 99 times (37.1k damage for you, 111.1k for Sirena). Drop Consecration on every big pack — you're leaving gold on the floor of every room!"),
        ("Match Sirena's hammer work!", "Sirena Celese also beat you on Judgement (152 to your 105), Holy Strike (114 to 84), and Hammer of Wrath (39 to 7) in Fight 2. Press Judgement and Holy Strike whenever they're ready, and bring Hammer of Wrath in on low-health enemies!"),
        ("Don't die to trash right before the General!", "A Rage Talon Captain killed you on pull 45, just before the first Drakkisath wipe, where you did 0 damage. When trash knocks you low, use Divine Shield or call for a heal before your health hits zero. I don't give discounts on funerals!"),
    ],
})

if __name__ == "__main__":
    build(RUN)
