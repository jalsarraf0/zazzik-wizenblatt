#!/usr/bin/env python3
"""
Zazzik Wizenblatt graded roast — WoW Forever Upper Blackrock Spire (UBRS), Mon Dec 21, 2026.
WCL Forever report htjkBm6fKW2JFVZ7 ("Verdant UBRS 12/21", fight=last, 10 players).
Standalone script: reuses CSS, grade badges, and render helpers from
/workspace/generate_zazzik_graded_pdfs.py, adds the Loot Goblin (Gear ROI / Freeloader Index)
category, a Cover Loot Goblin Award box, and compact Per-Boss Numbers tables.
Zero potion penalties (UBRS does not count as a normal raid). 100% self-contained to Dec 21.
"""
import os
import subprocess
import sys

sys.path.insert(0, "/workspace")

import generate_zazzik_graded_pdfs as base
from generate_zazzik_graded_pdfs import grade_class, ROLE_CLASS

EXTRA_CSS = """
  /* Tighter Cover Page overrides so 10-player roster + Loot Goblin Award + 6-boss ledger fit cleanly on 1 US Letter page */
  .cover-page .cover-banner {
    padding: 9px 14px;
    margin-bottom: 7px;
  }
  .cover-page .cover-title {
    font-size: 14.5pt;
    margin-bottom: 2px;
  }
  .cover-page .cover-sub {
    font-size: 7.4pt;
  }
  .cover-page .auditor-stamp {
    padding: 5px 10px;
  }
  .cover-page .stamp-name {
    font-size: 9.5pt;
  }
  .cover-page .summary-grid {
    gap: 6px;
    margin-bottom: 7px;
  }
  .cover-page .stat-card {
    padding: 5px 8px;
  }
  .cover-page .stat-val {
    font-size: 11.5pt;
  }
  .cover-page .stat-sub {
    font-size: 6.2pt;
  }
  .cover-page .cover-sec-title {
    margin-top: 5px;
    margin-bottom: 3px;
    font-size: 7.6pt;
  }
  .cover-page table.roster-table {
    font-size: 6.9pt;
    margin-bottom: 4px;
  }
  .cover-page table.roster-table thead th {
    padding: 3px 5px;
    font-size: 5.9pt;
  }
  .cover-page table.roster-table tbody td {
    padding: 2.3px 5px;
    line-height: 1.18;
  }
  .cover-page table.roster-table .sub-spec {
    display: inline;
    margin-left: 4px;
    font-size: 6.1pt;
    color: #64748b;
  }
  .cover-page .role-badge {
    font-size: 5.6pt;
    padding: 0.5px 4px;
  }
  .cover-page .grade-pill {
    font-size: 6.6pt;
    padding: 0.8px 5px;
    min-width: 24px;
  }
  .cover-page .benchmark-note {
    font-size: 6.1pt;
    padding: 3.5px 7px;
    margin-bottom: 5px;
    line-height: 1.25;
  }
  .cover-page .table-footnote {
    font-size: 6.0pt;
    line-height: 1.25;
    margin-bottom: 5px;
  }

  /* Loot Goblin Award highlight box (Cover Page) */
  .goblin-award-box {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 7px;
    margin-bottom: 5px;
  }
  .goblin-card {
    border-radius: 5px;
    padding: 5.5px 8px;
    border: 1px solid #cbd5e1;
    font-size: 6.6pt;
    line-height: 1.26;
  }
  .goblin-card.shame {
    background: #fef2f2;
    border-color: #fca5a5;
    border-left: 4px solid #dc2626;
  }
  .goblin-card.value {
    background: #ecfdf5;
    border-color: #6ee7b7;
    border-left: 4px solid #059669;
  }
  .goblin-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 2.5px;
  }
  .goblin-title {
    font-weight: 800;
    font-size: 7.0pt;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }
  .goblin-card.shame .goblin-title { color: #991b1b; }
  .goblin-card.value .goblin-title { color: #065f46; }
  .goblin-badge {
    font-size: 5.7pt;
    font-weight: 800;
    padding: 0.5px 5px;
    border-radius: 8px;
    text-transform: uppercase;
  }
  .goblin-card.shame .goblin-badge { background: #dc2626; color: #ffffff; }
  .goblin-card.value .goblin-badge { background: #059669; color: #ffffff; }

  /* Cover Boss Ledger */
  table.ledger-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 6.4pt;
    border: 1px solid #cbd5e1;
    margin-bottom: 4px;
  }
  table.ledger-table thead th {
    background: #0f172a;
    color: #ffffff;
    font-size: 5.8pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    padding: 2.8px 5px;
    text-align: center;
  }
  table.ledger-table thead th.left { text-align: left; }
  table.ledger-table tbody td {
    padding: 2.2px 5px;
    border-bottom: 1px solid #e2e8f0;
    text-align: center;
    vertical-align: middle;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
    line-height: 1.2;
  }
  table.ledger-table tbody td.left { text-align: left; white-space: normal; }
  table.ledger-table tbody tr:nth-child(even) td { background: #f8fafc; }
  table.ledger-table tbody tr.wipe-row td { background: #fef2f2; }
  .res-pill {
    display: inline-block;
    font-size: 5.6pt;
    font-weight: 800;
    padding: 0.5px 5px;
    border-radius: 8px;
    letter-spacing: 0.3px;
  }

  /* Compact Per-Boss Numbers table (player pages) */
  table.boss-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 6.9pt;
    border: 1px solid #cbd5e1;
    margin-bottom: 2px;
  }
  table.boss-table thead th {
    background: #1e293b;
    color: #ffffff;
    font-size: 6.0pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    padding: 3.2px 5px;
    text-align: center;
    line-height: 1.18;
    white-space: nowrap;
  }
  table.boss-table thead th .bt-sub {
    display: block;
    font-size: 5.5pt;
    font-weight: 500;
    text-transform: none;
    letter-spacing: 0;
    color: #cbd5e1;
  }
  table.boss-table thead th.lbl { text-align: left; background: #0f172a; }
  table.boss-table thead th.wipe { background: #7f1d1d; }
  table.boss-table thead th.total { background: #0f172a; }
  table.boss-table tbody td {
    padding: 3px 5px;
    text-align: center;
    border-bottom: 1px solid #e2e8f0;
    border-right: 1px solid #e2e8f0;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
    background: #ffffff;
    line-height: 1.25;
  }
  table.boss-table tbody tr:nth-child(even) td { background: #f8fafc; }
  table.boss-table tbody td.lbl {
    text-align: left;
    font-weight: 700;
    color: #1e293b;
    background: #f1f5f9 !important;
    font-size: 6.4pt;
  }
  table.boss-table tbody td.total { background: #fffbeb !important; font-weight: 700; }
  table.boss-table tbody td.wipe { background: #fef2f2 !important; }
  table.boss-table td .sub { color: #64748b; font-size: 6.2pt; font-weight: 500; }
  table.boss-table td.best { font-weight: 800; color: #065f46; }
  table.boss-table td.worst { font-weight: 800; color: #b91c1c; }
  .boss-note {
    font-size: 6.2pt;
    color: #64748b;
    line-height: 1.28;
  }
"""

BOSSES = [
    # key, short label, duration label, is_wipe
    ("ember", "Emberseer", "0:25 kill", False),
    ("solakar", "Solakar", "0:16 kill", False),
    ("rend", "Rend & Gyth", "0:48 kill", False),
    ("beast", "The Beast", "1:00 kill", False),
    ("drakk_w", "Drakkisath", "2:03 WIPE", True),
    ("drakk_k", "Drakkisath", "2:14 kill", False),
]

RUN = {
    "pdf_path": "/workspace/ubrs-2026-12-21-zazzik-roast.pdf",
    "html_path": "/workspace/ubrs-2026-12-21-zazzik-roast.html",
    "doc_title": "Zazzik Wizenblatt Audit — UBRS (Dec 21, 2026)",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE &amp; LOOT ROI AUDIT · WOW FOREVER 1.60.1",
    "banner_title": "Upper Blackrock Spire (UBRS) — Graded Roast",
    "banner_sub": "Mon, Dec 21, 2026 · 10:30 PM CT · WCL Forever htjkBm6fKW2JFVZ7 (\"Verdant UBRS 12/21\") · 10 Players · 54:26 Clear",
    "eyebrow_run": "UBRS 10-MAN · DEC 21, 2026",
    "footer_label": "Zazzik Wizenblatt Audit · Verdant UBRS 12/21 (WCL htjkBm6fKW2JFVZ7) · WoW Forever 1.60.1 · No Dungeon/UBRS Potion Penalties",
    "table_title": "10-Player Graded Roster — Whole-Run Output, Utility, Loot Goblin Index &amp; Overall Grade",
    "summary_cards": [
        ("navy", "Clear Time &amp; Pulls", "54:26", "61 pulls · avg ilvl 59.30 · 10 players"),
        ("emerald", "Raid Damage &amp; Healing", "5.09m / 1.16m", "1,559.1 DPS · 354.1 HPS (46.62% OH)"),
        ("red", "Bosses &amp; Deaths", "5 Killed · 14D", "15% Drakkisath wipe (10D) · 0D on kill"),
        ("amber", "Loot Goblin Crown", "Kaze (ilvl 63)", "25.8 DPS on Drakk kill · Aludra co-winner"),
    ],
    # Roster rows: (name, spec, role, ilvl, stat_html, intr, disp, deaths, loot_goblin_grade, overall_grade)
    "roster_rows": [
        ("Gördan Cole", "Combat Rogue (16/35/0)", "MELEE", "60", "<strong>314.8 DPS</strong> <span class='delta-pos'>(+30.0%)</span> vs 242.22", "13", "0", "1", "S", "A+"),
        ("Sorry Apslar", "Combat Rogue (17/34/0)", "MELEE", "58", "<strong>290.1 DPS</strong> <span class='delta-pos'>(+19.8%)</span> vs 242.22", "9", "6", "3", "A+", "A-"),
        ("Pill Papa", "Holy Priest (22/29/0)", "HEALER", "57", "<strong>170.4 HPS</strong> <span class='delta-neg'>(-8.5%)</span> vs 186.23 · 37.1% OH", "0", "3", "1", "A", "B+"),
        ("Safto Zyn", "Enh Shaman (17/34/0)", "MELEE", "60", "<strong>190.0 DPS</strong> <span class='delta-neg'>(-12.5%)</span> vs 217.13", "20", "2", "1", "C+", "B"),
        ("Sirena Celese", "Ret Paladin (12/8/31)", "MELEE", "56", "<strong>176.6 DPS</strong> <span class='delta-neg'>(-19.6%)</span> vs 219.72", "0", "0", "2", "B+", "C"),
        ("Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "58", "<strong>89.9 DPS</strong> <span class='delta-neg'>(-34.8%)</span> vs 137.79 Tank", "4", "1", "1", "C", "C"),
        ("Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "61", "<strong>149.5 HPS</strong> <span class='delta-neg'>(-20.1%)</span> vs 187.18 · 54.3% OH", "0", "4", "1", "D+", "C-"),
        ("Kaze Moonstalker", "BM Hunter (31/20/0)", "RANGED", "63", "<strong>203.6 DPS</strong> <span class='delta-pos'>(+3.0%)</span> vs 197.59 · 25.8 Drakk!", "0", "0", "0", "F", "C-"),
        ("Aludra Vashai", "Fury Warrior (17/34/0)", "MELEE", "62", "<strong>147.2 DPS</strong> <span class='delta-neg'>(-34.2%)</span> vs 223.67", "4", "0", "1", "F", "D+"),
        ("Los Pants", "Shadow Priest (14/3/34)", "RANGED", "58", "<strong>139.6 DPS</strong> <span class='delta-neg'>(-37.3%)</span> vs 222.69 · 10.2 VE", "1", "0", "3", "D-", "D"),
    ],
    "boss_ledger": [
        ("1", "Pyroguard Emberseer", "Pull 14", "+7:03", "0:25", "KILL", "tag-ok", "Clean melt after a 0:03 pull-12 reset. Aludra peaked #1 (533.3 DPS); Sylvie led heals (446.7 HPS).", False),
        ("2", "Solakar Flamewreath", "Pull 28", "+15:10", "0:16", "KILL", "tag-ok", "16-second mugging. Sorry exploded for 689.3 DPS (#1) and Kaze hit 546.5 DPS.", False),
        ("3", "Warchief Rend &amp; Gyth", "Pull 42", "+28:15", "0:48", "KILL", "tag-warn", "Gördan (631.6) &amp; Sorry (588.9) carried. Sirena died at 28:39 to Melee + Corrosive Acid Breath.", False),
        ("4", "The Beast", "Pull 54", "+38:43", "1:00", "KILL", "tag-ok", "Zero deaths! Gördan #1 DPS (624.2), Pill Papa #1 HPS (470.0) + 3 dispels; Aludra slipped to 225.7.", False),
        ("5", "General Drakkisath", "Pull 60", "+46:34", "2:03", "WIPE 15%", "tag-bad", "10 deaths (46:47–48:34): Sorry died twice, Nvek ate 30k dmg, Aludra ate 2x Conflag. Kaze survived.", True),
        ("6", "General Drakkisath", "Pull 61", "+52:11", "2:14", "KILL", "tag-ok", "0 deaths! Sorry #1 (455.1), Safto #2 (338.5), Pill Papa #1 HPS (353.8). Kaze AFK'd at 25.8 DPS.", False),
    ],
    "table_footnote": (
        "<strong>Audit &amp; Loot Goblin Methodology:</strong> Benchmarks are live 2-week WCL Forever 50th-percentile UBRS medians (<code>boss=10255</code>) across all ilvls—WCL Forever has no ilvl-bracket filter yet, so every player’s ilvl is paired directly against their delta. "
        "<strong>Loot Goblin Grade:</strong> Because Warcraft Logs records no loot-roll history, Zazzik scores <strong>Loot Goblin</strong> as the <strong>Gear ROI / Freeloader Index</strong>—how much output, uptime, and boss carry you delivered per point of ilvl hoarded (S = earned every copper; F = purple-draped freeloader). "
        "<strong>Zero Potion Penalties:</strong> Per house policy, UBRS does not count as a normal raid—nobody is docked or roasted for skipping combat potions or healthstones. Pull 12 was a 0:03 Emberseer reset."
    ),
    "players": [
        # 1. Gördan Cole
        {
            "num": 1,
            "name": "Gördan Cole",
            "spec": "Combat Rogue (16/35/0)",
            "role": "MELEE",
            "ilvl": "ilvl 60",
            "overall": "A+",
            "cats": [
                ("Output vs. Median", "S-", "+30.0% vs 242.22; #1 overall"),
                ("Uptime &amp; Execution", "A", "51.28% active (#1); 3 boss #1s"),
                ("Survivability", "A-", "1 death (48:28 Drakk wipe)"),
                ("Utility", "A-", "13 Kicks (#2 in raid)"),
                ("Loot Goblin", "S", "Best Gear ROI in the spire!"),
            ],
            "opener": (
                "“Finally! A contractor who actually earns his invoice! You walked into Upper Blackrock Spire at a respectable <strong>ilvl 60</strong>, "
                "dropped <strong>1.03 million damage (20.19% of the entire 10-man raid!)</strong>, crushed the WCL Forever Combat Rogue median by "
                "<strong>+30.0%</strong>, and led the whole group in active time. If the rest of these Booty Bay tourists worked half this hard, "
                "I’d be retiring to Gadgetzan by Tuesday—just don’t explain why your blades cooled off on the actual Drakkisath kill!”"
            ),
            "metrics": [
                ("1.03m Dmg", "314.8 DPS (20.19% raid)"),
                ("242.22 DPS", "Combat Rogue (n=23,707)"),
                ("<span class='delta-pos'>+30.0%</span>", "ilvl 60 (raid avg 59.30)"),
                ("51.28% · 1D", "20.2 CPM · 48:28 wipe only"),
                ("13 Int · 0 Disp", "#2 Kicks · 1,101 casts"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("439.7", ""), ("413.8", ""), ("631.6", "best"), ("624.2", "best"), ("556.7", "best"), ("329.6", ""),
                ], "314.8 <span class='sub'>(+30.0%)</span>"),
                ("Boss Rank / Note", [
                    ("#5 DPS", ""), ("#6 DPS", ""), ("#1 DPS!", "best"), ("#1 DPS!", "best"), ("#1 DPS!", "best"), ("#3 DPS", ""),
                ], "#1 Overall <span class='sub'>(20.2%)</span>"),
            ],
            "boss_note": "Dominated Rend (631.6), The Beast (624.2), and the Drakkisath wipe (556.7) before dipping to 329.6 on the 2:14 Drakkisath kill.",
            "well": [
                ("Carried 20.19% of the entire 10-man raid’s damage:", "<strong>314.8 DPS (+30.0% over median)</strong> with <strong>#1 raid active time (51.28%)</strong> and #1 DPS on Rend, The Beast, and the Drakk wipe."),
                ("Earned an S in Loot Goblin (Zero Freeloading):", "At <strong>ilvl 60</strong>, you out-damaged the ilvl 63 Hunter by <strong>+54.6%</strong> and the ilvl 62 Fury Warrior by <strong>+113.9%</strong>. That’s Steamwheedle gold-standard ROI."),
                ("Reliable caster control &amp; clean trash survival:", "<strong>13 interrupts (#2 in raid)</strong> and zero deaths outside the 15% Drakkisath wipe."),
            ],
            "fixes": [
                ("Keep your Drakkisath kill tempo matching your wipe tempo (556.7 → 329.6 DPS):", "You torched Drakkisath for <strong>556.7 DPS</strong> on Pull 60, then dropped <strong>227 DPS</strong> on Pull 61 while Sorry jumped to 455.1. Sync <strong>Adrenaline Rush</strong> + <strong>Blade Flurry</strong> cleanly onto the add-cleave window and stick on the boss after Conflagration."),
                ("Double-check WoW Forever weapon stacking every pull:", "In WoW Forever 1.60.1, <strong>Poisons stack with Sharpening/Weightstones AND Windfury Totem</strong> (Windfury is a group buff!). Keep both Poisons and cheap stones rolling while weaving <strong>Shank</strong> (off-hand Energy generator, cleaves with Blade Flurry) into 5-point finishers."),
                ("Coordinate Expose Armor when Nvek is tanking:", "In Forever, <strong>Expose Armor no longer blocks Sunder Armor</strong>—both coexist cleanly, giving your melee stack free armor shred on high-HP bosses like The Beast and Drakkisath."),
            ],
        },
        # 2. Sorry Apslar
        {
            "num": 2,
            "name": "Sorry Apslar",
            "spec": "Combat Rogue (17/34/0)",
            "role": "MELEE",
            "ilvl": "ilvl 58",
            "overall": "A-",
            "cats": [
                ("Output vs. Median", "A", "+19.8% vs 242.22; #2 overall"),
                ("Uptime &amp; Execution", "A-", "47.26% active; #1 Solakar/Drakk"),
                ("Survivability", "D+", "3 deaths (2 on Drakk wipe!)"),
                ("Utility", "A", "9 Kicks + 6 dispels (#1 raid!)"),
                ("Loot Goblin", "A+", "ilvl 58 carrying #2 DPS!"),
            ],
            "opener": (
                "“Look at this bargain-bin assassin! Below-average <strong>ilvl 58</strong> gear, yet you ripped <strong>290.1 DPS (+19.8% over median)</strong>, "
                "topped Solakar at <strong>689.3 DPS</strong>, topped the Drakkisath kill at <strong>455.1 DPS</strong>, AND logged the most dispels in the "
                "entire raid (6)! Only one problem, pal: you died <strong>THREE times</strong>—including <em>TWICE</em> on the same Drakkisath wipe! "
                "Do you have a punch card at the Spirit Healer?”"
            ),
            "metrics": [
                ("947.5k Dmg", "290.1 DPS (18.60% raid)"),
                ("242.22 DPS", "Combat Rogue (n=23,707)"),
                ("<span class='delta-pos'>+19.8%</span>", "ilvl 58 (below 59.30 avg!)"),
                ("47.26% · 3D", "19.8 CPM · 1 trash + 2 wipe"),
                ("9 Int · 6 Disp", "#3 Kicks · #1 Dispels!"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("454.0", ""), ("689.3", "best"), ("588.9", ""), ("409.4", ""), ("251.0", ""), ("455.1", "best"),
                ], "290.1 <span class='sub'>(+19.8%)</span>"),
                ("Boss Rank / Note", [
                    ("#4 DPS", ""), ("#1 DPS!", "best"), ("#2 DPS", ""), ("#3 DPS", ""), ("2 deaths!", "worst"), ("#1 DPS!", "best"),
                ], "#2 Overall <span class='sub'>(18.6%)</span>"),
            ],
            "boss_note": "Huge boss peaks on Solakar (689.3) and Drakkisath Kill (455.1). Logged 6 dispels (Solakar 1, Rend 1, Drakk wipe 1, Drakk kill 2).",
            "well": [
                ("Elite value-per-ilvl (A+ Loot Goblin):", "At <strong>ilvl 58</strong> (below raid average), you delivered <strong>18.60% of raid damage (+19.8% over median)</strong> and finished #1 on both Solakar (689.3) and the final Drakkisath kill (455.1)."),
                ("Best all-around Rogue utility in the spire:", "<strong>9 Kicks</strong> plus <strong>6 logged dispels</strong> (#1 in the entire 10-man)—staying active across Solakar, Rend, and both Drakkisath pulls."),
                ("Bounced back hard after the wipe:", "Shook off two wipe deaths to post a deathless, raid-leading <strong>455.1 DPS</strong> on Pull 61."),
            ],
            "fixes": [
                ("Stop donating repair gold to fire mechanics (3 deaths = D+ Survivability):", "You ate a <strong>36:09 trash Fire Nova</strong> and then died <strong>13 seconds into the Drakkisath wipe (46:47 Flamestrike)</strong> before getting rezzed and dying again at 48:12 (Melee). Step out of Flamestrike/Fire Nova telegraphs and pop <strong>Evasion / Vanish</strong> before tank-swap chaos hits you!"),
                ("Close the 4% active-time gap to Gördan (47.26% vs. 51.28%):", "A lot of that gap was floor time from three deaths. Stay upright, keep <strong>Shank</strong> (Energy generator) and <strong>Blade Flurry</strong> rolling on cleave pulls, and you’re contesting #1 overall."),
                ("Leverage Forever’s dual weapon-enhancement stacking:", "Keep <strong>Poisons + Sharpening/Weightstones</strong> running together alongside Safto’s <strong>Windfury Totem</strong> (group buff in Forever)—cheap, persistent damage on every single pull."),
            ],
        },
        # 3. Pill Papa
        {
            "num": 3,
            "name": "Pill Papa",
            "spec": "Holy Priest (22/29/0)",
            "role": "HEALER",
            "ilvl": "ilvl 57",
            "overall": "B+",
            "cats": [
                ("Output vs. Median", "B+", "-8.5% HPS; 48.1% raid heals"),
                ("Uptime &amp; Execution", "B+", "49.47% active; 37.1% OH"),
                ("Survivability", "A-", "1 death (48:22 Drakk wipe)"),
                ("Utility", "B-", "3 dispels (all on The Beast)"),
                ("Loot Goblin", "A", "ilvl 57 carrying half the heals!"),
            ],
            "opener": (
                "“Now here’s a healer who respects my overhead! Walking in at <strong>ilvl 57</strong>—second-lowest gear in the whole building—and you "
                "still shouldered <strong>48.13% of all raid healing (556.7k)</strong> with a crisp <strong>37.06% overheal</strong> while your ilvl 61 "
                "co-healer drowned the cobblestones in 54.3% overheal! Clean up your dispel coverage outside The Beast and you’re billing Cartel executive rates.”"
            ),
            "metrics": [
                ("556.7k Heal", "170.4 HPS (48.13% raid)"),
                ("186.23 HPS", "Holy Priest (n=25,980)"),
                ("<span class='delta-neg'>-8.5%</span>", "ilvl 57 · 2-healer split"),
                ("37.06% OH · 1D", "49.47% act · 12.8 CPM"),
                ("0 Int · 3 Disp", "All 3 dispels on The Beast"),
            ],
            "boss_rows": [
                ("HPS", [
                    ("383.1", ""), ("219.9", ""), ("372.7", ""), ("470.0", "best"), ("328.0", ""), ("353.8", "best"),
                ], "170.4 <span class='sub'>(-8.5%)</span>"),
                ("Healer Rank / Note", [
                    ("#2 Heal", ""), ("#2 Heal", ""), ("#2 Heal", ""), ("#1 Heal!", "best"), ("#1 Heal!", "best"), ("#1 Heal!", "best"),
                ], "#1 Overall <span class='sub'>(48.1%)</span>"),
            ],
            "boss_note": "Led healing on the three hardest pulls: The Beast (470.0 HPS + 3 dispels), Drakk Wipe (328.0), and the 0-death Drakk Kill (353.8).",
            "well": [
                ("Top healer on the three toughest fights:", "Out-healed the ilvl 61 Druid on <strong>The Beast (470.0 HPS)</strong>, <strong>Drakk Wipe (328.0)</strong>, and the <strong>0-death Drakk Kill (353.8)</strong>—carrying 48.13% of total raid healing."),
                ("Disciplined 37.06% overheal &amp; A-tier Loot Goblin ROI:", "Beat Sylvie’s efficiency by <strong>17.3 percentage points of overheal</strong> while wearing <strong>ilvl 57</strong> gear. Zero wasted mana."),
                ("Spotless trash survival:", "Zero deaths outside the 15% Drakkisath wipe (fell at 48:22 to 3x Melee after the pull collapsed)."),
            ],
            "fixes": [
                ("Spread Dispel Magic &amp; Cure Disease beyond The Beast (only 3 dispels in 61 pulls):", "All 3 of your dispels came on The Beast. UBRS packs plenty of magic debuffs (Blackrock casters, Rend/Drakk trash)—keep <strong>Dispel Magic</strong> active (remember: Priests <strong>cannot dispel Poison</strong> in Forever; leave poisons to Sylvie/Sirena/Safto)."),
                ("Abuse WoW Forever’s Holy toolkit on heavy spikes:", "<strong>Prayer of Mending</strong> (Holy capstone) bounces across Conflagration/cleave damage, <strong>Renew</strong> stacks, <strong>Prayer of Healing</strong> can target the melee party directly, and <strong>Power Word: Shield does NOT starve Warrior tanks of Rage</strong> in Forever—pre-shield Nvek before Drakkisath bursts!"),
                ("Drop universal Fear Ward on Nvek for The Beast:", "In WoW Forever, <strong>Fear Ward is universal to every Priest at lvl 20</strong>—slap it on your tank before The Beast’s fear so melee uptime never stutters."),
            ],
        },
        # 4. Safto Zyn
        {
            "num": 4,
            "name": "Safto Zyn",
            "spec": "Enhancement Shaman (17/34/0)",
            "role": "MELEE",
            "ilvl": "ilvl 60",
            "overall": "B",
            "cats": [
                ("Output vs. Median", "C+", "-12.5% vs 217.13; #2 Drakk kill"),
                ("Uptime &amp; Execution", "C+", "47.03% act; low 12.1 CPM"),
                ("Survivability", "A-", "1 death (48:30 Drakk wipe)"),
                ("Utility", "S", "20 Kicks (#1 raid!) + 2 dispels"),
                ("Loot Goblin", "C+", "ilvl 60; utility saves your ROI"),
            ],
            "opener": (
                "“Twenty interrupts! <strong>TWENTY!</strong> You practically single-handedly kept Blackrock’s casters from turning this spire into a "
                "barbecue pit—and you showed up for <strong>#2 DPS on the Drakkisath kill (338.5)</strong>! That utility just saved your ledger, "
                "because <strong>12.1 CPM</strong> and <strong>-12.5% overall DPS</strong> at ilvl 60 means your off-GCD storm-finger was taking coffee breaks!”"
            ),
            "metrics": [
                ("620.7k Dmg", "190.0 DPS (12.19% raid)"),
                ("217.13 DPS", "Enh Shaman (n=22,553)"),
                ("<span class='delta-neg'>-12.5%</span>", "ilvl 60 (above 59.30 avg)"),
                ("47.03% · 1D", "12.1 CPM · 48:30 wipe only"),
                ("20 Int · 2 Disp", "#1 Interrupts in raid!"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("507.1", "best"), ("432.1", ""), ("275.8", ""), ("363.5", ""), ("264.9", ""), ("338.5", "best"),
                ], "190.0 <span class='sub'>(-12.5%)</span>"),
                ("Boss Rank / Note", [
                    ("#2 DPS", ""), ("#4 DPS", ""), ("#6 DPS", ""), ("#4 DPS", ""), ("#2 DPS", ""), ("#2 DPS!", "best"),
                ], "#4 Overall <span class='sub'>(12.2%)</span>"),
            ],
            "boss_note": "Clutch #2 DPS on Emberseer (507.1) and both Drakkisath pulls (264.9 / 338.5), plus raid-leading 20 interrupts and 2 dispels.",
            "well": [
                ("Undisputed Interrupt King of UBRS (S Utility):", "<strong>20 interrupts</strong>—more than half the entire rest of the raid combined—plus 2 dispels (including 1 during the Drakk wipe) and group totems."),
                ("Showed up when the final boss mattered:", "Posted <strong>#2 DPS on both Drakkisath pulls (264.9 wipe / 338.5 kill)</strong> and #2 on Emberseer (507.1), with zero trash deaths."),
                ("Boosted the entire melee stack:", "In WoW Forever, your <strong>Windfury Totem</strong> is a group buff that stacks with Rogue poisons and Warrior stones—a huge hidden driver of Gördan &amp; Sorry’s monster parses."),
            ],
            "fixes": [
                ("Wake up that 12.1 CPM (657 casts in 54:26):", "<strong>12.1 casts per minute</strong> is near healer tempo, not Enhancement melee! Keep <strong>Stormstrike (8s CD)</strong> on strict cooldown, spend <strong>Maelstrom Weapon</strong> stacks on instant/fast <strong>Lightning Bolts</strong> (gains spell hit &amp; dmg per stack in Forever), and weave <strong>Rage of the Farseer</strong>."),
                ("Fix the Rend dip (275.8 DPS) with faster totem resets:", "Use Forever’s <strong>Call of the Elements</strong> (1-second totem GCD, 5-minute buff duration) to drop your full bar in one click as soon as waves/bosses shift, and <strong>Totemic Recall</strong> between pulls for free mana."),
                ("Double-stack weapon imbues + stones:", "In WoW Forever 1.60.1, <strong>60-minute Weapon Imbues stack with Sharpening/Weightstones AND Windfury/Flametongue Totems</strong>—free DPS that turns -12.5% into green/blue territory."),
            ],
        },
        # 5. Sirena Celese
        {
            "num": 5,
            "name": "Sirena Celese",
            "spec": "Retribution Paladin (12/8/31)",
            "role": "MELEE",
            "ilvl": "ilvl 56",
            "overall": "C",
            "cats": [
                ("Output vs. Median", "C", "-19.6% vs 219.72 (lowest ilvl)"),
                ("Uptime &amp; Execution", "C-", "43.73% act; died mid-Rend"),
                ("Survivability", "C-", "2 deaths (Rend kill + Drakk)"),
                ("Utility", "F", "0 Cleanse dispels all night!"),
                ("Loot Goblin", "B+", "ilvl 56 beat ilvl 62 Aludra!"),
            ],
            "opener": (
                "“Alright, I’ll cut you a small Cartel discount: you wore the <strong>lowest ilvl in the entire raid (56)</strong> and STILL out-damaged "
                "an ilvl 62 Fury Warrior by nearly 30 DPS! That’s honest budget labor! Now explain to me how a Paladin—armed with the best three-school "
                "<strong>Cleanse</strong> button in Azeroth—logged <strong>ZERO dispels</strong> across 61 pulls AND ate a solo kill-fight death on Rend!”"
            ),
            "metrics": [
                ("576.9k Dmg", "176.6 DPS (11.33% raid)"),
                ("219.72 DPS", "Ret Paladin (n=19,960)"),
                ("<span class='delta-neg'>-19.6%</span>", "ilvl 56 (lowest in raid!)"),
                ("43.73% · 2D", "16.3 CPM · Rend + Drakk"),
                ("0 Int · 0 Disp", "0 Cleanse casts logged!"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("494.8", "best"), ("311.8", ""), ("198.1", "worst"), ("343.3", ""), ("222.0", ""), ("307.6", ""),
                ], "176.6 <span class='sub'>(-19.6%)</span>"),
                ("Boss Rank / Note", [
                    ("#3 DPS", ""), ("#7 DPS", ""), ("Died 28:39", "worst"), ("#5 DPS", ""), ("#5 DPS", ""), ("#4 DPS", ""),
                ], "#5 Overall <span class='sub'>(11.3%)</span>"),
            ],
            "boss_note": "Strong 494.8 Emberseer and 307.6 Drakkisath Kill at ilvl 56; Rend death (28:39 Melee/Corrosive Acid Breath) tanked that pull to 198.1.",
            "well": [
                ("Out-punched your gear bracket (B+ Loot Goblin):", "At a raid-low <strong>ilvl 56</strong> (3.3 points below raid avg), you beat both <strong>ilvl 62 Aludra (+29.4 DPS)</strong> and <strong>ilvl 58 Los Pants (+37.0 DPS)</strong>—and peaked at <strong>494.8 DPS on Emberseer</strong>."),
                ("Clean bounce-back on the Drakkisath kill:", "Delivered a solid, deathless <strong>307.6 DPS</strong> on Pull 61 while keeping steady 16.3 CPM."),
            ],
            "fixes": [
                ("Bind Cleanse before Zazzik confiscates your Libram (0 dispels = F Utility):", "Paladin <strong>Cleanse removes Magic, Poison, AND Disease</strong> in one button. Logging <strong>0 dispels</strong> across 54 minutes forces your two healers to burn GCDs on trash debuffs."),
                ("Don’t stand in front of Gyth’s breath (28:39 Rend death):", "You were the <strong>only player to die on a boss kill</strong>, eating Melee + <strong>Corrosive Acid Breath</strong> on Rend/Gyth. Stay glued to Gyth’s flank/rear, and keep <strong>Divine Shield</strong> or <strong>Lay on Hands (20m CD in Forever)</strong> ready."),
                ("Maximize WoW Forever Ret rotation &amp; uptime (43.73% active):", "Remember: in Forever 1.60.1, <strong>Judgement does NOT consume your Seal</strong> (no wasted re-sealing GCDs!), <strong>Unsealed Wrath</strong> stores Seal copies on melee hits, and <strong>Consecration</strong> is baseline for trash packs. Push active time from 43.7% toward 50%+."),
            ],
        },
        # 6. Nvek Josben
        {
            "num": 6,
            "name": "Nvek Josben",
            "spec": "Protection Warrior (8/9/34)",
            "role": "TANK",
            "ilvl": "ilvl 58",
            "overall": "C",
            "cats": [
                ("Output vs. Median", "D+", "-34.8% vs 137.79 Tank med"),
                ("Uptime &amp; Execution", "C+", "48.72% act; 0-death Drakk kill"),
                ("Survivability", "B+", "1 death (48:26 Drakk wipe)"),
                ("Utility", "C", "4 interrupts · 1 dispel"),
                ("Loot Goblin", "C", "ilvl 58; honest work, low DPS"),
            ],
            "opener": (
                "“You kept the spire moving, cleared 61 pulls in 54:26, and delivered a spotless <strong>zero-death Drakkisath kill</strong>—so I won’t "
                "repossess your shield! Still, <strong>89.9 DPS (-34.8% below the Forever Tank median)</strong>—including <strong>86.8 DPS on Rend</strong>—means "
                "you’re poking Blackrock warlords with a foam noodle. More Shield Slams, more kicks, faster gold!”"
            ),
            "metrics": [
                ("293.7k Dmg", "89.9 DPS (Solo Tank)"),
                ("137.79 DPS", "Tank Median (n=27,825)"),
                ("<span class='delta-neg'>-34.8%</span>", "ilvl 58 (below 59.30 avg)"),
                ("48.72% · 1D", "18.5 CPM · 48:26 wipe only"),
                ("4 Int · 1 Disp", "1,007 casts · 30k dmg wipe"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("212.4", "best"), ("206.2", ""), ("86.8", "worst"), ("149.9", ""), ("143.0", ""), ("128.8", ""),
                ], "89.9 <span class='sub'>(-34.8%)</span>"),
                ("Tank Note", [
                    ("Clean", ""), ("1 dispel", ""), ("Low DPS", "worst"), ("0 deaths", ""), ("30k taken", "worst"), ("0 deaths!", "best"),
                ], "5/6 Kills <span class='sub'>(1D)</span>"),
            ],
            "boss_note": "Held a 0-death Drakkisath kill (2:14) and 0 trash deaths. Ate 30,039 dmg (21,955 healed) before falling to Cleave at 48:26 on the wipe.",
            "well": [
                ("Zero trash deaths &amp; clean 0-death Drakkisath recovery:", "Solo-tanked 61 pulls at <strong>ilvl 58</strong> with only 1 death all night (the 15% Drakk wipe after absorbing 30,039 damage) and locked down Pull 61 cleanly."),
                ("Solid button tempo (48.72% active, 18.5 CPM):", "Stayed engaged on pulls with 1,007 casts—your issue is ability priority, not standing around."),
            ],
            "fixes": [
                ("Press Shield Slam &amp; Revenge on cooldown to close the -34.8% Tank DPS gap:", "At <strong>89.9 DPS</strong> (and <strong>86.8 on Rend</strong>), you’re leaving huge threat and clear speed behind. In WoW Forever, <strong>Defensive Stance gives +80% threat</strong> and <strong>Thunder Clap works in Defensive Stance</strong>—weave Shield Slam, Revenge, Thunder Clap, and Sunder aggressively."),
                ("Use Shield Bash / Pummel more than 4 times in 61 pulls:", "Four interrupts across an entire UBRS full of Blackrock Summoners, Flameweavers, and Pyromancers puts extra strain on Safto and the Rogues. Kick caster packs to pull them cleanly into melee."),
                ("Lean on Forever’s 15-minute decoupled Shield Wall on Drakkisath:", "In WoW Forever 1.60.1, <strong>Shield Wall has a 15-minute CD</strong> (decoupled from Recklessness/Retaliation), and <strong>Power Word: Shield does NOT starve your Rage</strong>—call for Pill Papa’s pre-shield and pop Shield Wall when Conflagration spikes hit."),
            ],
        },
        # 7. Sylvie Stormrider
        {
            "num": 7,
            "name": "Sylvie Stormrider",
            "spec": "Restoration Druid (5/0/46)",
            "role": "HEALER",
            "ilvl": "ilvl 61",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "C-", "-20.1% HPS; 54.32% overheal!"),
                ("Uptime &amp; Execution", "C-", "11.2 CPM (raid-low!)"),
                ("Survivability", "A-", "1 death (48:31 Drakk wipe)"),
                ("Utility", "B-", "4 dispels (#2 in raid)"),
                ("Loot Goblin", "D+", "ilvl 61 outhealed by ilvl 57!"),
            ],
            "opener": (
                "“Hey! Do you get paid by the gallon to water Blackrock’s flagstones?! You’re wearing the <strong>3rd-highest ilvl in the raid (61)</strong>, "
                "yet you finished <strong>-20.1% below the Resto Druid median</strong>, logged the <strong>lowest CPM in the entire 10-man (11.2)</strong>, "
                "and poured <strong>54.32% of your healing straight into overheal</strong> while ilvl 57 Pill Papa did the heavy lifting on Beast and Drakkisath!”"
            ),
            "metrics": [
                ("488.5k Heal", "149.5 HPS (42.23% raid)"),
                ("187.18 HPS", "Resto Druid (n=19,356)"),
                ("<span class='delta-neg'>-20.1%</span>", "ilvl 61 (#3 highest ilvl!)"),
                ("54.32% OH · 1D", "48.41% act · 11.2 CPM"),
                ("0 Int · 4 Disp", "#2 Dispels · 608 casts"),
            ],
            "boss_rows": [
                ("HPS", [
                    ("446.7", "best"), ("232.3", "best"), ("415.8", "best"), ("389.9", ""), ("297.2", ""), ("327.9", ""),
                ], "149.5 <span class='sub'>(-20.1%)</span>"),
                ("Healer Rank / Note", [
                    ("#1 Heal!", "best"), ("#1 Heal!", "best"), ("#1 Heal!", "best"), ("#2 Heal", ""), ("#2 Heal", ""), ("#2 Heal", ""),
                ], "#2 Overall <span class='sub'>(42.2%)</span>"),
            ],
            "boss_note": "Led heals on Emberseer (446.7), Solakar (232.3), and Rend (415.8), then trailed ilvl 57 Pill Papa on The Beast and both Drakkisath pulls.",
            "well": [
                ("Strong opening half across the first three bosses:", "Out-healed Pill Papa on <strong>Emberseer (446.7 HPS)</strong>, <strong>Solakar (232.3)</strong>, and <strong>Rend (415.8)</strong>."),
                ("Active on dispels &amp; clean trash survival:", "<strong>4 dispels (#2 in raid)</strong> and zero deaths outside the 15% Drakkisath wipe (fell late at 48:31)."),
            ],
            "fixes": [
                ("Cut the 54.32% overheal—stop blanketing topped health bars:", "Yes, WoW Forever’s passive <strong>Bloom</strong> talent procs when Rejuvenation/Regrowth expire naturally on full targets—so some OH is normal—but <strong>54.32% OH</strong> means over half your mana evaporated on 100% HP bars. Save HoTs for active tank/cleave targets and throw Wrath/Moonfire when the raid is full!"),
                ("Fix the raid-low 11.2 CPM &amp; late-raid fade (Beast &amp; Drakk):", "<strong>608 casts in 54:26 (11.2 CPM)</strong> is why ilvl 57 Pill Papa beat you on the hardest bosses. Plant your feet for <strong>Wild Growth</strong> (3s cast, cannot move while casting unless paired with <strong>Nature’s Swiftness</strong>) right as Conflagration/cleave lands."),
                ("Earn that ilvl 61 badge with Cure/Abolish Poison &amp; Remove Curse:", "You had 4 dispels, which is a start—keep <strong>Abolish Poison / Remove Curse</strong> rolling on trash so Pill Papa (who can’t dispel Poison) never has to heal through ticking debuffs."),
            ],
        },
        # 8. Kaze Moonstalker
        {
            "num": 8,
            "name": "Kaze Moonstalker",
            "spec": "Beast Mastery Hunter (31/20/0)",
            "role": "RANGED",
            "ilvl": "ilvl 63",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "B-", "+3.0% overall; strong early"),
                ("Uptime &amp; Execution", "D-", "25.8 DPS on Drakk Kill!!"),
                ("Survivability", "S", "0 deaths (ONLY deathless!)"),
                ("Utility", "D", "0 interrupts · 0 dispels"),
                ("Loot Goblin", "F", "CROWNED LOOT GOBLIN (#1 ilvl)"),
            ],
            "opener": (
                "“STOP THE PRESSES! Ring the Booty Bay alarm! We have our <strong>OFFICIAL LOOT GOBLIN OF THE NIGHT!</strong> You walked in wearing the "
                "<strong>HIGHEST ilvl in the entire 10-man (63!)</strong>, stayed <strong>100% alive</strong> through the whole spire—even Feigning your way "
                "out of the Drakkisath wipe—and then on the actual 2:14 Drakkisath KILL you clocked <strong>TWENTY-FIVE POINT EIGHT (25.8) DPS!!</strong> "
                "Did you shoot him with a wet noodle while picking out your loot?”"
            ),
            "metrics": [
                ("665.0k Dmg", "203.6 DPS (13.06% raid)"),
                ("197.59 DPS", "BM Hunter (n=11,802)"),
                ("<span class='delta-pos'>+3.0%</span>", "ilvl 63 (#1 HIGHEST ilvl!)"),
                ("43.78% · 0D", "19.2 CPM · ONLY 0-death!"),
                ("0 Int · 0 Disp", "1,045 casts · 25.8 Drakk!"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("413.7", ""), ("546.5", "best"), ("487.9", ""), ("464.7", ""), ("217.9", ""), ("25.8", "worst"),
                ], "203.6 <span class='sub'>(+3.0%)</span>"),
                ("Boss Rank / Note", [
                    ("#6 DPS", ""), ("#2 DPS!", "best"), ("#3 DPS", ""), ("#2 DPS!", "best"), ("#6 DPS", ""), ("AFK?! (0D)", "worst"),
                ], "#3 Overall <span class='sub'>(13.1%)</span>"),
            ],
            "boss_note": "Crushed Solakar (546.5) and The Beast (464.7), then mysteriously vanished to 25.8 DPS on the 2:14 Drakkisath kill despite 0 deaths!",
            "well": [
                ("Only deathless player in the entire raid (S Survivability):", "<strong>0 deaths across 61 pulls</strong>—including surviving the 15% Drakkisath wipe when all 9 teammates hit the floor."),
                ("Strong first four bosses:", "Finished <strong>#2 DPS on Solakar (546.5)</strong> and <strong>#2 on The Beast (464.7)</strong>, plus 487.9 on Rend—finishing +3.0% above the all-ilvl BM Hunter median."),
            ],
            "fixes": [
                ("Explain 25.8 DPS on the 2:14 Drakkisath kill (F Loot Goblin!):", "You didn’t die! Whether you forgot to re-summon/send your pet, sat in Feign Death, or kited Drakkisath/adds without firing, <strong>25.8 DPS at ilvl 63</strong> is peak Loot Goblin embezzlement. Even while kiting or repositioning, keep <strong>Auto Shot</strong>, <strong>Summon Hawk</strong> (attacks even when pet is Passive in Forever!), and pet uptime rolling!"),
                ("Push active time from 43.78% to 50%+ on trash &amp; bosses:", "At <strong>ilvl 63</strong>, +3.0% over an all-ilvl median is leaving massive gear value on the floor. Use WoW Forever’s <strong>in-combat Traps (30s shared CD)</strong> on trash packs and keep <strong>Aimed Shot / Multi-Shot</strong> (shared CD in Forever) + <strong>Bestial Wrath</strong> synced."),
                ("Check ammo, pet attack macros, and ranged hit scaling:", "In WoW Forever 1.60.1, pets inherit hit from your <strong>Ranged Hit</strong> and can crit—make sure your pet is actually on the boss after every pull reset!"),
            ],
        },
        # 9. Aludra Vashai
        {
            "num": 9,
            "name": "Aludra Vashai",
            "spec": "Fury Warrior (17/34/0)",
            "role": "MELEE",
            "ilvl": "ilvl 62",
            "overall": "D+",
            "cats": [
                ("Output vs. Median", "D-", "-34.2% vs 223.67; #6 DPS"),
                ("Uptime &amp; Execution", "C-", "50.32% act; #1 CPM (23.1!)"),
                ("Survivability", "B+", "1 death (48:20 Drakk wipe)"),
                ("Utility", "C-", "4 interrupts · 0 dispels"),
                ("Loot Goblin", "F", "CO-LOOT GOBLIN (ilvl 62!)"),
            ],
            "opener": (
                "“CO-LOOT GOBLIN ALERT! Call the Gadgetzan repo crew! You’re strutting around in the <strong>2nd-highest ilvl in the raid (62!)</strong>, "
                "smashing buttons faster than anyone else in the spire (<strong>23.1 CPM — #1 in raid!</strong>), and after peaking at <strong>#1 on Emberseer "
                "(533.3 DPS)</strong> you fell off a cliff to <strong>136.9 and 161.2 DPS on Drakkisath</strong>! An ilvl 56 Ret Paladin beat you by 30 DPS! "
                "That’s a lot of furious cardio for 9.44% of raid damage!”"
            ),
            "metrics": [
                ("480.9k Dmg", "147.2 DPS (9.44% raid)"),
                ("223.67 DPS", "Fury Warrior (n=18,129)"),
                ("<span class='delta-neg'>-34.2%</span>", "ilvl 62 (#2 HIGHEST ilvl!)"),
                ("50.32% · 1D", "23.1 CPM (#1!) · 48:20 wipe"),
                ("4 Int · 0 Disp", "1,258 casts (#1 in raid!)"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("533.3", "best"), ("455.3", ""), ("279.9", ""), ("225.7", ""), ("136.9", "worst"), ("161.2", "worst"),
                ], "147.2 <span class='sub'>(-34.2%)</span>"),
                ("Boss Rank / Note", [
                    ("#1 DPS!", "best"), ("#3 DPS", ""), ("#5 DPS", ""), ("#7 DPS", ""), ("#7 DPS", "worst"), ("#6 DPS", "worst"),
                ], "#6 Overall <span class='sub'>(9.4%)</span>"),
            ],
            "boss_note": "Proved the gear works on Emberseer (#1 at 533.3) and Solakar (455.3), then collapsed on The Beast (225.7) and Drakkisath (136.9 / 161.2).",
            "well": [
                ("Raid-leading tempo &amp; #1 Emberseer burst:", "<strong>#1 CPM in the entire raid (23.1 / 1,258 casts)</strong>, <strong>#2 active time (50.32%)</strong>, and <strong>#1 DPS on Emberseer (533.3)</strong>—zero laziness here."),
                ("Clean trash survival:", "Zero deaths outside the 15% Drakkisath wipe (fell at 48:20 after eating Melee + 2x Conflagration for 11,610 damage taken)."),
            ],
            "fixes": [
                ("Fix the second-half boss collapse (533.3 Emberseer → 161.2 Drakk Kill):", "High CPM with low DPS screams <strong>Rage starvation, wrong stance/off-target downtime, or hitting from the front (Parry/Dodge!)</strong>. Stand behind Drakkisath and The Beast, prioritize <strong>Bloodthirst</strong> + <strong>Whirlwind</strong> on cooldown, and only dump excess Rage on Heroic Strike/Cleave (never try Classic HS-queuing—it’s removed in Forever!)."),
                ("Pop Recklessness separately from Defensive CDs:", "In WoW Forever 1.60.1, <strong>Recklessness, Retaliation, and Shield Wall no longer share a cooldown</strong>—burn <strong>Recklessness</strong> on The Beast or Drakkisath’s Execute phase to erase that -34.2% shortfall!"),
                ("Use Pummel more than 4 times &amp; stop eating double Conflag:", "With baseline <strong>Tactical Mastery</strong> (keep 10 Rage on stance swap), you can Pummel Blackrock casters without bricking your rotation—and back off if Conflagration targets your melee cluster."),
            ],
        },
        # 10. Los Pants
        {
            "num": 10,
            "name": "Los Pants",
            "spec": "Shadow Priest (14/3/34)",
            "role": "RANGED",
            "ilvl": "ilvl 58",
            "overall": "D",
            "cats": [
                ("Output vs. Median", "F", "-37.3% vs 222.69 (last DPS)"),
                ("Uptime &amp; Execution", "D-", "41.28% act (raid-low!)"),
                ("Survivability", "D", "3 deaths (2 on trash!)"),
                ("Utility", "D-", "1 Silence · 0 dispels · VE"),
                ("Loot Goblin", "D-", "ilvl 58; unpaid intern ROI"),
            ],
            "opener": (
                "“Someone check if Los Pants actually zoned into Upper Blackrock Spire! <strong>41.28% active time</strong>—dead last in the raid—and "
                "<strong>139.6 DPS (-37.3% below the Shadow Priest median)</strong>, with <strong>THREE deaths</strong> including two avoidable trash "
                "splats at 9:24 and 35:57! Your Vampiric Embrace healed the party for 33.4k (85.7 HPS on the Drakk kill), which is the only reason "
                "Zazzik isn’t sending you a bill for oxygen!”"
            ),
            "metrics": [
                ("456.0k Dmg", "139.6 DPS (8.95% raid)"),
                ("222.69 DPS", "Shadow Priest (n=10,783)"),
                ("<span class='delta-neg'>-37.3%</span>", "ilvl 58 · +33.4k VE heal"),
                ("41.28% · 3D", "12.6 CPM · 2 trash + 1 wipe"),
                ("1 Int · 0 Disp", "0 Dispel Magic/Disease"),
            ],
            "boss_rows": [
                ("DPS", [
                    ("336.3", ""), ("419.7", "best"), ("301.9", ""), ("279.4", ""), ("226.2", "worst"), ("279.7", ""),
                ], "139.6 <span class='sub'>(-37.3%)</span>"),
                ("VE HPS", [
                    ("2.9", ""), ("11.7", ""), ("67.8", ""), ("29.9", ""), ("25.7", ""), ("85.7", "best"),
                ], "10.2 HPS <span class='sub'>(57.9% OH)</span>"),
            ],
            "boss_note": "Solid 419.7 DPS on Solakar and clutch 85.7 VE HPS on the Drakkisath kill, but raid-low 41.28% active time and 2 trash deaths crushed overall output.",
            "well": [
                ("Meaningful Vampiric Embrace party healing on bosses:", "Contributed <strong>33.4k VE healing</strong> across the run—including <strong>67.8 HPS on Rend</strong> and <strong>85.7 HPS on the Drakkisath kill</strong> (Forever VE heals party for 10% Shadow dmg + 100% self)."),
                ("Stayed alive on all 5 boss kills:", "Zero boss-kill deaths; all three deaths were two trash pulls and the 15% Drakk wipe."),
            ],
            "fixes": [
                ("Fix the raid-low 41.28% active time &amp; 12.6 CPM (F Output):", "You were idle nearly 60% of the clear! Start casting as soon as Nvek establishes threat, stack <strong>Shadow Weaving</strong> (3% Shadow dmg/stack for you in Forever), keep <strong>Shadow Word: Pain</strong> + <strong>Devouring Plague</strong> (universal to all Priests in Forever) rolling, and channel <strong>Improved Mind Flay</strong> (+18/25% tick dmg)."),
                ("Stop dying on trash (9:24 Melee, 35:57 Fire Blast x2):", "Two trash deaths cost you massive uptime and repair copper. Watch threat with <strong>Fade</strong>, pre-shield yourself, and watch <strong>Shadow Word: Death</strong> backlash (30% max HP if the target survives!)."),
                ("Press Dispel Magic &amp; Silence more than once all night:", "You logged <strong>0 dispels</strong> and <strong>1 interrupt</strong> across 61 pulls. <strong>Fear Ward</strong> doesn’t even break Shadowform in WoW Forever, and dropping a quick Silence or Dispel Magic saves the healers tons of mana."),
            ],
        },
    ],
}


def render_ubrs_roster_table(rows):
    out = []
    for name, spec, role, ilvl, stat, intr, disp, deaths, lg_grade, grade in rows:
        rc = ROLE_CLASS[role]
        lgc = grade_class(lg_grade)
        gc = grade_class(grade)
        out.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><span class="sub-spec">{spec}</span></td>
          <td><span class="role-badge {rc}">{role}</span></td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{stat}</td>
          <td class="num">{intr}</td>
          <td class="num">{disp}</td>
          <td class="num">{deaths}</td>
          <td class="center"><span class="grade-pill {lgc}">{lg_grade}</span></td>
          <td class="center"><span class="grade-pill {gc}">{grade}</span></td>
        </tr>""")
    return "\n".join(out)


def render_ledger(rows):
    out = []
    for n, boss, pull, when, dur, res, tcls, note, wipe in rows:
        cls = ' class="wipe-row"' if wipe else ""
        out.append(f"""<tr{cls}>
          <td>{n}</td><td class="left"><strong>{boss}</strong></td><td>{pull}</td><td>{when}</td><td>{dur}</td>
          <td><span class="res-pill {tcls}">{res}</span></td><td class="left">{note}</td></tr>""")
    return "\n".join(out)


def render_boss_table(p):
    heads = ['<th class="lbl">Per-Boss Numbers</th>']
    for key, label, dur, is_wipe in BOSSES:
        wcls = ' class="wipe"' if is_wipe else ""
        heads.append(f'<th{wcls}>{label}<span class="bt-sub">{dur}</span></th>')
    heads.append('<th class="total">Whole Run<span class="bt-sub">vs WCL 50th%</span></th>')
    body = []
    for rlabel, cells, total in p["boss_rows"]:
        tds = [f'<td class="lbl">{rlabel}</td>']
        for idx, (val, flag) in enumerate(cells):
            is_wipe = BOSSES[idx][3]
            cls_list = []
            if is_wipe:
                cls_list.append("wipe")
            if flag == "best":
                cls_list.append("best")
            elif flag == "worst":
                cls_list.append("worst")
            cls_attr = f' class="{" ".join(cls_list)}"' if cls_list else ""
            tds.append(f'<td{cls_attr}>{val}</td>')
        tds.append(f'<td class="total">{total}</td>')
        body.append("<tr>" + "".join(tds) + "</tr>")
    return f"""
        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Per-Boss Numbers — All 6 UBRS Boss Pulls + Whole-Run Median Check</h2>
          <table class="boss-table">
            <thead><tr>{''.join(heads)}</tr></thead>
            <tbody>{''.join(body)}</tbody>
          </table>
          <div class="boss-note">{p['boss_note']}</div>
        </div>"""


def render_player_page(run, p, page_num, total_pages):
    is_last = " last-page" if page_num == total_pages else ""
    rc = ROLE_CLASS[p["role"]]
    ogc = grade_class(p["overall"])
    cats_html = "\n".join(
        f"""<div class="cat-card">
              <div class="cat-name">{cname}</div>
              <div class="cat-pill {grade_class(cgrade)}">{cgrade}</div>
              <div class="cat-note">{cnote}</div>
            </div>"""
        for cname, cgrade, cnote in p["cats"]
    )
    metrics_cells = "\n".join(
        f"""<td><span class="m-big">{big}</span><span class="m-sub">{sub}</span></td>"""
        for big, sub in p["metrics"]
    )
    well_html = "\n".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["well"])
    fixes_html = "\n".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["fixes"])
    return f"""
    <section class="page{is_last}">
      <div class="page-inner">
        <div class="player-header">
          <div class="player-header-left">
            <div class="player-eyebrow">
              <span>{run['eyebrow_run']} · PLAYER AUDIT #{p['num']}</span>
              <span class="role-badge {rc}">{p['role']}</span>
            </div>
            <div class="player-name">{p['name']}</div>
            <div class="player-meta">{p['spec']} &nbsp;·&nbsp; {p['ilvl']} &nbsp;·&nbsp; Audited by Zazzik Wizenblatt</div>
          </div>
          <div class="overall-grade-box {ogc}">
            <span class="og-label">Overall Grade</span>
            <span class="og-val">{p['overall']}</span>
          </div>
        </div>

        <div class="grade-strip">
          {cats_html}
        </div>

        <div class="opener-box">
          <div class="opener-tag">Zazzik Wizenblatt’s Opening Roast</div><br>
          {p['opener']}
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-navy"></span>Whole-Run Numbers &amp; WCL Forever 50th% Benchmark</h2>
          <table class="metrics-table">
            <thead>
              <tr>
                <th>Run Output</th>
                <th>WCL Forever 50th%</th>
                <th>Delta % (ilvl)</th>
                <th>Uptime / OH / Deaths</th>
                <th>Utility (Kicks / Dispels)</th>
              </tr>
            </thead>
            <tbody><tr>{metrics_cells}</tr></tbody>
          </table>
        </div>

        {render_boss_table(p)}

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What They Did Well (Without Bankrupting Us)</h2>
          <ul class="well-list">
            {well_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-red"></span>Biggest Fixes — Zazzik’s Roast (WoW Forever 1.60.1)</h2>
          <ol class="fix-list">
            {fixes_html}
          </ol>
        </div>

        <footer class="page-footer">
          <span>{run['footer_label']}</span>
          <span>Page {page_num} of {total_pages}</span>
        </footer>
      </div>
    </section>
    """


def build_pdf(run):
    total_pages = 1 + len(run["players"])
    cards_html = "\n".join(
        f"""<div class="stat-card {cls}">
              <div class="stat-label">{lbl}</div>
              <div class="stat-val">{val}</div>
              <div class="stat-sub">{sub}</div>
            </div>"""
        for cls, lbl, val, sub in run["summary_cards"]
    )
    player_pages_html = "\n".join(
        render_player_page(run, p, i + 2, total_pages) for i, p in enumerate(run["players"])
    )

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{run['doc_title']}</title>
<style>{base.CSS}{EXTRA_CSS}</style>
</head>
<body>

  <!-- PAGE 1: COVER / GRADED RUN LEDGER -->
  <section class="page cover-page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-banner-left">
          <div class="cover-eyebrow">{run['banner_eyebrow']}</div>
          <div class="cover-title">{run['banner_title']}</div>
          <div class="cover-sub">{run['banner_sub']}</div>
        </div>
        <div class="auditor-stamp">
          <div class="stamp-label">Certified Audit By</div>
          <div class="stamp-name">Zazzik Wizenblatt</div>
          <div class="stamp-role">Senior Raid &amp; Dungeon Auditor · Steamwheedle Cartel</div>
        </div>
      </div>

      <div class="summary-grid">
        {cards_html}
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Zazzik’s Loot Goblin Award — Gear ROI / Freeloader Index</div>
      <div class="goblin-award-box">
        <div class="goblin-card shame">
          <div class="goblin-head">
            <span class="goblin-title">Biggest Gear-Hoarding Freeloaders</span>
            <span class="goblin-badge">Loot Goblin F</span>
          </div>
          <strong>Kaze Moonstalker (ilvl 63, #1 gear — F):</strong> Survived all 61 pulls, barely cleared median (+3.0%), then clocked <strong>25.8 DPS</strong> on the 2:14 Drakkisath kill!<br>
          <strong>Aludra Vashai (ilvl 62, #2 gear — F):</strong> Pressed buttons #1 fastest (23.1 CPM) yet finished <strong>-34.2%</strong> behind ilvl 56 Sirena.<br>
          <strong>Sylvie Stormrider (ilvl 61 — D+):</strong> Outhealed by ilvl 57 Pill Papa while dumping <strong>54.3% overheal</strong>.
        </div>
        <div class="goblin-card value">
          <div class="goblin-head">
            <span class="goblin-title">Best-Value Cartel Contractors</span>
            <span class="goblin-badge">Top ROI</span>
          </div>
          <strong>Gördan Cole (ilvl 60 — S):</strong> Delivered <strong>20.19% of raid damage (+30.0% vs. median)</strong> and #1 DPS on 3 boss pulls.<br>
          <strong>Sorry Apslar (ilvl 58 — A+):</strong> Below-average ilvl, yet #2 overall (+19.8%), #1 on Solakar &amp; Drakk Kill, and #1 dispels (6).<br>
          <strong>Pill Papa (ilvl 57 — A) &amp; Sirena (ilvl 56 — B+):</strong> Budget gear carrying 48.1% of healing &amp; beating ilvl 62 Fury!
        </div>
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>{run['table_title']}</div>
      <table class="roster-table">
        <thead>
          <tr>
            <th>Player &amp; Spec</th>
            <th>Role</th>
            <th class="right">ilvl</th>
            <th>Run Output vs. WCL Forever 50th%</th>
            <th class="right">Int.</th>
            <th class="right">Disp.</th>
            <th class="right">Deaths</th>
            <th class="center">Loot Goblin</th>
            <th class="center">Overall</th>
          </tr>
        </thead>
        <tbody>
          {render_ubrs_roster_table(run['roster_rows'])}
        </tbody>
      </table>

      <div class="benchmark-note">
        <strong>Grading Key (F–S+):</strong>
        <span class="legend-inline">
          <span class="legend-chip g-s">S+ / S / S-</span>
          <span class="legend-chip g-a">A</span>
          <span class="legend-chip g-b">B</span>
          <span class="legend-chip g-c">C</span>
          <span class="legend-chip g-d">D</span>
          <span class="legend-chip g-f">F</span>
        </span>
        &nbsp;<strong>S</strong> = Cartel Hall of Fame; <strong>A</strong> = strong / above median; <strong>B</strong> = solid; <strong>C</strong> = mixed; <strong>D</strong> = leaking gold; <strong>F</strong> = Cartel disaster. <strong>Loot Goblin</strong> grades Gear ROI (S = earned every copper; F = high-ilvl freeloader).
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-red"></span>Boss Ledger — 5 Bosses Killed, 1 Wipe at 15% Drakkisath (61 Pulls Total)</div>
      <table class="ledger-table">
        <thead>
          <tr><th>#</th><th class="left">Boss</th><th>Pull</th><th>Time</th><th>Dur.</th><th>Result</th><th class="left">Zazzik’s Audit Note</th></tr>
        </thead>
        <tbody>
          {render_ledger(run['boss_ledger'])}
        </tbody>
      </table>

      <div class="table-footnote">
        {run['table_footnote']}
      </div>

      <footer class="page-footer">
        <span>{run['footer_label']}</span>
        <span>Page 1 of {total_pages}</span>
      </footer>
    </div>
  </section>

  {player_pages_html}

</body>
</html>
"""
    with open(run["html_path"], "w", encoding="utf-8") as f:
        f.write(full_html)
    cmd = [
        "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={run['pdf_path']}",
        f"file://{run['html_path']}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Chrome failed for {run['pdf_path']}: {res.stderr}")
    print(f"Built {run['pdf_path']} ({os.path.getsize(run['pdf_path']):,} bytes, expected {total_pages} pages)")


if __name__ == "__main__":
    build_pdf(RUN)
