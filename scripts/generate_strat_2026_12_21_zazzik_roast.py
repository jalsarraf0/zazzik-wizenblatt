#!/usr/bin/env python3
"""
Zazzik Wizenblatt graded roast — WoW Forever Stratholme (Undead Side), Mon Dec 21, 2026.
WCL Forever report nMdWzBgwJcm7YTvR ("Verdant UD Strat", fight 1).
Standalone script: reuses CSS, grade badges, and render helpers from
/workspace/generate_zazzik_graded_pdfs.py, and adds a compact Per-Boss Numbers table
plus a cover Boss Ledger. 100% self-contained to this Dec 21 run.
"""
import sys
sys.path.insert(0, "/workspace")

import generate_zazzik_graded_pdfs as base
from generate_zazzik_graded_pdfs import grade_class, ROLE_CLASS, render_roster_table

EXTRA_CSS = """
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
  .boss-note {
    font-size: 6.2pt;
    color: #64748b;
    line-height: 1.28;
  }

  /* Cover Boss Ledger */
  table.ledger-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 6.8pt;
    border: 1px solid #cbd5e1;
    margin-bottom: 6px;
  }
  table.ledger-table thead th {
    background: #0f172a;
    color: #ffffff;
    font-size: 6.1pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    padding: 3.4px 6px;
    text-align: center;
  }
  table.ledger-table thead th.left { text-align: left; }
  table.ledger-table tbody td {
    padding: 3.1px 6px;
    border-bottom: 1px solid #e2e8f0;
    text-align: center;
    vertical-align: middle;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  table.ledger-table tbody td.left { text-align: left; white-space: normal; }
  table.ledger-table tbody tr:nth-child(even) td { background: #f8fafc; }
  table.ledger-table tbody tr.wipe-row td { background: #fef2f2; }
  .res-pill {
    display: inline-block;
    font-size: 5.9pt;
    font-weight: 800;
    padding: 0.5px 5px;
    border-radius: 8px;
    letter-spacing: 0.3px;
  }
"""

BOSSES = [
    # key, short label, duration label
    ("spine", "Stonespine", "0:30"),
    ("ana", "Anastari", "1:38 kill"),
    ("nerub", "Nerub’enkan", "0:29"),
    ("maleki", "Maleki", "0:47"),
    ("barth", "Barthilas", "2:29"),
    ("ram", "Ramstein", "0:13"),
    ("riven", "Rivendare", "1:08"),
]

RUN = {
    "pdf_path": "/workspace/stratholme-2026-12-21-zazzik-roast.pdf",
    "html_path": "/workspace/stratholme-2026-12-21-zazzik-roast.html",
    "doc_title": "Verdant UD Strat — Zazzik Wizenblatt Graded Roast & Audit · Mon, Dec 21, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Verdant UD Strat — Zazzik’s Graded Roast &amp; Audit",
    "banner_sub": "Mon, Dec 21, 2026 (11:13 AM CT) &nbsp;·&nbsp; Stratholme Undead Side &nbsp;·&nbsp; 7/7 Bosses Killed &nbsp;·&nbsp; 1 Wipe &nbsp;·&nbsp; 46:49 &nbsp;·&nbsp; 5&#8209;Man &nbsp;·&nbsp; WCL nMdWzBgwJcm7YTvR (fight=1)",
    "footer_label": "Audited &amp; Signed by Zazzik Wizenblatt, Senior Raid &amp; Dungeon Auditor, Steamwheedle Cartel · Verdant UD Strat (fight=1) · Dec 21, 2026",
    "eyebrow_run": "VERDANT UD STRAT · DEC 21",
    "summary_cards": [
        ("", "Clear Clock", "46:49", "49 pulls · avg ilvl 56.40 · 7/7 bosses"),
        ("accent-green", "Party Damage", "2.20m", "784.0 DPS across the whole run"),
        ("accent-amber", "Party Healing", "566.4k", "201.6 HPS · 23.07% overheal"),
        ("accent-red", "Repair Bill", "5 Deaths · 1 Wipe", "Every player died once · Anastari @ 63%"),
    ],
    "strip_boxes": [
        ("Anastari Wipe (Pull 11)", "4 Deaths in 22s", "tag-red",
         "Baroness sat at <strong>63%</strong> when the party folded: <strong>Sorry 8:03 → Sirena 8:13 → Swipey 8:22 → Pill Papa 8:25</strong>. Re-pull 12 killed her in 1:38."),
        ("WCL Median Reality Check", "0 of 5 Beat 50th%", "tag-mixed",
         "<strong>Pill Papa (-5.3% HPS)</strong> and <strong>Sorry (-13.4%)</strong> came closest; <strong>Swipey -18.1%</strong>, <strong>Nymphia -33.8%</strong> (at the party’s top ilvl 59!), and <strong>Sirena -37.9%</strong> tank DPS."),
        ("Idle Hands Between Pulls", "Nymphia 36.48% Active", "tag-mixed",
         "<strong>Nymphia</strong> (36.48%) and <strong>Swipey</strong> (47.49%) spent more than half the run not casting—while Nymphia’s <strong>318.6 avg boss DPS</strong> shows the damage is there when she actually casts."),
    ],
    "table_title": "5-Player Verdant UD Strat Graded Payroll &amp; WCL Forever Median Audit (fight=1)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue (17/34/0)", "MELEE", "57", "234.7 DPS vs 271.10 <span class='delta-neg'>(-13.4%)</span> · 659.4k", "24", "0", "1", "B-"),
        ("2. Swipey Noswipe", "Balance Druid (38/0/13)", "RANGED", "54", "227.3 DPS vs 277.49 <span class='delta-neg'>(-18.1%)</span> · 638.5k", "0", "18", "1", "C+"),
        ("3. Nymphia Wínd", "Arcane Mage (35/13/3)", "RANGED", "59", "184.6 DPS vs 278.92 <span class='delta-neg'>(-33.8%)</span> · 518.6k", "5", "3", "1", "C-"),
        ("4. Sirena Celese", "Prot Paladin (6/31/14)", "TANK", "56", "130.2 DPS vs 209.79 <span class='delta-neg'>(-37.9%)</span> · 59.3% act.", "0", "3", "1", "C"),
        ("5. Pill Papa", "Holy Priest (22/29/0)", "HEALER", "56", "186.2 HPS vs 196.71 <span class='delta-mid'>(-5.3%)</span> · 21.91% OH", "0", "28", "1", "B+"),
    ],
    "boss_ledger": [
        ("1", "Stonespine", "7", "+4:11", "0:30", "KILL", "tag-kill", "Clean opener — Sorry 617.5 DPS led the party", False),
        ("2", "Baroness Anastari", "11", "+7:30", "1:21", "WIPE @ 63%", "tag-red", "<strong>4 deaths in 22 seconds</strong> (8:03 → 8:25); Sorry opened the collapse", True),
        ("2", "Baroness Anastari", "12", "+11:41", "1:38", "KILL", "tag-kill", "Comeback kill — Swipey topped it at 221.9 DPS", False),
        ("3", "Nerub’enkan", "20", "+17:54", "0:29", "KILL", "tag-kill", "Fastest real boss kill after Ramstein — Sorry 558.3 DPS", False),
        ("4", "Maleki the Pallid", "29", "+26:24", "0:47", "KILL", "tag-kill", "Quiet kill — Sorry 357.1 DPS led", False),
        ("5", "Magistrate Barthilas", "43", "+37:45", "2:29", "KILL", "tag-kill", "Longest boss fight — Nymphia topped it at 400.0 DPS; Pill Papa 397.4 HPS", False),
        ("6", "Ramstein the Gorger", "47", "+43:29", "0:13", "KILL", "tag-kill", "Melted in 13 seconds — Sorry 609.7 DPS", False),
        ("7", "Baron Rivendare", "49", "+45:40", "1:08", "KILL", "tag-kill", "Final boss down — Sorry 424.4, Swipey 386.1 DPS", False),
    ],
    "table_footnote": "Audited Ledger: WCL Forever <strong>nMdWzBgwJcm7YTvR</strong> (“Verdant UD Strat”, <code>fight=1</code>, Stratholme Undead Side, 11:13 AM CT, Mon Dec 21, 2026; 46:49 / 2,809.4s; 49 pulls; 5 deaths; 1 wipe). All 7 boss kills happened inside fight 1. Medians are live 2-week WCL Forever 50th-percentile Stratholme (<code>boss=10329</code>) values for each spec; WCL Forever has no ilvl-bracket filter yet, so they are all-ilvl medians. Tank median is from the Tanks table.",
    "cover_roast": "<strong>Zazzik Wizenblatt’s Verdict:</strong> Seven bosses dead, Rivendare in the dirt, and the Undead Side of Stratholme cleared in <strong>46:49</strong>—fine, Zazzik will stamp “PAID.” But don’t reach for a tip! <strong>Baroness Anastari wiped you at 63%</strong> when four of you hit the floor in 22 seconds, <strong>every single one of you died once</strong>, and <strong>not one of you beat your WCL Forever Stratholme median</strong>. The highest-geared goblin in the room, <strong>Nymphia (ilvl 59), posted -33.8%</strong> while active only 36.48% of the run, and the tank’s <strong>130.2 DPS sat -37.9% below the Protection Paladin median</strong>. Time is money, friends—and you left a pile of both on the cobblestones!",
    "takeaways": [
        ("tk-red", "Audit Finding 1 · The Anastari Collapse", "Wipe at 63% · 4 Deaths in 22s",
         "<strong>Sorry went down first at 8:03</strong> (Shadow Bolt ×2 + melee), then tank <strong>Sirena at 8:13</strong>. With the tank gone, Swipey (8:22) and Pill Papa (8:25) followed. Kick Shadow Bolts and Banshee Wails, and have Sirena’s <strong>Lay on Hands</strong> or <strong>Divine Shield</strong> ready for the spike."),
        ("tk-amber", "Audit Finding 2 · Idle Hands, Empty Purses", "Nymphia 36.48% · Swipey 47.49% Active",
         "Two of three DPS spent more than half the run not casting. Whole-run DPS counts every second of downtime, so <strong>casting through trash and drinking less</strong> is the cheapest DPS upgrade on this invoice."),
        ("tk-green", "Audit Finding 3 · Uneven Utility &amp; Tank Threat", "Sirena 3 Dispels · -37.9% Tank DPS",
         "<strong>Sorry’s 24 interrupts</strong>, <strong>Pill Papa’s 28 dispels</strong>, and <strong>Swipey’s 18 dispels</strong> carried the utility load, but tank <strong>Sirena logged only 3 dispels</strong> despite <strong>Cleanse</strong> covering Magic, Poison, and Disease—and her <strong>130.2 DPS</strong> trails the Protection Paladin median by 37.9%, which is threat left on the table."),
    ],
    "players": [
        # ---------------------------------------------------------------- Sorry
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue (17/34/0)", "ilvl": "ilvl 57", "role": "MELEE",
            "overall": "B-",
            "cats": [
                ("Output vs. Median", "C+", "-13.4% @ ilvl 57"),
                ("Uptime &amp; Pace", "B-", "52.66% active"),
                ("Survivability", "C", "1 death · first in wipe"),
                ("Utility (Kicks/Disp.)", "A", "24 interrupts!"),
                ("Boss Execution", "B", "#1 on 5/7 · 439.4 avg"),
            ],
            "opener": "Listen here, <strong>Sorry Apslar</strong> (Combat Rogue 17/34/0, ilvl 57)—you topped the damage charts at <strong>234.7 DPS (659.4k)</strong> and led the party on <strong>5 of the 7 boss kills</strong>. Cute. But Zazzik doesn’t grade on “tallest goblin in the room”: against the WCL Forever Stratholme Combat Rogue median (<strong>271.10 DPS</strong>) you landed <strong>-13.4% in the red</strong>. Your <strong>24 interrupts</strong> are the shiniest line on your invoice—yet you were also the <strong>FIRST to drop in the Anastari wipe (8:03)</strong>, eating two Shadow Bolts and a melee swing with only 27 healing to your name. On bosses you averaged <strong>439.4 DPS</strong>—nearly double your run number—so the damage is there; the wipe is where the gold leaked.",
            "metrics": [
                ("234.7 DPS", "659.4k damage · #1 in party"),
                ("271.10 DPS", "Combat Rogue (n=15,918)"),
                ("<span class='delta-neg'>-13.4%</span>", "Wearing ilvl 57 gear"),
                ("52.66% Active", "924 casts (19.7/min) · 1 death @ 8:03"),
                ("24 Interrupts", "0 dispels · #1 on 5 of 7 bosses"),
            ],
            "boss_rows": [
                ("DPS", [("617.5", ""), ("124.1", ""), ("558.3", ""), ("357.1", ""), ("384.6", ""), ("609.7", ""), ("424.4", "")],
                 "<strong>234.7</strong> <span class='sub'>vs 271.10</span>"),
                ("Damage", [("19.1k", ""), ("22.4k", ""), ("16.3k", ""), ("17.0k", ""), ("15.6k", ""), ("19.5k", ""), ("28.7k", "")],
                 "<strong>659.4k</strong>"),
                ("Party Rank / Note", [("#1", "best"), ("lowest boss", ""), ("#1", "best"), ("#1", "best"), ("#2", ""), ("#1", "best"), ("#1", "best")],
                 "<span class='delta-neg'>-13.4%</span> <span class='sub'>vs median</span>"),
            ],
            "boss_note": "Anastari column = the 1:38 kill on pull 12. On the pull 11 wipe you died first at 8:03 (Shadow Bolt ×2 + Melee; 5,552 damage taken, 27 healing received). Party rank compares the three DPS + tank on boss DPS.",
            "well": [
                ("Party damage leader at 234.7 DPS (659.4k), #1 on 5 of 7 boss kills:", "Stonespine <strong>617.5</strong>, Nerub’enkan <strong>558.3</strong>, Maleki <strong>357.1</strong>, Ramstein <strong>609.7</strong>, and Rivendare <strong>424.4</strong> DPS—your burst on short fights is real."),
                ("24 interrupts—the most in the party by a mile:", "Kicked <strong>5 Shadow Bolt, 4 Banshee Wail, 7 Soul Tap, 4 Venom Spit, 2 Cripple</strong>, and more. Every stopped cast is healer mana Zazzik didn’t have to pay for."),
                ("Closest DPS to the median among the three damage dealers:", "<strong>-13.4%</strong> beats Swipey (-18.1%) and Nymphia (-33.8%)."),
            ],
            "fixes": [
                ("Stop being the first corpse in the wipe (Anastari, 8:03):", "Two <strong>Shadow Bolts</strong> plus melee put you down before anyone else, and you received just <strong>27 healing</strong>. <strong>Kick</strong> the Shadow Bolt aimed at you, pop <strong>Evasion</strong> when melee stacks up, and use <strong>Vanish</strong> to drop threat if the hits keep coming."),
                ("Close the -13.4% gap with Forever’s free Energy:", "In WoW Forever (1.60.1), <strong>Shank</strong> is an off-hand Energy generator—not a finisher—and it <strong>cleaves with Blade Flurry</strong>, so weave it in on every multi-mob trash pack. Open with <strong>Poised</strong> (next Energy ability costs 10 less out of combat at full Energy), keep <strong>Slice and Dice</strong> up, and use <strong>Adrenaline Rush</strong> on cooldown."),
                ("Stack your weapon buffs and keep Energy flowing on bosses:", "Forever lets <strong>Poisons stack with Sharpening/Weightstones</strong>, and <strong>Expose Armor coexists with Sunder</strong>. Your <strong>124.1 DPS on the Anastari kill</strong> was your worst boss by far—keep <strong>Slice and Dice</strong> rolling, spend <strong>Adrenaline Rush</strong>, and use <strong>Thistle Tea</strong> (its own separate 2-minute cooldown) when Energy runs dry."),
            ],
        },
        # --------------------------------------------------------------- Swipey
        {
            "num": 2, "name": "Swipey Noswipe", "spec": "Balance Druid (38/0/13)", "ilvl": "ilvl 54", "role": "RANGED",
            "overall": "C+",
            "cats": [
                ("Output vs. Median", "C-", "-18.1% @ ilvl 54"),
                ("Uptime &amp; Pace", "C", "47.49% active"),
                ("Survivability", "C", "1 death · wipe"),
                ("Utility (Kicks/Disp.)", "A-", "18 dispels"),
                ("Boss Execution", "B-", "#1 Anastari · 304.8 avg"),
            ],
            "opener": "Well, well, <strong>Swipey Noswipe</strong> (Balance Druid 38/0/13, ilvl 54)—you brought the lowest gear of the three damage dealers and still beat the ilvl 59 mage by <strong>+119.9k damage</strong>! And on Anastari you were the <strong>#1 damage dealer in the party at 221.9 DPS (40.0k)</strong>. Then Zazzik checks the abacus: <strong>227.3 DPS</strong> is <strong>-18.1% below the WCL Forever Balance Druid median (277.49 DPS)</strong>, you were <strong>casting less than half the run (47.49% active)</strong>, you logged <strong>0 interrupts</strong>, and you died in the wipe at 8:22 with <strong>0 healing received</strong>. Decent hustle, friend—but the Cartel doesn’t pay bonuses for “decent.”",
            "metrics": [
                ("227.3 DPS", "638.5k damage · #2 in party"),
                ("277.49 DPS", "Balance Druid (n=6,210)"),
                ("<span class='delta-neg'>-18.1%</span>", "Wearing ilvl 54 gear"),
                ("47.49% Active", "595 casts (12.7/min) · 1 death @ 8:22"),
                ("18 Dispels", "0 interrupts · 3 dispels on Anastari"),
            ],
            "boss_rows": [
                ("DPS", [("327.6", ""), ("221.9", "best"), ("371.6", ""), ("267.0", ""), ("326.9", ""), ("232.6", ""), ("386.1", "")],
                 "<strong>227.3</strong> <span class='sub'>vs 277.49</span>"),
                ("Damage", [("10.1k", ""), ("40.0k", "best"), ("10.8k", ""), ("12.7k", ""), ("13.2k", ""), ("7.4k", ""), ("26.1k", "")],
                 "<strong>638.5k</strong>"),
                ("Party Rank / Note", [("#3", ""), ("#1 in party!", "best"), ("#3", ""), ("#2", ""), ("#3", ""), ("#3", ""), ("#2", "")],
                 "<span class='delta-neg'>-18.1%</span> <span class='sub'>vs median</span>"),
            ],
            "boss_note": "Anastari column = the 1:38 kill on pull 12, where you led the whole party (221.9 DPS, 40.0k) and landed 3 of your 18 dispels. In the pull 11 wipe you died at 8:22 (Melee ×2 + Cleave; 5,272 damage taken, 0 healing received).",
            "well": [
                ("#1 damage on Anastari (221.9 DPS, 40.0k) plus 3 dispels on that fight:", "Your best boss, and proof the Moonkin can hang when the fight runs long enough."),
                ("18 dispels—second only to Pill Papa:", "Cleared <strong>7 Venom Spit, 6 Piercing Shadow, 3 Banshee Curse, 1 Deadly Poison IV, 1 Slowing Poison</strong>. Curses and poisons are exactly the Druid’s job (<strong>Remove Curse</strong>, <strong>Cure/Abolish Poison</strong>)."),
                ("Out-damaged the party’s highest-geared player:", "<strong>638.5k vs Nymphia’s 518.6k</strong>, despite wearing ilvl 54 against her ilvl 59."),
            ],
            "fixes": [
                ("Cast more than half the time! 47.49% active is leaking gold:", "Whole-run DPS counts every idle second. Start casting as the tank pulls, keep <strong>Moonfire</strong> rolling, and cut the downtime between packs—raising active time is your fastest route to the 277.49 median."),
                ("Play the Forever Balance kit fully:", "The Nov 25 Balance rework brought <strong>Starlight Wrath</strong>, <strong>Moon and Stars</strong>, <strong>Dreamstate</strong>, and <strong>Wrath crits on Eclipse</strong>, and <strong>Moonkin Form</strong> adds <strong>+10% Arcane &amp; Nature damage</strong>—stay in form and keep your nukes on cooldown. Put <strong>Faerie Fire</strong> on bosses for the party."),
                ("Don’t die unhealed—use your own kit (8:22, 0 healing received):", "When the tank fell at 8:13 the melee came to you. Heal yourself and pop <strong>Barkskin</strong>, or <strong>Innervate</strong> the healer. A Druid has the tools to save itself—use them before the melee finishes the job."),
            ],
        },
        # -------------------------------------------------------------- Nymphia
        {
            "num": 3, "name": "Nymphia Wínd", "spec": "Arcane Mage (35/13/3)", "ilvl": "ilvl 59", "role": "RANGED",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "D", "-33.8% @ ilvl 59"),
                ("Uptime &amp; Pace", "D", "36.48% active · lowest"),
                ("Survivability", "D+", "1 death · trash @ 1:03"),
                ("Utility (Kicks/Disp.)", "B-", "5 int · 3 dispels"),
                ("Boss Execution", "B-", "#1 Barthilas · 318.6 avg"),
            ],
            "opener": "Oh, <strong>Nymphia Wínd</strong> (Arcane Mage 35/13/3)—you walked into Stratholme wearing the <strong>best gear in the party (ilvl 59)</strong> and walked out with the <strong>lowest DPS of all three damage dealers: 184.6 DPS (518.6k)</strong>! That’s a jaw-dropping <strong>-33.8% below the WCL Forever Arcane Mage median (278.92 DPS)</strong>, and you were <strong>active only 36.48%</strong> of the run—the lowest of any DPS here. You were also the <strong>only player to die outside the Anastari wipe</strong>, face-planting on an early trash pull at <strong>1:03</strong>. Credit where due: you topped Barthilas (400.0 DPS) and threw 5 Counterspell interrupts. But the best-dressed goblin in the room should not be last on the ledger!",
            "metrics": [
                ("184.6 DPS", "518.6k damage · #3 of 3 DPS"),
                ("278.92 DPS", "Arcane Mage (n=13,442)"),
                ("<span class='delta-neg'>-33.8%</span>", "Wearing ilvl 59 (party best)"),
                ("36.48% Active", "902 casts (19.3/min) · 1 death @ 1:03"),
                ("5 Int · 3 Dispels", "Counterspell + Decurse utility"),
            ],
            "boss_rows": [
                ("DPS", [("449.9", ""), ("147.3", ""), ("444.6", ""), ("226.7", ""), ("400.0", "best"), ("268.9", ""), ("292.7", "")],
                 "<strong>184.6</strong> <span class='sub'>vs 278.92</span>"),
                ("Damage", [("13.9k", ""), ("26.5k", ""), ("13.0k", ""), ("10.8k", ""), ("16.2k", "best"), ("8.6k", ""), ("19.8k", "")],
                 "<strong>518.6k</strong>"),
                ("Party Rank / Note", [("#2", ""), ("#2", ""), ("#2", ""), ("#3", ""), ("#1 in party!", "best"), ("#2", ""), ("#3", "")],
                 "<span class='delta-neg'>-33.8%</span> <span class='sub'>vs median</span>"),
            ],
            "boss_note": "Anastari column = the 1:38 kill on pull 12. Your boss DPS (227–450 on most kills) is far above your 184.6 whole-run DPS, which points to heavy downtime between pulls. You died at 1:03 on an early trash pull (Melee ×3; 10,140 damage taken, 5,258 healing received).",
            "well": [
                ("#1 damage on Magistrate Barthilas (400.0 DPS, 16.2k):", "The longest boss fight of the run (2:29), and you led it—your single-target Arcane burst works when you keep casting."),
                ("5 interrupts and 3 dispels:", "<strong>Counterspell</strong> stopped 2 Shadow Bolt, 1 Banshee Wail, 1 Frostbolt, and 1 Stonespine cast, and you cleared 3 Piercing Shadow."),
                ("Strong short-boss burst:", "<strong>449.9 DPS on Stonespine</strong> and <strong>444.6 on Nerub’enkan</strong>, both second in the party."),
            ],
            "fixes": [
                ("36.48% active is the whole problem—start casting on the pull:", "Your boss DPS shows the damage is there; the run DPS collapses because nearly two-thirds of the clock had you idle. Pre-position, drink in shorter sips, and open on every pack the moment Sirena tags it."),
                ("Run the Forever Arcane rotation:", "In WoW Forever (1.60.1), <strong>Arcane Blast</strong> is a 1.5s cast that stacks up to 4 times (18s), each stack adding spell damage equal to <strong>12% of Intellect</strong> (at higher mana cost). Keep stacks rolling on bosses and spend <strong>Arcane Power</strong> on the long fights like Barthilas."),
                ("Stop dying to trash melee (1:03, Melee ×3):", "You took <strong>10,140 damage</strong> on that pull. Stay at max range behind the tank, use <strong>Frost Nova</strong> to peel, and pop <strong>Ice Barrier</strong> or <strong>Blink</strong> away before three melee swings stack up."),
            ],
        },
        # --------------------------------------------------------------- Sirena
        {
            "num": 4, "name": "Sirena Celese", "spec": "Protection Paladin (6/31/14)", "ilvl": "ilvl 56", "role": "TANK",
            "overall": "C",
            "cats": [
                ("Threat &amp; Tank Damage", "D", "-37.9% @ ilvl 56"),
                ("Uptime &amp; Pace", "B", "59.30% active · 46:49"),
                ("Survivability", "C-", "Died 2nd in wipe"),
                ("Utility (Dispels)", "C", "3 dispels"),
                ("Boss Execution", "C", "154.5 boss avg DPS"),
            ],
            "opener": "Alright, <strong>Sirena Celese</strong> (Protection Paladin 6/31/14, ilvl 56)—you drove the party through <strong>49 pulls and all 7 bosses in 46:49</strong>, with the highest active time of anyone but the healer (<strong>59.30%</strong>). Zazzik respects a tank who keeps the cart moving. But when <strong>Baroness Anastari</strong> was still at <strong>63%</strong>, you hit the floor at <strong>8:13</strong>—just 10 seconds after Sorry—and the rest of the party followed like coins down a drain. Your <strong>130.2 DPS</strong> sits <strong>-37.9% below the WCL Forever Protection Paladin median (209.79 DPS)</strong>, you logged a measly <strong>3 dispels</strong> while <strong>Cleanse</strong> handles Magic, Poison, AND Disease. A tank who won’t press Cleanse is leaving healer mana on the table!",
            "metrics": [
                ("130.2 DPS", "365.8k damage · 29.9k self/off-healing"),
                ("209.79 DPS", "Prot Paladin, Tanks (n=22,313)"),
                ("<span class='delta-neg'>-37.9%</span>", "Wearing ilvl 56 gear"),
                ("59.30% Active", "758 casts (16.2/min) · 1 death @ 8:13"),
                ("3 Dispels", "0 interrupts · Cleanse under-used"),
            ],
            "boss_rows": [
                ("DPS", [("248.8", ""), ("68.5", ""), ("159.2", ""), ("101.5", ""), ("165.8", ""), ("130.8", ""), ("206.6", "")],
                 "<strong>130.2</strong> <span class='sub'>vs 209.79</span>"),
                ("Damage", [("7.7k", ""), ("12.3k", ""), ("—", ""), ("—", ""), ("—", ""), ("—", ""), ("14.0k", "")],
                 "<strong>365.8k</strong>"),
                ("HPS", [("12.7", ""), ("4.5", ""), ("14.9", ""), ("4.8", ""), ("12.8", ""), ("8.5", ""), ("25.5", "")],
                 "<strong>10.6</strong> <span class='sub'>29.9k total</span>"),
            ],
            "boss_note": "Anastari column = the 1:38 kill on pull 12. In the pull 11 wipe you died second, at 8:13 (Banshee Wail + Melee ×2; 7,472 damage taken, 796 healing received); Swipey (8:22) and Pill Papa (8:25) fell after you. “—” = per-boss damage total not itemized in the extracted data. Tank median is from the WCL Forever Tanks table.",
            "well": [
                ("Led 49 pulls to a 7/7 clear in 46:49:", "Every boss in the Undead Side died, and the only wipe was recovered on the very next pull."),
                ("59.30% active—best of the four non-healers:", "Kept the pace up between packs instead of parking the party."),
                ("29.9k self/off-healing (10.6 HPS):", "Topped out at <strong>25.5 HPS on Rivendare</strong>, easing Pill Papa’s load on the final boss."),
            ],
            "fixes": [
                ("Survive the spike—don’t be the second corpse (Anastari, 8:13):", "<strong>Banshee Wail + Melee ×2</strong> dropped you, and only <strong>796 healing</strong> reached you. Call for kicks on <strong>Banshee Wail</strong>, and use <strong>Lay on Hands</strong> (a <strong>20-minute cooldown</strong> in Forever) on yourself or <strong>Divine Shield</strong> before you hit zero."),
                ("Hold threat the Forever way and push tank damage toward 209.79:", "<strong>Righteous Fury</strong> gives <strong>+80% all threat</strong> (+90% extra from Holy), and <strong>Seal of Fury</strong>’s Judgement <strong>taunts from 10 yards</strong> while converting 100% of its damage into an absorb. Keep <strong>Consecration</strong> (baseline, hits the first 4 enemies) and <strong>Holy Strike</strong> rolling, and remember <strong>Judgement no longer consumes your Seal</strong>."),
                ("Press Cleanse more than 3 times in 47 minutes:", "<strong>Cleanse</strong> removes Magic, Poison, and Disease. Pill Papa can’t touch poisons and Swipey can’t touch Magic or Disease—so every poison or disease you lift is one less problem for them. And no, there’s no <strong>Blessing of Salvation</strong> in Forever, so threat is on you."),
            ],
        },
        # ------------------------------------------------------------ Pill Papa
        {
            "num": 5, "name": "Pill Papa", "spec": "Holy Priest (22/29/0)", "ilvl": "ilvl 56", "role": "HEALER",
            "overall": "B+",
            "cats": [
                ("Output vs. Median", "B+", "-5.3% HPS @ ilvl 56"),
                ("Uptime &amp; Efficiency", "A-", "71.88% act · 21.91% OH"),
                ("Survivability", "C", "1 death · last in wipe"),
                ("Utility (Dispels)", "A", "28 dispels!"),
                ("Boss Execution", "B+", "239.5 boss avg HPS"),
            ],
            "opener": "Well, <strong>Pill Papa</strong> (Holy Priest 22/29/0, ilvl 56)—you’re the closest thing to a good investment in this crew! Solo-healing <strong>523.1k (186.2 HPS)</strong> puts you just <strong>-5.3% shy of the WCL Forever Holy Priest median (196.71 HPS)</strong>, with a tidy <strong>21.91% overheal</strong>, <strong>71.88% active time</strong>, and a party-best <strong>28 dispels</strong>. But Zazzik saw the Anastari wipe: when the tank dropped at 8:13, you kept the others up for a few seconds and then went down <strong>last at 8:25</strong> to three melee swings. Last to die is still dead, friend—and your boss healing averaged <strong>239.5 HPS</strong>, so the output is there when the damage spikes; the question is surviving the spike yourself.",
            "metrics": [
                ("186.2 HPS", "523.1k healing · 7.2 DPS (20.2k)"),
                ("196.71 HPS", "Holy Priest (n=19,633)"),
                ("<span class='delta-mid'>-5.3%</span>", "Wearing ilvl 56 gear"),
                ("71.88% Active", "21.91% OH · 701 casts · 1 death @ 8:25"),
                ("28 Dispels", "0 interrupts · 4 dispels on Anastari"),
            ],
            "boss_rows": [
                ("HPS", [("301.1", ""), ("125.2", ""), ("139.1", ""), ("79.2", ""), ("397.4", "best"), ("255.8", ""), ("378.8", "")],
                 "<strong>186.2</strong> <span class='sub'>vs 196.71</span>"),
                ("Healing", [("9.3k", ""), ("22.6k", ""), ("—", ""), ("—", ""), ("16.1k", ""), ("8.2k", ""), ("25.6k", "")],
                 "<strong>523.1k</strong>"),
                ("DPS", [("—", ""), ("1.1", ""), ("42.3", ""), ("18.0", ""), ("17.3", ""), ("14.8", ""), ("27.3", "")],
                 "<strong>7.2</strong> <span class='sub'>20.2k dmg</span>"),
            ],
            "boss_note": "Anastari column = the 1:38 kill on pull 12; you landed 4 of your 28 dispels on Anastari. In the pull 11 wipe you were the last to die, at 8:25 (Melee ×3; 6,918 damage taken, 1,154 healing received). “—” = not itemized in the extracted data.",
            "well": [
                ("Within 5.3% of the Holy Priest HPS median (186.2 vs 196.71):", "The smallest gap to median of anyone in the party."),
                ("28 dispels—the most in the party:", "Cleared <strong>13 Ghoul Plague, 5 Soul Tap, 4 Silence, 3 Cripple, 2 Cadaver Worms, 1 Maggot Slime</strong>, including 4 on Anastari."),
                ("Efficient healing: 21.91% overheal and 71.88% active:", "Below the party’s 23.07% overheal and far less waste than a healer who blankets full bars; you also chipped in <strong>42.3 DPS on Nerub’enkan</strong>."),
            ],
            "fixes": [
                ("Plan for the tank dropping (Anastari wipe, 8:25):", "After Sirena fell at 8:13 you lasted 12 more seconds. Keep a <strong>Power Word: Shield</strong> on yourself when melee turn on you, and use <strong>Psychic Scream</strong> or <strong>Fade</strong> to buy the seconds you need."),
                ("Use the Forever Holy kit on heavy boss damage:", "<strong>Prayer of Mending</strong> is the Holy capstone in WoW Forever, <strong>Renew</strong> stacks, and <strong>Prayer of Healing</strong> heals the target’s party. On Barthilas (397.4 HPS) and Rivendare (378.8 HPS) those tools keep the group stable through spikes."),
                ("Remember your dispel limits and pace your mana:", "Priests <strong>cannot dispel Poison</strong>—leave poisons to Swipey (Cure/Abolish Poison) and Sirena (Cleanse). Your lowest boss healing, <strong>79.2 HPS on Maleki</strong> and <strong>125.2 on Anastari</strong>, is where mana pacing and pre-shielding matter most."),
            ],
        },
    ],
}


def render_boss_table(p):
    heads = ['<th class="lbl">Per-Boss Numbers</th>']
    for key, label, dur in BOSSES:
        heads.append(f'<th>{label}<span class="bt-sub">{dur}</span></th>')
    heads.append('<th class="total">Whole Run<span class="bt-sub">vs WCL 50th%</span></th>')
    body = []
    for rlabel, cells, total in p["boss_rows"]:
        tds = [f'<td class="lbl">{rlabel}</td>']
        for val, flag in cells:
            cls = "best" if flag == "best" else ""
            tds.append(f'<td class="{cls}">{val}</td>')
        tds.append(f'<td class="total">{total}</td>')
        body.append("<tr>" + "".join(tds) + "</tr>")
    return f"""
        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Per-Boss Numbers — All 7 Stratholme Bosses + Whole-Run Median Check</h2>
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


def render_ledger(rows):
    out = []
    for n, boss, pull, when, dur, res, tcls, note, wipe in rows:
        cls = ' class="wipe-row"' if wipe else ""
        out.append(f"""<tr{cls}>
          <td>{n}</td><td class="left"><strong>{boss}</strong></td><td>{pull}</td><td>{when}</td><td>{dur}</td>
          <td><span class="res-pill {tcls}">{res}</span></td><td class="left">{note}</td></tr>""")
    return "\n".join(out)


def build_pdf(run):
    import os, subprocess
    total_pages = 1 + len(run["players"])
    cards_html = "\n".join(
        f"""<div class="stat-card {cls}">
              <div class="stat-label">{lbl}</div>
              <div class="stat-val">{val}</div>
              <div class="stat-sub">{sub}</div>
            </div>"""
        for cls, lbl, val, sub in run["summary_cards"]
    )
    strip_html = "\n".join(
        f"""<div class="enc-box">
              <div class="enc-head">
                <span class="enc-name">{name}</span>
                <span class="enc-tag {tcls}">{tag}</span>
              </div>
              <div class="enc-desc">{desc}</div>
            </div>"""
        for name, tag, tcls, desc in run["strip_boxes"]
    )
    takeaways_html = "\n".join(
        f"""<div class="takeaway-card {cls}">
              <div class="tk-num">{num}</div>
              <div class="tk-title">{title}</div>
              <div class="tk-body">{body}</div>
            </div>"""
        for cls, num, title, body in run["takeaways"]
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
  <section class="page">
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

      <div class="encounter-strip">
        {strip_html}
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
            <th class="center">Grade</th>
          </tr>
        </thead>
        <tbody>
          {render_roster_table(run['roster_rows'])}
        </tbody>
      </table>

      <div class="benchmark-note">
        <strong>Grading Key (F–S+ Scale):</strong>
        <span class="legend-inline">
          <span class="legend-chip g-s">S+ / S / S-</span>
          <span class="legend-chip g-a">A</span>
          <span class="legend-chip g-b">B</span>
          <span class="legend-chip g-c">C</span>
          <span class="legend-chip g-d">D</span>
          <span class="legend-chip g-f">F</span>
        </span>
        &nbsp;<strong>S+/S/S-</strong> = Cartel Hall of Fame (crushing WCL median + spotless execution); <strong>A</strong> = strong / above median; <strong>B</strong> = solid / near median; <strong>C</strong> = passable / mixed; <strong>D</strong> = below par / leaking gold; <strong>F</strong> = Cartel disaster. Benchmarks are verified 2-week WCL Forever 50th% Stratholme medians across all ilvls (no ilvl-bracket filter yet); each player’s ilvl is noted alongside their delta.
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-red"></span>Boss Ledger — 7 Bosses Killed, 1 Wipe (All Inside Fight 1)</div>
      <table class="ledger-table">
        <thead>
          <tr><th>#</th><th class="left">Boss</th><th>Pull</th><th>Time</th><th>Duration</th><th>Result</th><th class="left">Zazzik’s Note</th></tr>
        </thead>
        <tbody>
          {render_ledger(run['boss_ledger'])}
        </tbody>
      </table>

      <div class="table-footnote">
        {run['table_footnote']}
      </div>

      <div class="cover-roast-box">
        {run['cover_roast']}
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Three Cartel Auditor Takeaways (Stop Burning Time &amp; Copper!)</div>
      <div class="takeaways-grid">
        {takeaways_html}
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
