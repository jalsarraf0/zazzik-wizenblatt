#!/usr/bin/env python3
"""Zazzik Wizenblatt v2-standard roast — Stratholme Live, Mon Dec 28, 2026 (WCL Forever gz2drmtBJpGCLxh4).
Self-contained generator reusing zazzik_v2_engine CSS & renderers, with a 2-page boss synopsis layout
(Page 2: Boss Ledger + Bosses 1–6; Page 3: Bosses 7–12 + Methodology) so all 12 bosses including
Postmaster Malown and Jarien & Sothos fit cleanly on US Letter without overflow.
No Loot Goblin section, no potion penalties (5-man dungeon), Tank Index for Sirena Celese."""
import os
import subprocess
import sys

ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)
import zazzik_v2_engine as eng

OUT = os.environ.get("ZAZZIK_OUT", "/workspace/zazzik-v2/out")
B = "<span class='best'>"
W = "<span class='worst'>"
E = "</span>"
NO_MED = "No WCL Forever per-boss median"

STRAT_EXTRA_CSS = """
  .strat-boss-page .boss-card { padding: 4.5px 8px; }
  .strat-boss-page .boss-card-title { font-size: 7.9pt; }
  .strat-boss-page .boss-story { font-size: 6.45pt; line-height: 1.28; margin-bottom: 3px; }
  .strat-boss-page .boss-mvp, .strat-boss-page .boss-drop { font-size: 6.1pt; line-height: 1.24; padding: 3px 5.5px; }
  .strat-boss-page .boss-syn-grid { gap: 4.5px; margin-bottom: 5px; }
  .strat-boss-page table.score-table { font-size: 5.95pt; margin-bottom: 5px; }
  .strat-boss-page table.score-table tbody td { padding: 2px 3px; }
  .player-page table.pb { font-size: 6.2pt; }
  .player-page table.pb td { padding: 1.9px 3.5px; line-height: 1.16; }
  .player-page table.pb td.note { font-size: 5.8pt; }
  .player-page ul.well-list li, .player-page ol.fix-list li { font-size: 7.0pt; line-height: 1.25; margin-bottom: 2.5px; }
"""


def pb(vals, notes):
    labels = [
        "Skul (p11)",
        "Ezra Grimm (p14)",
        "Hearthsinger Forresten (p21)",
        "The Unforgiven (p25)",
        "Postmaster Malown (p32)",
        "Timmy the Cruel (p39*)",
        "Malor the Zealous (p46)",
        "Crimson Hammersmith (p52)",
        "Cannon Master Willey (p57)",
        "Archivist Galford (p67)",
        "Balnazzar (p68)",
        "Jarien &amp; Sothos (F6)",
    ]
    out = []
    for i, l in enumerate(labels):
        v, dt = vals[i]
        out.append((l, [v, dt], notes[i] if i < len(notes) else "", ""))
    return out


RUN = {
    "pdf_path": f"{OUT}/stratholme-2026-12-28-zazzik-roast-v2.pdf",
    "html_path": f"{OUT}/html/stratholme-2026-12-28-zazzik-roast-v2.html",
    "doc_title": "Zazzik Wizenblatt Audit v2 — Stratholme Live (Dec 28, 2026)",
    "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE AUDIT · WOW FOREVER 1.60.1 · REPORT V2",
    "title": "Zazzik Wizenblatt's Stratholme Live Audit",
    "subtitle": "Mon, Dec 28, 2026 · 10:42–11:41 PM CT · Stratholme Live (5-Man, F4 + F6) · Warcraft Logs Forever gz2drmtBJpGCLxh4 · Tonight's Run Only",
    "short_name": "Stratholme Live, Dec 28, 2026",
    "player_eyebrow": "STRATHOLME LIVE 5-MAN · DEC 28, 2026",
    "foot": "Zazzik Wizenblatt Performance Audit v2 · WoW Forever 1.60.1 · Stratholme Live (Dec 28, 2026) · Report gz2drmtBJpGCLxh4",
    "cards": [
        ("accent-navy", "Run Time vs Median", "55:49 (F4)", "+23:30 vs 32:19 WCL median (+1:16 F6 Jarien/Sothos)"),
        ("accent-green", "Bosses Killed", "12 / 12", "Incl. Postmaster Malown &amp; Jarien/Sothos · 0 wipes*"),
        ("accent-green", "Deaths", "0 Deaths", "Spotless survival across 68 pulls + Fight 6!"),
        ("accent-amber", "Consumables", "Not Graded", "5-man dungeon · no potion penalties"),
    ],
    "cover_roast": (
        "“Zero deaths across twelve Stratholme bosses — including Postmaster Malown and Jarien &amp; Sothos! My goblin interns had to double-check the ledger, because nobody owes a single copper in repair bills. "
        "Now here's the bad news: <strong>55:49</strong> for Fight 4 is <strong>+23:30 slower</strong> than the <strong>32:19</strong> Warcraft Logs Stratholme median (74,323 parses)! Time is money, friends. "
        "<strong>Sorry Apslar</strong> led the party (-4.1% vs Combat median, <strong>39 interrupts</strong> — 100% of the party's kicks!) despite casting <strong>Pick Pocket 43 times</strong> against <strong>35 Slice and Dice casts</strong>! "
        "<strong>Pill Papa</strong> (<strong>70 dispels</strong>) and <strong>Sylvie Stormrider</strong> (<strong>38 dispels</strong>) scrubbed the whole city clean, <strong>Sirena Celese</strong> tanked cleanly at <strong>Tank Index 82/100 (B+)</strong>, and <strong>Turkelton Turk</strong> did no damage on the 15-second Hearthsinger Forresten kill!”"
    ),
    "table_title": "Overall Roster Scorecard — Stratholme Live (F–S+ Scale · Zazzik Tank Index for Tank · Fight 4 Primary)",
    "columns": [
        ("output", "Output vs<br>Median"),
        ("ti", "Tank<br>Index"),
        ("surv", "Surviva-<br>bility"),
        ("util", "Utility &amp;<br>Dispels"),
        ("boss", "Boss<br>Exec."),
    ],
    "swap_note": (
        "<strong>Run Scope &amp; Data Notes:</strong> Fight 4 (55:49, 68 pulls, avg ilvl 59.0) covers 11 bosses including Postmaster Malown (p32, unflagged by WCL, verified dead). "
        "Fight 6 (1:16, 11:39–11:41 PM CT) covers the post-Balnazzar Jarien &amp; Sothos kill (verified dead, 0 deaths). "
        "Pull 37 on Timmy the Cruel was a 4.6-second non-kill at 98.02% HP with 0 deaths (killed cleanly 33s later on p39) and is not treated as a real wipe. "
        "WCL's Fight 4 whole-run total mitigation of 112.78% is anomalous and excluded from this audit (individual player mitigation tables are normal)."
    ),
    "benchmark_note": (
        "<strong>Benchmark:</strong> Warcraft Logs Forever 2-week 50th-percentile whole-dungeon medians (Stratholme boss=10329, Dec 14–28, all ilvls; group avg ilvl 59.0). "
        "Primary % vs median compares Fight 4 whole-run DPS/HPS against each spec's Stratholme median (adding Fight 6 shifts rates by only +0.1 to +5.4). "
        "Individual boss kill-time medians are not published by WCL Forever (HTTP 404); whole-run speed is compared to the 32:19 Warcraft Logs Stratholme median (74,323 parses; median 0 deaths, 1,037 DPS, 221 HPS). That site median is not treated as a single-wing benchmark."
    ),
    "boss_note": (
        "<strong>Kill-Time Note:</strong> Warcraft Logs Forever does not publish per-boss median kill times for dungeon bosses (all boss IDs return HTTP 404). "
        "Whole-run speed (55:49 for F4) is benchmarked against the Warcraft Logs Stratholme 2-week 50th-percentile median of 32:19 (74,323 parses), not a single-wing benchmark. "
        "Postmaster Malown (F4 p32) and Jarien &amp; Sothos (F6) were verified dead via enemy death records.<br><strong>Methodology:</strong> Per-boss rates cover only that pull. Whole-run uptimes include time between pulls, and slower runs lower everyone's whole-run rates."
    ),
    "cons_title": "Dungeon Consumable Policy (No Potion Penalties)",
    "cons_text": (
        "Per standing Zazzik rules, <strong>5-man dungeons are never graded on potions or consumables</strong>. "
        "Potions are expensive; consumable grading (90% buff consumables / 10% potions) applies strictly to actual raids."
    ),
    "pb_cols": ["DPS / HPS", "DTPS / Deaths"],
    "pb_note": '',
    "bosses": [
        {
            "boss": "1. Skul (F4 Pull 11)",
            "result": "KILL (0d)",
            "dur": "0:21",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (202.3 DTPS)",
            "story": "Fast 21-second opener. All three DPS blasted 658–749 DPS while Sirena held Skul at 466.2 DPS and Pill Papa cruised at 205.5 HPS.",
            "mvp": "<strong>Sorry Apslar</strong> (748.5 DPS) — blistering opener with Turkelton (676.6) right behind.",
            "dropper": "<strong>Nobody dropped the ball</strong> — cleanest opener on the ledger; Pill Papa took minor 57.1 DTPS.",
        },
        {
            "boss": "2. Ezra Grimm (F4 Pull 14)",
            "result": "KILL (0d)",
            "dur": "0:56",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (293.8 DTPS)",
            "story": "Heaviest healing fight of Fight 4 (532.6 HPS from Pill Papa) as Sirena soaked 293.8 DTPS and Sorry took 155.3 DTPS cleave. Zero deaths.",
            "mvp": "<strong>Pill Papa</strong> (532.6 HPS) &amp; <strong>Sylvie Stormrider</strong> (528.9 DPS) — carried both ends of the toughest F4 pull.",
            "dropper": "<strong>Sorry Apslar</strong> (155.3 DTPS) — soaked heavy melee cleave despite #2 DPS (502.2).",
        },
        {
            "boss": "3. Hearthsinger Forresten (F4 Pull 21)",
            "result": "KILL (0d)",
            "dur": "0:15",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (70.3 DTPS)",
            "story": "15-second kill in which Sylvie, Sorry, and Sirena recorded the damage, with zero healing needed. Turkelton Turk is listed on the pull and did no damage.",
            "mvp": "<strong>Sylvie Stormrider</strong> (219.2 DPS) &amp; <strong>Sorry Apslar</strong> (216.4 DPS) — quick 3-person burn.",
            "dropper": "<strong>Turkelton Turk</strong> (0.0 DPS, 0 dmg) — did no damage on this 15-second boss kill.",
        },
        {
            "boss": "4. The Unforgiven (F4 Pull 25)",
            "result": "KILL (0d)",
            "dur": "0:34",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (260.4 DTPS)",
            "story": "34-second kill with Sirena's Consecration + Holy Shield + Ret Aura/Thorns cleave topping the entire party's damage meter!",
            "mvp": "<strong>Sirena Celese</strong> (484.5 DPS!) — tank out-damaged all three DPS while soaking 260.4 DTPS.",
            "dropper": "<strong>Turkelton Turk</strong> (277.4 DPS) — trailed the Protection tank by over 207 DPS.",
        },
        {
            "boss": "5. Postmaster Malown (F4 Pull 32 — Extra Boss)",
            "result": "KILL (0d)",
            "dur": "0:52",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (292.5 DTPS, 15.4k)",
            "story": "Unflagged by WCL but verified dead at 22:47 (28.7k boss DT over 49.4s). Sirena soaked 15.4k while dealing 339.9 DPS; Pill Papa healed 15.1k (285.8 HPS).",
            "mvp": "<strong>Sorry Apslar</strong> (381.6 DPS, 0 DT) &amp; <strong>Sirena Celese</strong> (339.9 DPS, 292.5 DTPS).",
            "dropper": "<strong>Sylvie Stormrider</strong> (135.7 DPS, 7.2k) — trailed tank Sirena by more than 200 DPS.",
        },
        {
            "boss": "6. Timmy the Cruel (F4 Pull 39 Kill; p37 4.6s Reset)",
            "result": "KILL (0d)",
            "dur": "0:17",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (226.0 DTPS)",
            "story": "After a brief 4.6-second non-kill on p37 (98.02% HP, 0 deaths — not a real wipe), the party deleted Timmy in 17 seconds flat with zero DPS damage taken.",
            "mvp": "<strong>Sorry Apslar</strong> (648.5 DPS, 0 DT) — shredded Timmy in 17 seconds.",
            "dropper": "<strong>Turkelton Turk</strong> (305.1 DPS) — finished behind tank Sirena (316.0 DPS) on a pure melee burn.",
        },
        {
            "boss": "7. Malor the Zealous (F4 Pull 46)",
            "result": "KILL (0d)",
            "dur": "0:20",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (93.4 DTPS)",
            "story": "Textbook 20-second kill; zero damage taken by any DPS or healer, Pill Papa barely had to lift a finger (82.4 HPS).",
            "mvp": "<strong>Sorry Apslar</strong> (503.8 DPS, 0 DT) — led the party by 142+ DPS.",
            "dropper": "<strong>Clean kill</strong> — lowest DPS was Sylvie at a respectable 354.0 DPS.",
        },
        {
            "boss": "8. Crimson Hammersmith (F4 Pull 52)",
            "result": "KILL (0d)",
            "dur": "0:31",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (301.3 DTPS)",
            "story": "31-second kill with Sirena soaking the highest tank DTPS of the run (301.3 DTPS) and Pill Papa answering at 299.2 HPS.",
            "mvp": "<strong>Sylvie Stormrider</strong> (428.1 DPS) &amp; <strong>Pill Papa</strong> (299.2 HPS, 0 DT).",
            "dropper": "<strong>Turkelton Turk</strong> (165.8 DPS) — trailed tank Sirena (250.2 DPS) by 84 DPS.",
        },
        {
            "boss": "9. Cannon Master Willey (F4 Pull 57)",
            "result": "KILL (0d)",
            "dur": "0:34",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (161.1 DTPS)",
            "story": "Clean 34-second kill; Pill Papa soaked 87.4 DTPS from riflemen/adds while keeping everyone full (200.4 HPS).",
            "mvp": "<strong>Sorry Apslar</strong> (518.8 DPS, 5.6 DTPS) — dominated the burn.",
            "dropper": "<strong>Sylvie Stormrider</strong> (312.6 DPS) — quietest DPS on the fight, though still clean.",
        },
        {
            "boss": "10. Archivist Galford (F4 Pull 67)",
            "result": "KILL (0d)",
            "dur": "0:19",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (204.1 DTPS)",
            "story": "19-second execution — zero damage taken by any DPS or healer while Sorry Apslar hit his highest boss burst of the night.",
            "mvp": "<strong>Sorry Apslar</strong> (823.1 DPS!) — nearly doubled #2 DPS Sylvie (413.1).",
            "dropper": "<strong>Turkelton Turk</strong> (250.3 DPS) — barely edged tank Sirena (225.9) on a 19-second burst.",
        },
        {
            "boss": "11. Balnazzar (F4 Pull 68 — End Boss)",
            "result": "KILL (0d)",
            "dur": "1:12",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (174.6 DTPS)",
            "story": "Controlled 1:12 end-boss kill (75.3k total dmg, 1,042.9 group DPS). Pill Papa pumped 255.9 HPS (18.5k, 24.78% OH) with zero deaths.",
            "mvp": "<strong>Sorry Apslar</strong> (338.5 DPS, 24.4k) &amp; <strong>Pill Papa</strong> (255.9 HPS, 24.8% OH).",
            "dropper": "<strong>Turkelton Turk</strong> (258.5 DPS, 60.8 DTPS) — lowest DPS and highest non-tank DTPS on the Balnazzar kill.",
        },
        {
            "boss": "12. Jarien &amp; Sothos (Fight 6 — Post-Balnazzar)",
            "result": "KILL (0d)",
            "dur": "1:16",
            "median": "N/A",
            "speed": NO_MED,
            "speed_kind": "na",
            "tanks": "Sirena Celese (241.0 DTPS, 18.4k)",
            "story": "Verified dual-boss kill after Balnazzar (Sothos dead at 0:36, 26.5k DT; Jarien dead at 1:16, 71.9k DT). Heavy healing fight (401.2 HPS from Pill Papa), zero deaths!",
            "mvp": "<strong>Sorry Apslar</strong> (464.8 DPS, 35.5k) &amp; <strong>Pill Papa</strong> (401.2 HPS, 30.6k).",
            "dropper": "<strong>Sylvie Stormrider</strong> (262.2 DPS) — trailed both melee (464.8 &amp; 321.1) on the finale, though pitched in 19.5 HPS off-healing.",
        },
    ],
    "players": [],
}

P = RUN["players"]

# 1. Sirena Celese
P.append({
    "name": "Sirena Celese",
    "spec": "Protection Paladin",
    "role": "TANK",
    "ilvl": "ilvl 60",
    "overall": "B+",
    "grades": {"output": ("—", ""), "surv": ("A", "0 deaths · 61.5% mit"), "util": ("B-", "29 HoJ · 1 dispel"), "boss": ("A", "12/12 · #1 Unforgiven")},
    "highlight": "Tank Index 82/100 (B+) · 0 deaths across 12 bosses · 185.9 DPS (-14.0%)",
    "tank_index": {
        "score": 82,
        "grade": "B+",
        "scope": "Solo Tank (12/12)",
        "pillars": [
            ("Threat &amp; Boss Control (30%)", "27/30", "0 threat-loss deaths in 68 pulls + F6; Righteous Fury 91.6%, Seal of Fury 71.5% (90 casts), 218 Judgements, 240 Holy Strikes, 178 Consecrations."),
            ("Mitigation &amp; Survivability (30%)", "25/30", "0 deaths, 61.51% individual mitigation (109.5 DTPS), Devotion Aura 99.2%, Shieldsworn 42.8%, Redoubt 35.4%, 18.2k Light's Fury self-heal. Holy Shield 149 casts."),
            ("Raid Protection &amp; Utility (20%)", "16/20", "29 Hammer of Justice stuns and spotless boss control across all 12 kills. She cast Cleanse twice and recorded 1 dispel (Cadaver Worms)."),
            ("Tempo &amp; Tank Output (20%)", "14/20", "185.9 DPS (-14.0% vs 216.11 Prot Pala median; 186.0 with F6), #1 DPS on The Unforgiven (484.5); 141.7 DPS on Balnazzar."),
        ],
    },
    "strip": [
        ("Tank Index", ("B+", "82/100 · Solo Tank")),
        ("Tank DPS vs Med", ("B-", "185.9 (-14.0% vs 216.1)")),
        ("Survivability", ("A", "0 deaths · 61.5% mit")),
        ("Utility", ("B-", "29 HoJ · 1 dispel")),
        ("Boss Execution", ("A", "12/12 · 484.5 Unforg.")),
    ],
    "opener": "“Sirena Celese, zero deaths across 68 Stratholme pulls plus Jarien &amp; Sothos earns a <strong>Tank Index of 82/100 (B+)</strong> — and out-DPSing the entire party on The Unforgiven (484.5 DPS) is pure goblin poetry! The 55:49 Fight 4 ran +23:30 over the 32:19 Warcraft Logs Stratholme median, and you cast Holy Shield 149 times!”",
    "pb": pb(
        [
            ("466.2 DPS", "202.3 DTPS · 0d"),
            ("300.7 DPS", "293.8 DTPS · 0d"),
            ("206.1 DPS", "70.3 DTPS · 0d"),
            (f"{B}484.5 DPS{E}", "260.4 DTPS · 0d"),
            ("339.9 DPS", "292.5 DTPS · 0d"),
            ("316.0 DPS", "226.0 DTPS · 0d"),
            ("229.0 DPS", "93.4 DTPS · 0d"),
            ("250.2 DPS", "301.3 DTPS · 0d"),
            ("263.5 DPS", "161.1 DTPS · 0d"),
            ("225.9 DPS", "204.1 DTPS · 0d"),
            ("141.7 DPS", "174.6 DTPS · 0d"),
            ("191.1 DPS", "241.0 DTPS · 0d"),
        ],
        [
            "Fast 21s opener",
            "Heavy tank damage, clean hold",
            "15s 3-man burn",
            "#1 DPS in the entire party!",
            "Postmaster Malown: #2 DPS, 15.4k DT",
            "Beat Ret Pala Turkelton (305.1)",
            "Zero DPS/healer damage taken",
            "Highest tank DTPS of run (301.3)",
            "Clean add/boss control",
            "Zero DPS/healer damage taken",
            "Controlled 1:12 Balnazzar kill",
            "Soaked 18.4k DT cleanly, 0 deaths",
        ],
    ),
    "well": [
        ("Spotless threat and survival (Tank Index 82/100, B+):", "Zero deaths and zero threat-loss deaths across 12 bosses and 68 pulls, backed by 61.51% individual mitigation, 99.19% Devotion Aura, 91.58% Righteous Fury, and 18.2k Light's Fury self-healing (4.25% OH)."),
        ("Strong Protection Paladin AoE engine:", "165.4k Consecration (178 casts), 75.7k Holy Shield, 56.9k Thorns, 47.7k Ret Aura, 240 Holy Strikes, and 218 Judgements — even topping party DPS on The Unforgiven (484.5 DPS)."),
        ("Active crowd control:", "29 Hammer of Justice casts helped control casters and runners throughout Live side."),
    ],
    "fixes": [
        ('Stratholme charges rent by the hour, you know!', "Fight 4 lasted 55:49, and about 22:14 of that was outside recorded pulls. As the tank, call the next pack as soon as Pill Papa has mana and the party is together. Time is money, and you're burning the Cartel's clock!"),
        ("Don't slow-dance through Balnazzar!", 'On Balnazzar you were active for 77.09% of the kill and did 141.7 DPS, your lowest of the night, while most other bosses had you above 89%. Stay in melee and keep Holy Strike, Judgement, and Consecration rolling through the final boss too!'),
    ],
})

# 2. Sorry Apslar
P.append({
    "name": "Sorry Apslar",
    "spec": "Combat Rogue",
    "role": "DPS",
    "ilvl": "ilvl 59",
    "overall": "A-",
    "grades": {"output": ("A-", "-4.1%"), "surv": ("A", "0 deaths"), "util": ("S+", "39 kicks (100%!)"), "boss": ("S", "#1 on 8/12 bosses")},
    "highlight": "265.2 DPS (-4.1%) · 39 interrupts (100%!) · 43 Pick Pockets · 35 Slice and Dice casts",
    "strip": [
        ("Output vs Median", ("A-", "265.2 (-4.1% vs 276.6)")),
        ("Survivability", ("A", "0 deaths · 22.4 DTPS")),
        ("Utility (Kicks)", ("S+", "39 kicks · 3 dispels")),
        ("Boss Execution", ("S", "#1 DPS on 8/12 kills")),
    ],
    "opener": "“Sorry Apslar, you're a goblin after my own heart — <strong>39 interrupts (100% of the party's kicks!)</strong>, #1 DPS on 8 of 12 bosses, and <strong>-4.1% of the Combat median</strong> in a 55:49 run. Wait a second… my interns just circled <strong>43 Pick Pocket casts</strong> versus <strong>35 Slice and Dice casts</strong>! The pockets of Stratholme got more attention than your own damage buff!”",
    "pb": pb(
        [
            ("748.5 DPS", "49.0 DTPS · 0d"),
            ("502.2 DPS", "155.3 DTPS · 0d"),
            ("216.4 DPS", "0.0 DTPS · 0d"),
            ("419.9 DPS", "26.7 DTPS · 0d"),
            ("381.6 DPS", "0.0 DTPS · 0d"),
            ("648.5 DPS", "0.0 DTPS · 0d"),
            ("503.8 DPS", "0.0 DTPS · 0d"),
            ("373.7 DPS", "0.0 DTPS · 0d"),
            ("518.8 DPS", "5.6 DTPS · 0d"),
            (f"{B}823.1 DPS{E}", "0.0 DTPS · 0d"),
            ("338.5 DPS", "40.1 DTPS · 0d"),
            ("464.8 DPS", "117.8 DTPS · 0d"),
        ],
        [
            "#1 DPS on Skul",
            "#2 DPS; ate 155.3 DTPS cleave",
            "#2 DPS on 15s Forresten",
            "#2 DPS on The Unforgiven",
            "#1 DPS on Postmaster Malown (0 DT)",
            "#1 DPS on Timmy (0 DT)",
            "#1 DPS on Malor (0 DT)",
            "#2 DPS on Hammersmith (0 DT)",
            "#1 DPS on Willey",
            "#1 DPS on Galford (823.1, 0 DT!)",
            "#1 DPS on Balnazzar (24.4k)",
            "#1 DPS on Jarien &amp; Sothos (35.5k)",
        ],
    ),
    "well": [
        ("Interrupt machine — 39 of 39 party interrupts:", "40 Kick casts resulting in 39 listed interrupts across every caster archetype in Stratholme Live, plus 27 Cheap Shots."),
        ("Closest to median in the entire party (-4.1% F4, -2.5% F4+F6):", "265.2 DPS vs 276.62 Combat Rogue median despite a +23:30 slower-than-median run, powered by 529 Sinister Strikes (38.9% crit), 172 Eviscerates (40.6% crit), 153 Shanks, and 89.5k Blade Flurry."),
        ("Dominated boss kills (#1 on 8 of 12):", "Topped Skul, Malown, Timmy, Malor, Willey, Galford (823.1!), Balnazzar, and Jarien &amp; Sothos with zero deaths and 0 DT on six bosses."),
    ],
    "fixes": [
        ('Finish those bosses with some Slice and Dice!', 'You spent 172 finishers on Eviscerate and only 35 on Slice and Dice, and you found time to Pick Pocket 43 people. Melee was 38.48% of your damage (341.9k). Spend combo points on Slice and Dice early in longer fights, like Balnazzar and Jarien &amp; Sothos, and refresh it whenever it drops!'),
        ('Use that Evasion you brought along!', 'You took 75.1k damage, the most of any non-tank, including 40.1k melee and 155.3 DTPS on Ezra Grimm — and you cast Evasion only 3 times. Pop Evasion when several mobs are hitting you, and land on your target after Sirena Celese has the pack!'),
    ],
})

# 3. Pill Papa
P.append({
    "name": "Pill Papa",
    "spec": "Holy Priest",
    "role": "HEALER",
    "ilvl": "ilvl 58",
    "overall": "B+",
    "grades": {"output": ("B-", "-20.7% HPS"), "surv": ("A", "0 deaths"), "util": ("S+", "70 dispels!"), "boss": ("A", "533 Ezra · 401 F6")},
    "highlight": "0 party deaths · 70 dispels (62% of party!) · Clean 29.8% OH · 159.4 HPS",
    "strip": [
        ("Output vs Median", ("B-", "159.4 (-20.7% vs 201.0)")),
        ("Efficiency", ("A-", "29.8% OH · 16.9% Pen.")),
        ("Survivability", ("A", "0 deaths · 12/12 clean")),
        ("Utility (Dispels)", ("S+", "70 dispels (51 DM/32 AD)")),
        ("Boss Execution", ("A", "532.6 Ezra · 401.2 F6")),
    ],
    "opener": "“Pill Papa, you kept five mercenaries alive for 57 minutes straight with <strong>zero deaths</strong>, a razor-clean <strong>29.75% overheal</strong>, and an absurd <strong>70 dispels</strong>! Your <strong>159.4 HPS (-20.7% vs Holy median)</strong> trailed the Holy median in a 55:49 Fight 4. Next time, stop making the Cartel rent this city by the hour!”",
    "pb": pb(
        [
            ("205.5 HPS", "57.1 DTPS · 0d"),
            (f"{B}532.6 HPS{E}", "52.5 DTPS · 0d"),
            ("0.0 HPS", "0.0 DTPS · 0d"),
            ("296.0 HPS", "11.6 DTPS · 0d"),
            ("285.8 HPS", "0.0 DTPS · 0d"),
            ("209.0 HPS", "0.0 DTPS · 0d"),
            ("82.4 HPS", "0.0 DTPS · 0d"),
            ("299.2 HPS", "0.0 DTPS · 0d"),
            ("200.4 HPS", "87.4 DTPS · 0d"),
            ("192.5 HPS", "0.0 DTPS · 0d"),
            ("255.9 HPS", "10.0 DTPS · 0d"),
            ("401.2 HPS", "29.0 DTPS · 0d"),
        ],
        [
            "Clean 21s opener",
            "Biggest F4 heal check (532.6 HPS!)",
            "Zero damage to heal on 15s kill",
            "Clean undead pack healing",
            "15.1k healing on Malown, 0 DT",
            "Clean 17s Timmy kill, 0 DT",
            "Light damage kill, 0 DT",
            "Kept Sirena up at 301.3 DTPS",
            "Soaked 87.4 DTPS riflemen, 0d",
            "Clean 19s kill, 0 DT",
            "18.5k healing, 24.8% OH",
            "30.6k healing + 3.4k dmg on F6!",
        ],
    ),
    "well": [
        ("Dispel MVP — 70 dispels across Fight 4:", "51 Dispel Magic casts and 32 Abolish Disease casts cleared 62% of the party's 113 dispels, neutralizing Scarlet Magic/Disease debuffs before they ever threatened a wipe."),
        ("Zero deaths and crisp healing efficiency (29.75% total OH):", "176 Penance casts (120.1k, 16.90% OH!), 30 Greater Heals (74.0k, 15.41% OH!), and 257 Renews (277.6k, 36.75% OH) — textbook WoW Forever Holy Priest triage."),
        ("Stepped up on every heavy healing check:", "532.6 HPS on Ezra Grimm, 299.2 on Crimson Hammersmith, 255.9 on Balnazzar (24.78% OH), and 401.2 HPS (30.6k) on Jarien &amp; Sothos."),
    ],
    "fixes": [
        ('Stop wrapping healthy goblins in bandages!', 'Your 257 Renews were 36.75% overheal, while Penance (16.90%) and Greater Heal (15.41%) wasted far less. Save Renew for targets taking damage over time, and reach for Penance or Greater Heal when someone needs a burst!'),
        ("Willey's riflemen turned you into target practice!", 'On Cannon Master Willey you took 87.4 DTPS from summoned riflemen shooting you. Call those adds out to Sirena Celese and move close to the tank so the pack stays together!'),
        ("Add some firepower when nobody's bleeding!", "You cast only 8 Holy Novas, but they dealt 13.0k damage — 58.0% of all your damage. On Archivist Galford, no DPS or healer took any damage, and you were active for 60.51% of that kill. When everyone's health is high, throw Holy Nova at the enemy instead of sightseeing!"),
    ],
})

# 4. Sylvie Stormrider
P.append({
    "name": "Sylvie Stormrider",
    "spec": "Balance Druid",
    "role": "DPS",
    "ilvl": "ilvl 61",
    "overall": "B-",
    "grades": {"output": ("C+", "-27.1%"), "surv": ("A", "0 deaths"), "util": ("A", "38 disp · 65 FF"), "boss": ("B+", "#1 on 3 bosses")},
    "highlight": "205.3 DPS (-27.1% @ ilvl 61) · 38 dispels (Remove Curse) · 55.7% Hurricane",
    "strip": [
        ("Output vs Median", ("C+", "205.3 (-27.1% vs 281.8)")),
        ("Survivability", ("A", "0 deaths · 15.6 DTPS")),
        ("Utility &amp; Dispels", ("A", "38 disp · 65 FF · Aura")),
        ("Boss Execution", ("B+", "#1 Ezra/Forr./Hammer.")),
    ],
    "opener": "“Sylvie Stormrider, <strong>38 Remove Curse dispels</strong>, <strong>65 Faerie Fires</strong>, <strong>95.7% Moonkin Aura</strong>, and zero deaths is top-shelf utility — and you topped Ezra Grimm (528.9) and Crimson Hammersmith (428.1)! But at <strong>ilvl 61</strong> (highest in the party), <strong>205.3 DPS (-27.1% vs Balance median)</strong> and <strong>135.7 DPS</strong> on Malown leaves too much gold on the docks!”",
    "pb": pb(
        [
            ("658.3 DPS", "45.1 DTPS · 0d"),
            (f"{B}528.9 DPS{E}", "46.4 DTPS · 0d"),
            ("219.2 DPS", "0.0 DTPS · 0d"),
            ("419.8 DPS", "7.6 DTPS · 0d"),
            (f"{W}135.7 DPS{E}", "0.0 DTPS · 0d"),
            ("471.2 DPS", "0.0 DTPS · 0d"),
            ("354.0 DPS", "0.0 DTPS · 0d"),
            ("428.1 DPS", "40.3 DTPS · 0d"),
            ("312.6 DPS", "4.4 DTPS · 0d"),
            ("413.1 DPS", "0.0 DTPS · 0d"),
            ("289.2 DPS", "40.3 DTPS · 0d"),
            ("262.2 DPS", "24.0 DTPS · 0d"),
        ],
        [
            "Strong 658.3 burst on Skul",
            "#1 DPS on Ezra Grimm!",
            "#1 DPS on 15s Forresten",
            "Tied #2 DPS on Unforgiven",
            "Ball Dropper: trailed tank Sirena by 204 DPS",
            "#2 DPS on Timmy (plus 744.3 on p37!)",
            "Clean 0 DT kill",
            "#1 DPS on Crimson Hammersmith!",
            "Clean 4.4 DTPS",
            "#2 DPS on Galford (0 DT)",
            "#2 DPS on Balnazzar (20.9k, 95.8% act)",
            "20.0k dmg + 1.5k off-heal on F6",
        ],
    ),
    "well": [
        ("Huge party utility — 38 dispels &amp; 65 Faerie Fires:", "39 Remove Curse casts (38 dispels — #2 in party), 65 Faerie Fire casts, 95.70% Moonkin Aura uptime, and 12 emergency Rejuvenations (8.7k)."),
        ("Monster Hurricane AoE cleave:", "54 Hurricane casts dealt 382.9k (55.68% of F4 damage, 26.0% crit), plus #1 DPS on Ezra Grimm (528.9), Hearthsinger (219.2), and Crimson Hammersmith (428.1)."),
        ("Spotless survival:", "Zero deaths and only 15.6 DTPS across 57 minutes."),
    ],
    "fixes": [
        ('Wake up for the Postmaster!', "On Postmaster Malown you did 135.7 DPS, behind tank Sirena Celese's 339.9, and you were active for only 70.09% of the kill. On The Unforgiven you were active for 60.12%. Pick your target before the pull and start casting as soon as the tank engages!"),
        ('Bring the big spells to single targets!', "Hurricane did 55.68% of your Fight 4 damage (382.9k), but on Jarien &amp; Sothos you fell to 262.2 DPS, behind Sorry Apslar (464.8) and Turkelton Turk (321.1). When there's only one or two targets, switch to Starfire and Wrath and keep casting instead of waiting for a pack!"),
    ],
})

# 5. Turkelton Turk
P.append({
    "name": "Turkelton Turk",
    "spec": "Retribution Paladin",
    "role": "DPS",
    "ilvl": "ilvl 57",
    "overall": "C",
    "grades": {"output": ("C-", "-30.5%"), "surv": ("A", "0 deaths"), "util": ("C-", "2 Cleanse casts · 98% LoH OH"), "boss": ("C", "0 DPS Forresten")},
    "highlight": "176.3 DPS (-30.5% @ ilvl 57) · 0 DPS on Forresten · 0 damage on Forresten · 15 Exorcisms",
    "strip": [
        ("Output vs Median", ("C-", "176.3 (-30.5% vs 253.8)")),
        ("Survivability", ("A", "0 deaths · 17.9 DTPS")),
        ("Utility", ("C-", "2 Cleanse casts · 98.1% LoH OH")),
        ("Boss Execution", ("C", "677 Skul · 0 Forresten")),
    ],
    "opener": "“Turkelton Turk, at least you stayed alive all night (0 deaths) and showed real teeth on Skul (676.6) and Jarien &amp; Sothos (321.1)! But <strong>176.3 DPS (-30.5% vs Ret median)</strong>, <strong>0.0 DPS on Hearthsinger Forresten</strong>, <strong>2 Cleanse casts</strong>, and a <strong>Lay on Hands with 98.07% overheal</strong> (121 healing!) means you're still leaving stacks of gold on the floor!”",
    "pb": pb(
        [
            (f"{B}676.6 DPS{E}", "20.9 DTPS · 0d"),
            ("427.6 DPS", "39.7 DTPS · 0d"),
            (f"{W}0.0 DPS{E}", "0.0 DTPS · 0d"),
            ("277.4 DPS", "34.4 DTPS · 0d"),
            ("266.0 DPS", "49.2 DTPS · 0d"),
            ("305.1 DPS", "0.0 DTPS · 0d"),
            ("361.2 DPS", "0.0 DTPS · 0d"),
            ("165.8 DPS", "35.0 DTPS · 0d"),
            ("353.7 DPS", "0.0 DTPS · 0d"),
            ("250.3 DPS", "0.0 DTPS · 0d"),
            ("258.5 DPS", "60.8 DTPS · 0d"),
            ("321.1 DPS", "71.8 DTPS · 0d"),
        ],
        [
            "Best fight: #2 DPS on Skul!",
            "Solid 427.6 DPS on Ezra",
            "Ball Dropper: 0 dmg on 15s boss kill!",
            "Trailed tank Sirena (484.5) by 207 DPS",
            "14.0k on Malown (behind tank 339.9)",
            "Trailed tank Sirena (316.0)",
            "#2 DPS on Malor (0 DT)",
            "Ball Dropper: trailed tank (250.2)",
            "#2 DPS on Willey (0 DT)",
            "Barely edged tank Sirena (225.9)",
            "Lowest DPS &amp; highest DPS DT on Balnazzar",
            "#2 DPS on Jarien &amp; Sothos (24.5k)!",
        ],
    ),
    "well": [
        ("Zero deaths and strong single-target spikes:", "Stayed alive through all 68 pulls + Fight 6 (17.9 DTPS) and posted strong #2 DPS finishes on Skul (676.6), Malor (361.2), Willey (353.7), and Jarien &amp; Sothos (321.1, 24.5k)."),
        ("Better Consecration &amp; Holy Wrath contribution:", "63 Consecrations (111.3k, 18.8% of dmg) and 10 Holy Wraths (49.6k at 35.8% crit) are real damage contribution when those buttons are pressed."),
    ],
    "fixes": [
        ('Fifteen seconds and not one copper of damage!', 'You did no damage on the 15-second Hearthsinger Forresten kill, and you were active for only 61.23% of Archivist Galford. Get into melee at the start of every boss pull and open with Judgement and Holy Strike!'),
        ('Give the packs some Consecration!', "Each of your 63 Consecrations averaged 1.8k damage, for 111.3k total. Sirena Celese cast Consecration 178 times in the same run. Drop Consecration whenever the tank gathers a pack — that's the easiest coin in Stratholme!"),
        ("Lay on Hands isn't a handshake!", "Your only Lay on Hands healed 121 effective health (98.07% overheal), and that spell is gone for 20 minutes afterward. Save Lay on Hands for a teammate who's about to die, like Sirena Celese when a boss is pounding the tank!"),
    ],
})


def render_strat_boss_pages(run, total):
    # Page 2: Boss Ledger (12 rows) + Bosses 1–6
    # Page 3: Bosses 7–12 + Methodology & Consumables
    ledger = []
    cards = []
    for b in run["bosses"]:
        sp = {"fast": "speed-fast", "slow": "speed-slow"}.get(b.get("speed_kind"), "speed-na")
        ledger.append(
            f"<tr><td class='left'><strong>{b['boss']}</strong></td><td><strong>{b['result']}</strong></td>"
            f"<td>{b['dur']}</td><td>{b.get('median', '—')}</td><td><span class='speed-pill {sp}'>{b.get('speed', eng.NA_SPEED)}</span></td>"
            f"<td class='left' style='font-size:5.7pt'>{b.get('tanks', '')}</td></tr>"
        )
        c_cls = {"fast": "fast", "wall": "wall"}.get(b.get("speed_kind"), "")
        cards.append(f"""
        <div class="boss-card {c_cls}">
          <div class="boss-card-head">
            <span class="boss-card-title">{b['boss']}</span>
            <span class="boss-card-meta">{b['result']} · <strong>{b['dur']}</strong> &nbsp;·&nbsp; <span class="speed-pill {sp}">{b.get('speed', eng.NA_SPEED)}</span></span>
          </div>
          <div class="boss-story">{b['story']}</div>
          <div class="boss-callouts">
            <div class="boss-mvp"><span class="tag-mvp">MVP</span>{b['mvp']}</div>
            <div class="boss-drop"><span class="tag-drop">BALL DROPPER</span>{b['dropper']}</div>
          </div>
        </div>""")

    page2 = f"""
  <section class="page cover-page strat-boss-page">
    <div class="page-inner">
      <div class="cover-banner" style="padding:7px 13px;margin-bottom:5px;">
        <div class="cover-banner-left">
          <div class="cover-eyebrow">BOSS-BY-BOSS AUDIT · {run['short_name'].upper()}</div>
          <div class="cover-title" style="font-size:12.5pt;">Boss Ledger &amp; Per-Boss Synopses (1–6 of 12)</div>
          <div class="cover-sub">Fight 4 (55:49 vs 32:19 Warcraft Logs Stratholme median) + Fight 6 Jarien &amp; Sothos (1:16) · 0 Deaths</div>
        </div>
        <div class="cover-banner-right">
          <div class="auditor-stamp" style="padding:4px 8px;">
            <div class="stamp-label">REPORT V2 STANDARD</div>
            <div class="stamp-name" style="font-size:8.5pt;">Boss Ledger</div>
            <div class="stamp-role">12 / 12 Kills · 0 Deaths</div>
          </div>
        </div>
      </div>
      <table class="score-table">
        <thead><tr><th class="left" style="width:27%">Boss</th><th style="width:11%">Result</th><th style="width:7%">Time</th><th style="width:7%">Med.</th><th style="width:23%">Kill Speed vs Forever Median</th><th class="left" style="width:25%">Tank Assignment</th></tr></thead>
        <tbody>{''.join(ledger)}</tbody>
      </table>
      <div class="cover-sec-title">Per-Boss Synopses — Bosses 1–6 (Skul through Timmy the Cruel)</div>
      <div class="boss-syn-grid">{''.join(cards[:6])}</div>
      <footer class="page-footer"><span>{run['foot']}</span><span>Page 2 of {total}</span></footer>
    </div>
  </section>"""

    page3 = f"""
  <section class="page cover-page strat-boss-page">
    <div class="page-inner">
      <div class="cover-banner" style="padding:7px 13px;margin-bottom:6px;">
        <div class="cover-banner-left">
          <div class="cover-eyebrow">BOSS-BY-BOSS AUDIT · {run['short_name'].upper()}</div>
          <div class="cover-title" style="font-size:12.5pt;">Per-Boss Synopses (7–12 of 12) &amp; Methodology</div>
          <div class="cover-sub">Malor the Zealous through Balnazzar (F4) + Jarien &amp; Sothos (F6) · Tank Index &amp; Dungeon Policy</div>
        </div>
        <div class="cover-banner-right">
          <div class="auditor-stamp" style="padding:4px 8px;">
            <div class="stamp-label">REPORT V2 STANDARD</div>
            <div class="stamp-name" style="font-size:8.5pt;">Bosses 7–12</div>
            <div class="stamp-role">MVP &amp; Ball Dropper</div>
          </div>
        </div>
      </div>
      <div class="cover-sec-title">Per-Boss Synopses — Bosses 7–12 (Malor through Jarien &amp; Sothos)</div>
      <div class="boss-syn-grid">{''.join(cards[6:])}</div>
      <div class="method-grid">
        <div class="method-card">
          <div class="method-title">Zazzik Tank Index Formula (0–100 → F to S+)</div>
          Tanks are never judged on raw raid DPS or healer HPS. Every tank is graded on four log-verifiable pillars:
          <strong>Threat &amp; Boss Control (30%)</strong>, <strong>Mitigation &amp; Survivability (30%)</strong>,
          <strong>Raid Protection &amp; Utility (20%)</strong>, and <strong>Tempo &amp; Tank-Spec Output vs. Tank Median (20%)</strong>.
        </div>
        <div class="method-card gold">
          <div class="method-title">{run['cons_title']}</div>
          {run['cons_text']}
        </div>
      </div>
      <div class="pb-note">{run.get('boss_note', '')}</div>
      <footer class="page-footer"><span>{run['foot']}</span><span>Page 3 of {total}</span></footer>
    </div>
  </section>"""
    return page2 + page3


def build_strat(run):
    total = 3 + len(run["players"])
    pages = "".join(eng.render_player(run, p, i + 1, i + 4, total) for i, p in enumerate(run["players"]))
    html = (
        f"<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><title>{run['doc_title']}</title>"
        f"<style>{eng.base.CSS}{eng.CSS_EXTRA}{STRAT_EXTRA_CSS}</style></head>"
        f"<body>{eng.render_cover(run, total)}{render_strat_boss_pages(run, total)}{pages}</body></html>"
    )
    os.makedirs(os.path.dirname(run["html_path"]), exist_ok=True)
    with open(run["html_path"], "w", encoding="utf-8") as fh:
        fh.write(html)
    res = subprocess.run(
        [
            "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
            "--print-to-pdf-no-header", f"--print-to-pdf={run['pdf_path']}",
            f"file://{run['html_path']}",
        ],
        capture_output=True, text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(res.stderr)
    print(f"Built {run['pdf_path']} ({total} expected pages)")


if __name__ == "__main__":
    build_strat(RUN)
