import os
import subprocess

ROLE_CLASS = {
    "TANK": "badge-tank",
    "MELEE": "badge-melee",
    "RANGED": "badge-ranged",
    "HEALER": "badge-healer",
}

CSS = """
  @page {
    size: letter;
    margin: 0;
  }
  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    background: #ffffff;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
    font-size: 9.2pt;
    line-height: 1.4;
  }

  .page {
    width: 8.5in;
    height: 11in;
    padding: 0.38in 0.44in 0.32in 0.44in;
    page-break-after: always;
    break-after: page;
    position: relative;
    overflow: hidden;
    background: #ffffff;
  }
  .page.last-page {
    page-break-after: auto;
    break-after: auto;
  }
  .page-inner {
    height: 100%;
    display: flex;
    flex-direction: column;
    position: relative;
  }

  /* Cover Page */
  .cover-banner {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
    color: #ffffff;
    border-radius: 8px;
    padding: 14px 18px 13px 18px;
    margin-bottom: 10px;
  }
  .cover-eyebrow {
    font-size: 7.2pt;
    letter-spacing: 1.25px;
    text-transform: uppercase;
    color: #93c5fd;
    font-weight: 600;
    margin-bottom: 3px;
  }
  .cover-title {
    font-size: 14.4pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    line-height: 1.16;
    margin-bottom: 3px;
  }
  .cover-sub {
    font-size: 7.9pt;
    color: #cbd5e1;
  }

  .summary-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 9px;
  }
  .stat-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1e3a5f;
    border-radius: 6px;
    padding: 7px 9px;
  }
  .stat-card.accent-green { border-top-color: #059669; }
  .stat-card.accent-amber { border-top-color: #d97706; }
  .stat-card.accent-red { border-top-color: #dc2626; }
  .stat-label {
    font-size: 6.6pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #64748b;
    font-weight: 700;
    margin-bottom: 2px;
  }
  .stat-val {
    font-size: 12.2pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }
  .stat-sub {
    font-size: 6.95pt;
    color: #475569;
    margin-top: 2px;
  }

  .encounter-strip {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 10px;
  }
  .enc-box {
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 7px 9px;
    background: #ffffff;
  }
  .enc-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 4px;
    margin-bottom: 3px;
  }
  .enc-name {
    font-size: 8.0pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }
  .enc-tag {
    font-size: 6.1pt;
    font-weight: 700;
    padding: 1px 5.5px;
    border-radius: 10px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }
  .tag-kill { background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }
  .tag-mixed { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
  .tag-red { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
  .enc-desc {
    font-size: 7.1pt;
    color: #475569;
    line-height: 1.32;
  }

  .cover-sec-title {
    font-size: 8.9pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    margin-bottom: 5px;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  table.roster-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 7.4pt;
    margin-bottom: 4.5px;
    border: 1px solid #cbd5e1;
  }
  table.roster-table.compact {
    font-size: 7.25pt;
  }
  table.roster-table thead th {
    background: #0f172a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 4.5px 6px;
    font-size: 6.6pt;
    text-transform: uppercase;
    letter-spacing: 0.35px;
  }
  table.roster-table thead th.num { text-align: right; }
  table.roster-table tbody td {
    padding: 5.5px 6px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: middle;
  }
  table.roster-table.compact tbody td {
    padding: 3.4px 5.5px;
  }
  table.roster-table tbody tr:nth-child(even) {
    background: #f8fafc;
  }
  table.roster-table td.num {
    text-align: right;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  table.roster-table td.col-name { line-height: 1.16; }
  .sub-spec {
    font-size: 6.45pt;
    color: #64748b;
  }
  .col-stat {
    font-weight: 600;
    color: #1e293b;
    white-space: nowrap;
  }
  .table-footnote {
    font-size: 6.7pt;
    color: #64748b;
    margin-bottom: 10px;
    line-height: 1.3;
  }

  .cover-roast-box {
    background: #f1f5f9;
    border-left: 4px solid #1e3a5f;
    border-radius: 0 6px 6px 0;
    padding: 8px 11px;
    font-size: 8.1pt;
    line-height: 1.38;
    color: #0f172a;
    margin-bottom: 10px;
  }

  .takeaways-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
  }
  .takeaway-card {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3.5px solid #d97706;
    border-radius: 6px;
    padding: 7.5px 9px;
  }
  .takeaway-card.tk-red {
    background: #fef2f2;
    border-color: #fecaca;
    border-left-color: #dc2626;
  }
  .takeaway-card.tk-navy {
    background: #f1f5f9;
    border-color: #cbd5e1;
    border-left-color: #1e3a5f;
  }
  .takeaway-card.tk-green {
    background: #ecfdf5;
    border-color: #a7f3d0;
    border-left-color: #059669;
  }
  .tk-num {
    font-size: 6.45pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #92400e;
    margin-bottom: 2px;
  }
  .tk-red .tk-num { color: #991b1b; }
  .tk-navy .tk-num { color: #1e3a5f; }
  .tk-green .tk-num { color: #065f46; }
  .tk-title {
    font-size: 8.1pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 3px;
    line-height: 1.18;
  }
  .tk-body {
    font-size: 7.2pt;
    color: #334155;
    line-height: 1.32;
  }

  /* Role Pills */
  .role-pill {
    display: inline-block;
    font-size: 6.1pt;
    font-weight: 800;
    letter-spacing: 0.4px;
    padding: 1.5px 5.5px;
    border-radius: 10px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  .badge-tank { background: #dbeafe; color: #1e3a8a; border: 1px solid #93c5fd; }
  .badge-melee { background: #ffedd5; color: #9a3412; border: 1px solid #fdba74; }
  .badge-ranged { background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }
  .badge-healer { background: #ccfbf1; color: #115e59; border: 1px solid #5eead4; }

  /* Individual Player Pages */
  .player-header {
    border-bottom: 2px solid #0f172a;
    padding-bottom: 8px;
    margin-bottom: 10px;
  }
  .ph-eyebrow {
    font-size: 6.8pt;
    font-weight: 700;
    letter-spacing: 1px;
    color: #64748b;
    text-transform: uppercase;
    margin-bottom: 2px;
  }
  .ph-title-row {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 2px;
  }
  .ph-title-row h1 {
    font-size: 17.5pt;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.4px;
    line-height: 1.1;
  }
  .ph-meta {
    font-size: 8.3pt;
    color: #475569;
    margin-bottom: 7px;
  }

  .kpi-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }
  .kpi-tile {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 5.5px 8px;
  }
  .kpi-label {
    font-size: 6.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    color: #64748b;
  }
  .kpi-val {
    font-size: 11.6pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.16;
  }
  .kpi-sub {
    font-size: 6.85pt;
    color: #475569;
  }

  .opener-box {
    background: #f1f5f9;
    border-left: 4px solid #1e3a5f;
    border-radius: 0 6px 6px 0;
    padding: 9px 12px;
    font-size: 8.75pt;
    line-height: 1.42;
    color: #0f172a;
    margin-bottom: 12px;
  }

  .section {
    margin-bottom: 12px;
  }
  .sec-title {
    font-size: 9.3pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    display: flex;
    align-items: center;
    gap: 7px;
    margin-bottom: 6px;
    padding-bottom: 2.5px;
    border-bottom: 1px solid #e2e8f0;
  }
  .sec-bar {
    display: inline-block;
    width: 4px;
    height: 12.5px;
    border-radius: 2px;
  }
  .bar-navy { background: #1e3a5f; }
  .bar-emerald { background: #059669; }
  .bar-amber { background: #d97706; }

  ul.boss-list, ul.well-list {
    list-style: none;
    padding-left: 0;
  }
  ul.boss-list li {
    position: relative;
    padding-left: 11px;
    margin-bottom: 6px;
    font-size: 8.45pt;
    line-height: 1.4;
    color: #1e293b;
  }
  ul.boss-list li::before {
    content: "▪";
    position: absolute;
    left: 0;
    top: 0;
    color: #1e3a5f;
    font-weight: 700;
  }
  ul.well-list li {
    position: relative;
    padding-left: 13px;
    margin-bottom: 6px;
    font-size: 8.45pt;
    line-height: 1.4;
    color: #1e293b;
  }
  ul.well-list li::before {
    content: "✓";
    position: absolute;
    left: 0;
    top: 0;
    color: #059669;
    font-weight: 800;
  }
  .lead { font-weight: 700; color: #0f172a; }
  .lead-well { font-weight: 700; color: #065f46; }
  .lead-fix { font-weight: 700; color: #9a3412; }

  ol.fix-list {
    list-style: none;
    padding-left: 0;
  }
  ol.fix-list li {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    margin-bottom: 6.5px;
    font-size: 8.45pt;
    line-height: 1.4;
    color: #1e293b;
  }
  .fix-num {
    flex-shrink: 0;
    width: 17px;
    height: 17px;
    border-radius: 50%;
    background: #1e3a5f;
    color: #ffffff;
    font-size: 7.2pt;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 1px;
  }
  .fix-body {
    flex: 1;
  }

  .page-footer {
    margin-top: auto;
    padding-top: 5px;
    border-top: 1px solid #cbd5e1;
    display: flex;
    justify-content: space-between;
    font-size: 6.8pt;
    color: #64748b;
  }
"""


# ==============================================================================
# RUN 1: UPPER BLACKROCK SPIRE (fight=3) — 11 PAGES (Cover + 10 Players)
# Strictly UBRS only! Zero mentions of Stratholme anywhere.
# ==============================================================================
UBRS_RUN = {
    "pdf_path": "/workspace/ubrs-2026-12-20-goblin-roast.pdf",
    "html_path": "/workspace/ubrs-2026-12-20-goblin-roast.html",
    "doc_title": "Upper Blackrock Spire — Goblin Roast & Cartel Audit · Sunday, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Upper Blackrock Spire — Goblin Roast & Cartel Audit · Sun, Dec 20, 2026",
    "banner_sub": "“Time is money, friend!” &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 1:02:02 Logged (6:50 PM CT) &nbsp;·&nbsp; 10-Man Raid &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=3)",
    "footer_label": "Steamwheedle Cartel Audit · Upper Blackrock Spire (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL b4NjtX6WRhDmQZAY (fight=3)",
    "eyebrow_run": "UPPER BLACKROCK SPIRE",
    "compact_table": True,
    "summary_cards": [
        ("accent-green", "Dungeon Payout", "Full Clear", "0 wipes · 1:02:02 (6:50 PM CT)"),
        ("", "Total Damage", "4.91m", "1,318.6 DPS · 10-man squad"),
        ("", "Healer Output", "1.17m", "Sjock 614.4k + Sylvie 555.5k"),
        ("accent-red", "Repair Bill", "27 Deaths", "16 Melee · 3 Conflag · 2 MS"),
    ],
    "strip_boxes": [
        ("Clock & Tempo", "1:02:02 · 0 Wipes", "tag-mixed",
         "Cleared Blackrock Spire without a single wipe, led by <strong>Sorry Apslar (232.4 DPS)</strong> and <strong>Kaze Moonstalker (211.3 DPS)</strong>—but low DPS active rates (31%–40%) left minutes on the floor."),
        ("Blacksmith’s Jackpot", "27 Deaths", "tag-red",
         "Every single player died at least once! <strong>16 of 27 deaths were pure Melee</strong>, plus <strong>3 Conflagrations</strong>, <strong>2 Mortal Strikes</strong>, <strong>2 Fire Blasts</strong>, 1 Cleave, 1 Shield Charge, 1 Fire Nova, and 1 Shadow Bolt."),
        ("Potions & Utility", "0 WCL Pots*", "tag-red",
         "WCL’s summary Potions column printed <strong>0 across all 10 players</strong> (*Sorry’s cast log proves 4 Healing Pots & 5 Restore Energy). Meanwhile <strong>4 dispellers logged 0 dispels</strong>!"),
    ],
    "table_title": "10-Player UBRS Cartel Payroll & Performance Ledger (fight=3)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "865.1k (232.4 DPS #1 · 38.2% act.)", "—*", "—*", "2"),
        ("2. Kaze Moonstalker", "BM Hunter", "RANGED", "63", "786.5k (211.3 DPS #2 · 37.3% act.)", "0", "0", "1"),
        ("3. Aludra Vashai", "Fury Warrior", "MELEE", "62", "679.2k (182.5 DPS #3 · 40.4% act.)", "—*", "—*", "3"),
        ("4. Sirena Celese", "Ret Paladin", "MELEE", "55", "604.2k (162.3 DPS · beat twin by 300)", "0", "0", "3"),
        ("5. Shadory Santigold", "Ret Paladin", "MELEE", "55", "603.9k (162.3 DPS · 3 Melee deaths)", "0", "0", "3"),
        ("6. Lumbro Jack", "Feral Druid", "MELEE", "60", "499.2k (134.1 DPS · 31.3% act. — low)", "0", "0", "4"),
        ("7. Exige Grimshadow", "Affliction Warlock", "RANGED", "52–53", "469.2k (126.1 DPS · 4 Melee/Cleave D)", "0", "—*", "4"),
        ("8. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "57", "387.5k (104.1 DPS · Main Tank)", "—*", "—*", "2"),
        ("9. Sjock Sparkypants", "Resto Shaman (0/10/41)", "HEALER", "60", "614.4k heal (165.1 HPS #1 · 33.4% OH)", "2", "0", "3"),
        ("10. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "555.5k heal (149.2 HPS · 53.5% OH)", "0", "—*", "2"),
    ],
    "table_footnote": "Audited Ledger: Warcraft Logs Forever report <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=3</code>, Upper Blackrock Spire, 6:50 PM CT, Sun Dec 20, 2026; 1:02:02; 4.91m total dmg / 1,318.6 DPS). *Cells marked <code>—*</code> indicate interrupt/dispel counts not split per run in the WCL summary for players who logged additional sessions in this report; zero values (<code>0</code>) are 100% verified for this run. WCL summary Potions column = 0 for all 10, though Sorry Apslar’s cast log confirms 4 Healing Potions, 5 Restore Energy, and 10 Blackhand’s Breadth.",
    "cover_roast": None,
    "takeaways": [
        ("tk-red", "Audit Finding 1 · Repair Gold Bleed", "27 Deaths — 16 From Pure Melee!",
         "Over half the deaths (<strong>16/27</strong>) were pure Melee hits, with <strong>Exige (4)</strong> and <strong>Lumbro (4)</strong> topping the repair invoice. In WoW Forever there is <strong>NO Blessing of Salvation</strong>—wait 2 globals for Nvek’s threat and stand BEHIND Mortal Strike / Cleave mobs!"),
        ("", "Audit Finding 2 · Dispel Freeloaders", "4 Dispel Classes Logged ZERO Dispels",
         "<strong>Sjock (Shaman), Sirena (Paladin), Shadory (Paladin), and Lumbro (Druid)</strong> combined for <strong>0 dispels</strong> across 62 minutes—even while Nvek died at 10:41 under an undispelled <strong>Curse of Thorns</strong>. Press Cleanse, Purge, and Remove Curse!"),
        ("tk-navy", "Audit Finding 3 · Penny-Pinching Pots", "0 WCL Summary Potions in 62 Minutes",
         "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for <strong>Healthstones/Runes/Thistle Tea</strong> (and Feral Druids can drink in form!). Props to Sorry’s cast log (4 Healing Pots, 5 Restore Energy)—everyone else, spend 20 silver to save 4 gold!"),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "865.1k", "232.4 DPS — #1 overall!"),
                ("Active Time", "38.21%", "Room to tighten pull uptime"),
                ("Consumables (Casts)", "4 / 5 / 10", "4 Heal Pots · 5 Energy · 10 BB"),
                ("UBRS Deaths", "2", "45:33 Fire Blast · 56:46 MS"),
            ],
            "opener": "Time is money, friend, and <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56) is the only contractor on this Blackrock Spire invoice earning his Booty Bay retainer! Despite sitting 6–7 item levels behind the raid’s best-geared melee and hunters, Sorry claimed <strong>#1 overall DPS (232.4 DPS, 865.1k)</strong> and actually popped consumables from his own pockets—though two late repair bills (45:33 Fire Blast, 56:46 Mortal Strike) and a 38.21% active rate keep the Cartel from handing out a gold watch just yet.",
            "ledger": [
                ("Damage & Ranking:", "<strong>865.1k total damage</strong> (<strong>232.4 DPS — #1 in UBRS</strong>), beating ilvl 63 Kaze Moonstalker by +78.6k and ilvl 62 Aludra Vashai by +185.9k, at <strong>38.21% active time</strong>."),
                ("Verified Cast-Log Consumables:", "While WCL’s summary Potions column printed 0, Sorry’s UBRS cast log proves he drank <strong>Healing Potion ×4</strong>, popped <strong>Restore Energy ×5</strong>, and pressed <strong>Blackhand’s Breadth ×10</strong>."),
                ("Deaths & Utility Note:", "<strong>2 deaths</strong> (45:33 Fire Blast, 56:46 Mortal Strike). Exact UBRS-only interrupt/dispel totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Uncontested #1 DPS at ilvl 56 (865.1k / 232.4 DPS):", "Out-pumped teammates wearing ilvl 60–63 gear across a chaotic 62-minute clear. That’s lean, high-margin Steamwheedle efficiency!"),
                ("Actually spent copper on consumables (4 Healing Pots, 5 Restore Energy, 10 Blackhand’s Breadth):", "The only player in the cast audit proven to be pressing Healing Potions and trinkets on cooldown instead of hoarding them like a miser."),
                ("Clean first 45 minutes of Blackrock Spire:", "Navigated the entire first three-quarters of UBRS—including the early 10-minute melee bloodbath that flattened half the raid—without donating a single copper to the repair anvil."),
            ],
            "fixes": [
                ("Stop eating late-UBRS burst (45:33 Fire Blast & 56:46 Mortal Strike):", "Two deaths in the final 17 minutes put unnecessary gold into the blacksmith’s pocket. With <strong>Evasion</strong>, <strong>Vanish</strong>, and WoW Forever’s 2m-CD Healing Potions, neither a stray Fire Blast nor a Mortal Strike should drop a Rogue."),
                ("Tighten 38.21% active time & stack Forever double-imbues:", "38.21% active means plenty of idle seconds between packs. In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones and Windfury Totem</strong>, and <strong>Expose Armor coexists with Sunder Armor</strong>—stack every copper of damage!"),
                ("Separate your 2m consumable CDs & feed Blade Flurry with Shank:", "In Forever, <strong>Potions (2m CD)</strong> and <strong>Thistle Tea / Healthstones / Runes (separate 2m CD)</strong> never block each other, and <strong>Shank</strong> pumps free Energy right into Blade Flurry trash cleaves."),
            ],
        },
        {
            "num": 2, "name": "Kaze Moonstalker", "spec": "Beast Mastery Hunter", "ilvl": "ilvl 63", "role": "RANGED",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "786.5k", "211.3 DPS — #2 in UBRS!"),
                ("Active Time", "37.31%", "Room to tighten Auto Shot"),
                ("Gear Level", "ilvl 63", "Highest ilvl in the 10-man"),
                ("UBRS Deaths", "1", "1:00:38 Conflagration (lowest!)"),
            ],
            "opener": "Well, well—<strong>Kaze Moonstalker</strong> (BM Hunter, ilvl 63) rolled into Blackrock Spire wearing the <strong>highest ilvl gear in the entire 10-man</strong>, cruised to <strong>#2 DPS (211.3 DPS, 786.5k)</strong>, and posted the <strong>lowest repair bill in the raid with just 1 death</strong>! Still, the Steamwheedle bean-counters have sharp eyes: getting out-damaged by an ilvl 56 Rogue (Sorry’s 232.4 DPS) while sitting at <strong>37.31% active</strong> and eating a 1:00:38 Conflagration right at the finish line means you left gold on the table!",
            "ledger": [
                ("Damage & Ranking:", "<strong>786.5k total damage</strong> (<strong>211.3 DPS — #2 in UBRS</strong>), out-damaging both Ret Paladins by 182k+ and Lumbro Jack by 287k, at <strong>37.31% active time</strong>."),
                ("Deaths & Utility (Exact 1-Run Totals):", "<strong>1 death</strong> (1:00:38 Conflagration near the very end of the clear—lowest death count in the 27-death raid!), <strong>0 interrupts</strong>, <strong>0 dispels</strong> (fair accounting: BM Hunters lack a short-CD kick, and Tranq Shot is Frenzy-only), <strong>0 WCL summary potions</strong>."),
            ],
            "well": [
                ("Lowest death count in a 27-death bloodbath (1 death):", "While the UBRS squad averaged 2.7 deaths per player, Kaze survived over an hour of Blackrock Spire chaos before finally getting clipped at <strong>1:00:38</strong>. That’s smart Feign Death and range discipline!"),
                ("Anchored ranged output (#2 DPS at 786.5k / 211.3 DPS):", "Kept reliable ranged + pet pressure rolling from start to finish without pulling aggro or stressing the healers."),
                ("Strong WoW Forever BM pet scaling:", "In WoW Forever, BM pets inherit Hunter stats/hit and <strong>Summon Hawk</strong> adds extra punch—letting Kaze deliver top-two damage safely from range."),
            ],
            "fixes": [
                ("Earn that ilvl 63 paycheck (37.31% active & behind ilvl 56 Sorry):", "You out-geared Sorry Apslar by <strong>7 item levels</strong> and still trailed by <strong>21.1 DPS</strong> (211.3 vs 232.4). Tighten pull-to-pull Auto Shot uptime (remember Forever’s <strong>0.5s stand-still rule for Auto Shot</strong>!) and weave <strong>in-combat Explosive/Frost Traps (30s CD)</strong> to surge past 240+ DPS."),
                ("Don’t eat a 1:00:38 Conflagration right at the finish line:", "Making it 60 full minutes deathless only to fry in Conflagration at 1:00:38 is like dropping your coin purse at the Booty Bay dock! Keep max range on Drakkisath and pre-position away from melee Conflag targets."),
                ("0 WCL Potions & Multi-Shot cleave discipline:", "WoW Forever allows <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Remember <strong>Aimed Shot and Multi-Shot share a cooldown</strong> in Forever—pick Multi-Shot on 3+ UBRS trash packs for huge cleave ROI!"),
            ],
        },
        {
            "num": 3, "name": "Aludra Vashai", "spec": "Fury Warrior", "ilvl": "ilvl 62", "role": "MELEE",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "679.2k", "182.5 DPS — #3 in UBRS"),
                ("Active Time", "40.41%", "Highest active % among DPS"),
                ("Gear Level", "ilvl 62", "#2 highest ilvl in raid"),
                ("UBRS Deaths", "3", "10:30 Melee · 45:51 FB · 56:51 Conf."),
            ],
            "opener": "Time is money, friend—and <strong>Aludra Vashai</strong> (Fury Warrior, ilvl 62) showed up in the second-highest gear in Blackrock Spire, posted the highest DPS active rate (<strong>40.41%</strong>), and took <strong>#3 DPS (182.5 DPS, 679.2k)</strong>! Now for the Cartel fine: <strong>3 avoidable deaths</strong> (10:30 Melee, 45:51 Fire Blast, 56:51 Conflagration), <strong>0 WCL summary potions</strong>, and trailing an ilvl 56 Rogue by nearly 50 DPS! Stop donating Fury repair gold to the Blackrock anvil!",
            "ledger": [
                ("Damage & Ranking:", "<strong>679.2k total damage</strong> (<strong>182.5 DPS — #3 in UBRS</strong>), posting <strong>40.41% active time</strong>—the highest uptime among the raid’s DPS corps."),
                ("Deaths & Utility Note:", "<strong>3 deaths</strong> (10:30 Melee, 45:51 Fire Blast, 56:51 Conflagration), <strong>0 WCL summary potions</strong>. Exact UBRS-only interrupt/dispel and damage-taken figures are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Highest DPS active time in UBRS (40.41%):", "Out-worked every other DPS on pull-to-pull engagement, staying glued to mobs while others sat in the 31%–38% range."),
                ("Solid #3 overall damage (679.2k / 182.5 DPS):", "Cleaved through UBRS trash packs cleanly enough to put 75k+ distance ahead of both Ret Paladins and 180k ahead of Feral Druid Lumbro Jack."),
                ("Brought reliable Warrior melee cleave & Battle Shout value:", "Kept physical group output humming across a 62-minute 0-wipe full clear."),
            ],
            "fixes": [
                ("Stop donating Fury repair gold (3 deaths at ilvl 62):", "Dying to <strong>10:30 Melee</strong> (ripping aggro with <strong>no Blessing of Salvation in WoW Forever</strong>!), <strong>45:51 Fire Blast</strong>, and <strong>56:51 Conflagration</strong> drained copper and tanked your DPS. Give Nvek 2 globals on pulls and step out of Conflagration!"),
                ("Drop stale Classic Heroic Strike habits & pump Forever Rage cleanly:", "In WoW Forever (1.60.1), <strong>Heroic Strike queuing no longer boosts off-hand hit</strong>—spend Fury Rage cleanly on Bloodthirst, Whirlwind, and Cleave, and use your decoupled <strong>15-minute Recklessness / Shield Wall</strong> cooldowns!"),
                ("0 WCL Potions—spend a silver to save a gold:", "WoW Forever grants <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Healthstones/Runes. A 20-silver Healing Potion at 45:51 or 56:51 beats paying 4 gold at the repair anvil!"),
            ],
        },
        {
            "num": 4, "name": "Sirena Celese", "spec": "Retribution Paladin", "ilvl": "ilvl 55", "role": "MELEE",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "604.2k", "162.3 DPS (tied twin Shadory!)"),
                ("Cleanse / Dispels", "0", "0 Cleanse across 62 minutes!"),
                ("UBRS Deaths", "3", "10:58 · 55:56 MS · 57:07 Melee"),
                ("Potions / Int.", "0 / 0", "0 WCL pots · 0 interrupts"),
            ],
            "opener": "Wait a second—did somebody photocopy the invoice?! <strong>Sirena Celese</strong> (Ret Paladin, ilvl 55) logged <strong>604.2k damage (162.3 DPS)</strong>, <strong>0 dispels</strong>, and <strong>3 deaths</strong>—virtually identical down to the decimal with twin Ret Paladin Shadory Santigold (603.9k)! Solid mid-pack melee output for ilvl 55, sure, but logging <strong>ZERO Cleanse dispels</strong> on a Paladin while eating <strong>3 melee deaths</strong> (including TWO deaths 71 seconds apart at 55:56 and 57:07!) is bleeding Cartel copper!",
            "ledger": [
                ("Damage & Ranking:", "<strong>604.2k total damage</strong> (<strong>162.3 DPS</strong>, edging out twin Ret Paladin Shadory by literally 300 damage!), beating ilvl 60 Lumbro Jack (+105k) and Warlock Exige (+135k)."),
                ("Deaths & Utility (Exact 1-Run Totals):", "<strong>3 deaths</strong> (10:58 Melee, 55:56 Mortal Strike, 57:07 Melee), <strong>0 dispels</strong>, <strong>0 interrupts</strong> (fair accounting: Ret Paladins lack a short-CD melee kick), <strong>0 WCL summary potions</strong>."),
            ],
            "well": [
                ("Steady mid-pack DPS for ilvl 55 (604.2k / 162.3 DPS):", "Out-damaged higher-ilvl melee and casters in UBRS, delivering dependable 2H Ret cleave with baseline <strong>Consecration</strong> and <strong>Unsealed Wrath</strong>."),
                ("Kept swinging cleanly with Forever’s reworked Seals:", "In WoW Forever, <strong>Judgement no longer consumes Seals</strong>—letting Sirena maintain constant Holy + physical pressure across a full 62-minute clear."),
                ("Won the Twin Ret Paladin tiebreaker by 300 damage:", "604.2k vs Shadory’s 603.9k—that’s a 0.05% margin, which in goblin accounting still counts as winning the bet!"),
            ],
            "fixes": [
                ("Press Cleanse! (0 dispels on a Paladin is theft of wages):", "Paladins carry <strong>Cleanse (Magic, Poison, Disease)</strong>—one of the strongest dispel buttons in WoW Forever! Logging <strong>0 dispels</strong> across 62 minutes while healers worked overtime is inexcusable. One GCD of Cleanse saves a death!"),
                ("Stop dying twice in 71 seconds (55:56 Mortal Strike & 57:07 Melee + 10:58 Melee):", "Three melee deaths—two back-to-back near the end—mean standing in front of Mortal Strike mobs (parry-hasting them!) or sitting on defensives. Remember <strong>no Blessing of Salvation exists in Forever</strong>—use <strong>Divine Shield</strong>, <strong>Blessing of Protection</strong>, and your <strong>20-minute Lay on Hands</strong>!"),
                ("0 WCL Potions—drink a pot before you hit the floor:", "In WoW Forever, <strong>Healing/Mana/Frenzy Potions are unlimited per fight (2m CD)</strong>. Spending 20 silver on a Healing Potion beats paying 4 gold to the Blackrock repair anvil!"),
            ],
        },
        {
            "num": 5, "name": "Shadory Santigold", "spec": "Retribution Paladin", "ilvl": "ilvl 55", "role": "MELEE",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "603.9k", "162.3 DPS (300 behind Sirena!)"),
                ("Cleanse / Dispels", "0", "0 Cleanse across 62 minutes!"),
                ("UBRS Deaths", "3", "9:27 · 11:01 · 56:56 (all Melee)"),
                ("Potions / Int.", "0 / 0", "0 WCL pots · 0 interrupts"),
            ],
            "opener": "Double vision in Booty Bay! <strong>Shadory Santigold</strong> (Ret Paladin, ilvl 55) turned in the exact twin carbon-copy of Sirena’s ledger: <strong>603.9k damage (162.3 DPS)</strong>, <strong>0 dispels</strong>, and <strong>3 Melee deaths</strong>—including dying TWICE inside the first 11 minutes (9:27 and 11:01)! Respectable ilvl-55 damage once upright, but a Paladin with <strong>0 Cleanse casts</strong> and a hat-trick of pure Melee deaths is subsidizing the blacksmith’s retirement fund!",
            "ledger": [
                ("Damage & Ranking:", "<strong>603.9k total damage</strong> (<strong>162.3 DPS</strong>, trailing twin Ret Paladin Sirena by just 300 damage), beating ilvl 60 Lumbro Jack (+104.7k) and Warlock Exige (+134.7k)."),
                ("Deaths & Utility (Exact 1-Run Totals):", "<strong>3 deaths</strong> (9:27 Melee, 11:01 Melee, 56:56 Melee — 100% pure Melee killing blows!), <strong>0 dispels</strong>, <strong>0 interrupts</strong> (Ret lacks a short-CD kick), <strong>0 WCL summary potions</strong>."),
            ],
            "well": [
                ("Solid ilvl 55 damage output (603.9k / 162.3 DPS):", "Matched Sirena hit-for-hit while bringing Paladin Blessings and Auras across a 0-wipe full clear."),
                ("45-minute clean streak between 11:01 and 56:56:", "After a rough opening 11 minutes, Shadory went <strong>45 straight minutes without dying</strong> through Rend and The Beast—proving you CAN play clean melee when you respect tank threat."),
                ("Strong baseline WoW Forever Ret value:", "Kept steady Holy + physical pressure rolling with Forever’s reworked Seals (Judgement no longer consumes Seals) and baseline Consecration."),
            ],
            "fixes": [
                ("Two Melee deaths by 11:01 (9:27, 11:01, plus 56:56 Melee):", "All three deaths were pure <strong>Melee</strong>! With <strong>no Blessing of Salvation in WoW Forever</strong>, opening with heavy Holy burst before Nvek establishes threat gets you flattened. Wait 2 seconds, stand BEHIND mobs (no parry-haste!), and bubble/BoP before kissing the stone!"),
                ("Bind Cleanse! (0 dispels across 62 minutes):", "Between Sirena and Shadory, two Paladins logged <strong>ZERO Cleanse casts</strong> in a 62-minute dungeon full of Magic/Poison/Disease debuffs. Cleanse costs pennies in mana and saves gold in repairs!"),
                ("0 WCL Potions & unused 20m Lay on Hands:", "In WoW Forever, <strong>Lay on Hands is a 20-minute cooldown</strong> (not 1 hour!), and <strong>Potions have an unlimited 2m CD</strong>. You could have popped Lay on Hands three times in UBRS alone—stop hoarding cooldowns!"),
            ],
        },
        {
            "num": 6, "name": "Lumbro Jack", "spec": "Feral Druid", "ilvl": "ilvl 60", "role": "MELEE",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Active Time", "31.29%", "LOWEST DPS active % in UBRS!"),
                ("UBRS Damage", "499.2k", "134.1 DPS at ilvl 60!"),
                ("UBRS Deaths", "4", "Tied #1 worst repair bill!"),
                ("Dispels / Int.", "0 / 0", "0 Remove Curse · 0 pots"),
            ],
            "opener": "HOO BOY—pull up a chair, because the Steamwheedle Cartel is launching a full tax investigation into <strong>Lumbro Jack</strong> (Feral Druid, ilvl 60)! Showing up in <strong>ilvl 60 gear</strong> (4–5 ilvls above Sorry, Sirena, and Shadory) only to post the <strong>LOWEST DPS active time in UBRS (31.29%)</strong>, <strong>134.1 DPS (499.2k)</strong>, <strong>0 dispels</strong> (leaving tank Nvek to die under Curse of Thorns!), and <strong>4 deaths</strong>—including avoidable Fire Nova AND Conflagration—is a masterclass in burning Cartel time and gold!",
            "ledger": [
                ("Damage & Active Time:", "<strong>499.2k total damage</strong> (<strong>134.1 DPS</strong> — beat only ilvl 52 Exige and Main Tank Nvek), at <strong>31.29% active time (lowest DPS uptime in UBRS!)</strong>."),
                ("Deaths & Utility (Exact 1-Run Totals):", "<strong>4 deaths</strong> (10:09 Melee, 43:22 Fire Nova, 49:58 Melee, 56:21 Conflagration — tied #1 worst repair bill in the raid!), <strong>0 interrupts</strong>, <strong>0 dispels</strong>, <strong>0 WCL summary potions</strong>."),
            ],
            "well": [
                ("Brought Feral group utility & crossed ~500k:", "Even on a rough night, Feral Druids bring <strong>Leader of the Pack / Mark of the Wild / Faerie Fire</strong> value and chipped in <strong>499.2k</strong> toward a 0-wipe clear."),
                ("Huge upside already sitting in your gear (ilvl 60):", "You already wear <strong>ilvl 60 gear</strong>—you don’t need a single loot drop to jump from 134 DPS to 200+ DPS. Just staying upright and raising active time from 31% to 50%+ fixes almost the whole invoice!"),
                ("Survived Rend & The Beast cleanly in the middle stretch:", "Went over 33 minutes between 10:09 and 43:22 without hitting the floor—proof you can stay alive when you respect cleave and threat."),
            ],
            "fixes": [
                ("Get off the floor & wake up! (31.29% active & 4 avoidable deaths):", "Dying to <strong>10:09 Melee</strong>, <strong>43:22 Fire Nova</strong>, <strong>49:58 Melee</strong>, and <strong>56:21 Conflagration</strong> means you spent half the dungeon inspecting the ceiling! Watch aggro (no Salvation in Forever), step out of Fire Nova/Conflagration, and stay swinging on pull!"),
                ("ZERO Dispels while tank Nvek died under Curse of Thorns (10:41):", "Druids have <strong>Remove Curse</strong> and <strong>Abolish/Cure Poison</strong>—yet you logged <strong>0 dispels</strong> across 62 minutes while Nvek got flattened under an undispelled Curse of Thorns! Shift out for 1 second to decurse your tank!"),
                ("Use Forever’s Feral QoL (in-form potions & Weapon Stones!):", "No Classic excuses here! In WoW Forever (1.60.1), <strong>Feral Druids CAN drink potions/runes WITHOUT leaving Cat/Bear form</strong> (unlimited 2m CD!), and <strong>Sharpening Stones / Weightstones scale Feral damage</strong>. Slap a stone on your weapon, pop a pot to live, and earn that ilvl 60 paycheck!"),
            ],
        },
        {
            "num": 7, "name": "Exige Grimshadow", "spec": "Affliction Warlock", "ilvl": "ilvl 52–53", "role": "RANGED",
            "run_label": "Upper Blackrock Spire (1:02:02 · 10-man)",
            "kpis": [
                ("UBRS Damage", "469.2k", "126.1 DPS — lowest DPS in run"),
                ("UBRS Deaths", "4", "Tied #1 worst — ALL Melee/Cleave!"),
                ("Interrupts", "0", "0 Felhunter Spell Locks"),
                ("Potions / HS", "0", "0 WCL summary pots"),
            ],
            "opener": "Oy, get the goblin medic—and a bill collector! <strong>Exige Grimshadow</strong> (Affliction Warlock, ilvl 52–53) tied for the <strong>worst repair bill in UBRS with 4 deaths</strong>—ALL FOUR to Melee or Cleave (9:50, 33:15, 53:19, 56:50)—and finished last among DPS at <strong>126.1 DPS (469.2k)</strong>! Wearing ilvl 52–53 cloth explains part of the damage gap, sure, but face-tanking Blackrock trash four times with <strong>0 interrupts</strong> and <strong>0 WCL potions</strong> won’t fly with the Steamwheedle Cartel!",
            "ledger": [
                ("Damage & Ranking:", "<strong>469.2k total damage</strong> (<strong>126.1 DPS</strong> — lowest among the 7 DPS in UBRS, though also wearing the lowest ilvl gear in the raid at 52–53)."),
                ("Deaths & Utility Note:", "<strong>4 deaths</strong> (9:50 Melee, 33:15 Melee, 53:19 Melee, 56:50 Cleave — 100% Melee/Cleave!), <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>. Exact UBRS-only dispel and damage-taken totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Kept contributing through a 0-wipe clear at lowest ilvl (52–53):", "Despite being 7–11 item levels behind the top DPS, Exige still put <strong>469.2k damage</strong> on the board and helped close out Drakkisath cleanly."),
                ("Strong Affliction toolkit ready to scale in WoW Forever:", "Forever’s <strong>Wrack</strong> (accelerating Corruption, Siphon Life, and Bane of Agony by 100%) gives Affliction massive sustained upside the moment you stop kissing the floor."),
                ("Solid 23-minute clean stretch between 9:50 and 33:15:", "Showed you can stay out of melee trouble for long stretches when you give the tank breathing room on openers."),
            ],
            "fixes": [
                ("Stop face-tanking UBRS trash (4 Melee/Cleave deaths!):", "You’re a cloth caster, not a Prot Warrior! Dying at <strong>9:50 Melee</strong>, <strong>33:15 Melee</strong>, <strong>53:19 Melee</strong>, and <strong>56:50 Cleave</strong> (with <strong>no Blessing of Salvation in Forever</strong>) means dotting before Nvek locks threat or standing inside melee cleave arcs. Give the tank 2 globals!"),
                ("0 Interrupts—put your Felhunter to work on UBRS casters:", "A Felhunter brings <strong>Spell Lock</strong> to shut down Blackhand Dreadweavers and Fireball casters, PLUS <strong>Devour Magic (8s CD)</strong> for both friendly and offensive magic dispels!"),
                ("Pass out Healthstones, drink Potions & stack Forever Spellstone:", "In WoW Forever, <strong>Healthstones share a separate 2m CD from Potions</strong>, <strong>Curse of the Elements</strong> replaces Curse of Shadows (gone in Forever!), and <strong>Spellstone STACKS with Wizard Oil</strong>. Hand out rocks and stop donating repair copper!"),
            ],
        },
        {
            "num": 8, "name": "Nvek Josben", "spec": "Protection Warrior (8/9/34)", "ilvl": "ilvl 57", "role": "TANK",
            "run_label": "Upper Blackrock Spire (1:02:02 · Main Tank)",
            "kpis": [
                ("UBRS Damage", "387.5k", "104.1 DPS while Main Tanking"),
                ("UBRS Deaths", "2", "10:41 Shadow Bolt · 56:36 Melee"),
                ("Clear Result", "0 Wipes", "Full 10-man clear in 1:02:02"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "<strong>Nvek Josben</strong> (Prot Warrior 8/9/34, ilvl 57) stepped up to solo-anchor a rowdy 10-man Blackrock Spire clear with <strong>0 wipes</strong> and only <strong>2 personal deaths</strong> (10:41 Shadow Bolt under an undispelled Curse of Thorns, and 56:36 Melee)—while the raid behind him racked up 25 more! Still, the goblin auditor has notes: <strong>104.1 DPS (387.5k)</strong>, <strong>0 WCL summary potions</strong>, and letting 16 Melee deaths happen to teammates means tighter threat openers and caster LoS pulls will save everyone a pile of repair gold!",
            "ledger": [
                ("Tank Output & Clear:", "<strong>387.5k total damage</strong> (<strong>104.1 DPS</strong>) anchoring the full <strong>1:02:02</strong> 10-man clear with <strong>0 wipes</strong>."),
                ("Deaths & Autopsy:", "<strong>2 deaths</strong> — <strong>10:41 Shadow Bolt</strong> (while simultaneously hammered by Blackhand Veterans, an Elite, and a Dreadweaver under an <strong>undispelled Curse of Thorns</strong>) and <strong>56:36 Melee</strong>."),
                ("Utility & Mitigation Note:", "<strong>0 WCL summary potions</strong>. Exact UBRS-only damage taken, mitigation %, interrupt, and Shield Slam dispel counts are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Kept a 27-death 10-man from ever wiping (0 wipes!):", "Holding a chaotic UBRS together across Rend, The Beast, and Drakkisath without a single wipe is genuine Cartel grit."),
                ("Only 2 personal deaths (below the 2.7 raid average):", "Outlived six of his teammates while taking the brunt of Blackrock Spire’s bosses and trash."),
                ("Not solely at fault for the 10:41 Shadow Bolt death:", "Yes, Nvek went down at 10:41—but he was sitting under an <strong>undispelled Curse of Thorns</strong> while Lumbro logged 0 dispels and Dreadweaver casters went un-kicked."),
            ],
            "fixes": [
                ("Line-of-sight caster packs & bash Dreadweavers aggressively:", "That 10:41 Shadow Bolt spike happened because Veterans, an Elite, and a Dreadweaver all connected at once. Pull casters around corners and keep <strong>Shield Bash</strong> rolling on Shadow Bolt / Fireball mobs."),
                ("Pump Defensive threat & Shield Slam dispels (104.1 DPS):", "In WoW Forever (1.60.1), Defensive Stance gives <strong>+80% threat</strong>, <strong>Thunder Clap works in Defensive Stance</strong>, and <strong>Shield Slam has a 50% offensive magic dispel on a 6s CD</strong>. Higher tank DPS/threat directly cuts down those 16 teammate Melee deaths!"),
                ("0 WCL Potions—pop Stoneshield & Healing Pots on big trash:", "Forever gives <strong>unlimited potions per fight (2m CD)</strong> and decoupled <strong>15-min Shield Wall</strong>. Spend a few silver on a Healing or Stoneshield Potion before the 56:36 Melee spike sends you to the floor!"),
            ],
        },
        {
            "num": 9, "name": "Sjock Sparkypants", "spec": "Restoration Shaman (0/10/41)", "ilvl": "ilvl 60", "role": "HEALER",
            "run_label": "Upper Blackrock Spire (1:02:02 · Co-Healer)",
            "kpis": [
                ("UBRS Healing", "614.4k", "165.1 HPS — #1 healer in UBRS!"),
                ("Overheal / Active", "33.42%", "Ultra-clean OH · 55.89% active"),
                ("Dispels (Purge/Cure)", "0", "0 Purge · 0 Cure Poison/Disease!"),
                ("UBRS Deaths / Int.", "3 / 2", "2 Earth Shocks · 3 UBRS deaths"),
            ],
            "opener": "First, credit where copper is due: <strong>Sjock Sparkypants</strong> (Resto Shaman 0/10/41, ilvl 60) topped the UBRS healing meters at <strong>165.1 HPS (614.4k)</strong> with razor-sharp <strong>33.42% overheal</strong> and <strong>55.89% active</strong>, plus snuck in <strong>2 Earth Shock interrupts</strong>! Now for the audit smackdown: <strong>ZERO dispels</strong> on a Shaman with Purge and Cure Poison/Disease, plus <strong>3 UBRS deaths</strong> (including a 12:26 Shield Charge!)—that’s leaving half your toolkit in the Booty Bay bank!",
            "ledger": [
                ("Healing & Efficiency:", "<strong>614.4k effective healing</strong> (<strong>165.1 HPS — #1 healer in UBRS</strong>), <strong>33.42% overheal</strong> (20 percentage points cleaner than Sylvie’s 53.50%!), <strong>55.89% active time</strong>, plus <strong>8.8k damage</strong>."),
                ("Deaths & Utility (Exact 1-Run Totals):", "<strong>2 interrupts</strong> (Earth Shock), <strong>0 dispels</strong>, <strong>0 WCL summary potions</strong>, <strong>3 deaths</strong> (10:23 Melee, 12:26 Shield Charge, 56:22 Melee)."),
            ],
            "well": [
                ("#1 Healer in UBRS with textbook mana efficiency (33.42% OH):", "Pumped <strong>614.4k healing (165.1 HPS)</strong> while wasting only <strong>33.42%</strong> to overheal—using WoW Forever’s buffed <strong>Riptide → Chain Heal (+50% bonus)</strong> and Water Shield like a seasoned Cartel bookkeeper."),
                ("Actually pressed Earth Shock twice (2 interrupts):", "While multiple DPS players logged 0 interrupts, Sjock snuck in <strong>2 Earth Shock kicks</strong> from the healer slot. Respect!"),
                ("Solid 55.89% active time despite 3 deaths:", "Kept heals rolling through UBRS’s 27-death meat grinder and carried the group to a 0-wipe full clear."),
            ],
            "fixes": [
                ("Bind Purge, Cure Poison & Cure Disease (0 dispels is robbery!):", "A Shaman logging <strong>0 dispels</strong> across 62 minutes is criminal negligence! In WoW Forever, <strong>Purge</strong> strips 2 magic buffs at R2, and <strong>Poison/Disease Cleansing Totems</strong> are 1s-GCD fire-and-forget insurance."),
                ("Stop eating Melee & Shield Charge (3 deaths: 10:23, 12:26, 56:22):", "Three deaths in 62 minutes—including getting trucked by a <strong>12:26 Shield Charge</strong>—means standing too close to loose mobs or healing too early on sloppy pulls. Stay at max range and drop Stoneclaw/Earthbind if aggro breaks."),
                ("0 WCL Potions & free Forever Totem QoL:", "WoW Forever gives <strong>5-minute buff totems</strong>, <strong>1s totem GCD</strong>, <strong>Windfury Totem as a group buff</strong> (stacks with poisons/stones!), and <strong>unlimited 2m-CD potions</strong>. Drink a Mana/Healing Potion to dodge the next repair bill!"),
            ],
        },
        {
            "num": 10, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "run_label": "Upper Blackrock Spire (1:02:02 · Co-Healer)",
            "kpis": [
                ("UBRS Healing", "555.5k", "149.2 HPS · Co-healed 10-man"),
                ("Active Time", "61.05%", "Highest active % in UBRS!"),
                ("Overhealing", "53.50%", "20 pts higher than Sjock (33.4%)"),
                ("UBRS Deaths", "2", "10:59 Melee · 56:51 Melee"),
            ],
            "opener": "Somebody get <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61) a Steamwheedle hustle bonus—and then dock her 5% for watering the Blackrock pavement! Sylvie posted the <strong>highest active time in the entire raid (61.05%)</strong> and pumped <strong>555.5k effective healing (149.2 HPS)</strong> with only <strong>2 deaths</strong>, helping carry a 27-death clear without a single wipe. Still, <strong>53.50% overheal</strong> (20 points above co-healer Sjock) and two Melee deaths mean there’s still copper leaking through the floorboards!",
            "ledger": [
                ("Healing & Uptime:", "<strong>555.5k effective healing</strong> (<strong>149.2 HPS</strong>), <strong>61.05% active time (highest in UBRS!)</strong>, <strong>53.50% overheal</strong>."),
                ("Deaths & Utility Note:", "<strong>2 deaths</strong> (10:59 Melee, 56:51 Melee), <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>. Exact UBRS-only dispel and damage totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Highest active time in UBRS (61.05%):", "Stayed locked in from pull one to Drakkisath, out-working co-healer Sjock on raw activity (61.05% vs 55.89%) to keep a chaotic 10-man upright."),
                ("555.5k effective healing through a 27-death meat grinder:", "Partnered with Sjock to deliver <strong>1.17m combined effective healing</strong> and guarantee a 0-wipe full clear."),
                ("Kept personal deaths down to 2 (below the 2.7 raid average):", "Only got clipped twice during the two big melee chaos windows (10:59 and 56:51)—went 45 straight minutes deathless in between!"),
            ],
            "fixes": [
                ("Trim the 53.50% overheal (vs Sjock’s 33.42%):", "Yes, in WoW Forever Resto Druid’s passive <strong>Bloom</strong> naturally bumps overheal when HoTs expire on topped players—we won’t cook the books on that—but <strong>53.50% OH</strong> still signals heavy HoT/Wild Growth spam on full-HP bars. Downrank or cancel-cast when Sjock already topped them!"),
                ("Avoid the two Melee ambushes (10:59 & 56:51):", "Both UBRS deaths were pure Melee hits during messy pulls. Stay at max range behind Nvek, hold HoTs for 1 second on pull, and pop <strong>Barkskin</strong> when loose mobs turn toward healers."),
                ("0 WCL Potions—fuel your mana bar on 62-minute clears:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Drinking a cheap Mana Potion instead of sitting to drink keeps pull tempo brisk and saves Cartel time!"),
            ],
        },
    ],
}


# ==============================================================================
# RUN 2: STRATHOLME CLEAR 1 (fight=5) — 6 PAGES (Cover + 5 Players)
# Strictly Strat 1 only! Zero mentions of UBRS or Strat 2 anywhere.
# ==============================================================================
STRAT1_RUN = {
    "pdf_path": "/workspace/stratholme-run1-2026-12-20-goblin-roast.pdf",
    "html_path": "/workspace/stratholme-run1-2026-12-20-goblin-roast.html",
    "doc_title": "Stratholme Clear 1 — Goblin Roast & Cartel Audit · Sunday, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Stratholme Clear 1 — Goblin Roast & Cartel Audit · Sun, Dec 20, 2026",
    "banner_sub": "“Time is money, friend!” &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 1:06:29 Logged (8:42 PM CT) &nbsp;·&nbsp; 5-Man Party &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=5)",
    "footer_label": "Steamwheedle Cartel Audit · Stratholme Clear 1 (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL b4NjtX6WRhDmQZAY (fight=5)",
    "eyebrow_run": "STRATHOLME CLEAR 1",
    "compact_table": False,
    "summary_cards": [
        ("accent-amber", "Clear Time", "1:06:29", "0 wipes · 8:42 PM CT · Overtime!"),
        ("", "DPS + Tank Dmg", "2.62m", "656.3 DPS (4 verified players)"),
        ("", "Solo Healer", "689.3k", "Sylvie 172.8 HPS · 48.23% OH"),
        ("accent-green", "Repair Bill", "1 Death", "Los Pants 24:22 Melee · 4 deathless"),
    ],
    "strip_boxes": [
        ("Overtime Stopwatch", "1:06:29 · Slow Pace", "tag-mixed",
         "Clean survival, sure—but <strong>66 minutes and 29 seconds</strong> for a 5-man Stratholme is burning Cartel overtime! Tank <strong>Nvek Josben</strong> sat at <strong>53.98% active</strong>—too much standing between packs."),
        ("Lone Repair Bill", "1 Death Total", "tag-kill",
         "<strong>Four of five players went 0-death</strong> across the entire 66-minute clear (Sorry, Exige, Nvek, Sylvie). Only <strong>Los Pants (24:22 Melee)</strong> handed the blacksmith any copper!"),
        ("Consumable Audit", "0 WCL Pots", "tag-red",
         "WCL’s summary Potions column printed <strong>0 across all 5 players</strong>. In WoW Forever, unlimited 2m-CD Mana/Healing Potions turn sluggish drink-break dungeons into brisk payday clears!"),
    ],
    "table_title": "5-Player Stratholme Clear 1 Payroll & Performance Ledger (fight=5)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "851.2k (213.4 DPS — #1 in run)", "—*", "—*", "0"),
        ("2. Exige Grimshadow", "Affliction Warlock", "RANGED", "52–53", "680.4k (170.6 DPS — #2 in run)", "0", "—*", "0"),
        ("3. Los Pants", "Shadow Priest", "RANGED", "54–55", "556.4k (139.5 DPS — #3 in run)", "—*", "—*", "1"),
        ("4. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "57", "529.9k (132.8 DPS · 53.98% active)", "—*", "—*", "0"),
        ("5. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "689.3k heal (172.8 HPS · 48.23% OH)", "0", "—*", "0"),
    ],
    "table_footnote": "Audited Ledger: Warcraft Logs Forever report <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=5</code>, Stratholme Clear 1, 8:42 PM CT, Sun Dec 20, 2026; duration 1:06:29 / 3,989s; 1 death total). *Cells marked <code>—*</code> indicate interrupt/dispel totals not split per run in the WCL summary for players who logged multiple sessions in this report; zero values (<code>0</code>) are 100% verified for this run. WCL summary Potions column = 0 for all 5 players.",
    "cover_roast": "<strong>Cartel Auditor’s Verdict:</strong> Look, friend—we LOVE a <strong>1-death, 0-wipe</strong> repair ledger, and <strong>Sorry Apslar (213.4 DPS)</strong>, <strong>Exige Grimshadow (170.6 DPS at ilvl 52–53)</strong>, and solo-healer <strong>Sylvie Stormrider (689.3k / 172.8 HPS)</strong> put in honest shifts. But <strong>1 hour, 6 minutes, and 29 seconds</strong> for a 5-man Stratholme?! At <strong>53.98% tank active time</strong> and <strong>0 potions</strong> across the whole party, you left 20 minutes of Cartel clock ticking on the pavement. Time is money—chain-pull!",
    "takeaways": [
        ("", "Audit Finding 1 · Overtime Clock", "1:06:29 Is Burning Cartel Time!",
         "Only 1 death happened all run, so wipes didn’t slow you down—<strong>downtime did</strong>! With tank Nvek at <strong>53.98% active</strong> and 0 Mana Potions used, long pauses between undead packs stretched a 45-minute dungeon past an hour."),
        ("tk-green", "Audit Finding 2 · Clean Survival", "4 of 5 Players Finished Deathless",
         "<strong>Sorry, Exige, Nvek, and Sylvie</strong> all posted <strong>0 deaths</strong> across 66 minutes of Stratholme. Only <strong>Los Pants (24:22 Melee)</strong> paid the blacksmith—a tiny repair invoice that proves this group has the control to pull much faster!"),
        ("tk-navy", "Audit Finding 3 · Zero Potions", "0 WCL Summary Potions in 66 Minutes",
         "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for <strong>Healthstones/Runes/Thistle Tea</strong>. Drinking cheap Mana Pots instead of sitting after every third pull shaves 15+ minutes off the clock!"),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "run_label": "Stratholme Clear 1 (1:06:29 · 5-man)",
            "kpis": [
                ("Strat 1 Damage", "851.2k", "213.4 DPS — #1 in run!"),
                ("DPS Share", "#1", "+170.8k ahead of #2 Exige"),
                ("Deaths", "0", "Zero repair copper spent!"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "Time is money, friend—and <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56) did everything in his power to keep this 66-minute Stratholme moving! He claimed <strong>#1 DPS by a mile (213.4 DPS, 851.2k)</strong>—beating #2 Exige by over 170k—and finished completely <strong>deathless (0 deaths)</strong>. The only grumble on the Cartel ledger? A <strong>0-potion</strong> summary column and letting a sluggish pull tempo cap a Rogue who can easily pump even harder when packs stay chained!",
            "ledger": [
                ("Damage & Ranking:", "<strong>851.2k total damage</strong> (<strong>213.4 DPS — #1 in Stratholme Clear 1</strong>), putting +170.8k distance ahead of #2 Exige Grimshadow and +294.8k ahead of #3 Los Pants."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> across all 66 minutes and 29 seconds, <strong>0 WCL summary potions</strong>. Exact single-run interrupt and dispel counts are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Uncontested #1 DPS at ilvl 56 (851.2k / 213.4 DPS):", "Carried the party’s damage profile from the first undead pack to the final boss without ever falling off the top of the meter."),
                ("Spotless 0-death survival:", "Zero repair bills across more than an hour of Stratholme melee packs, abominations, and boss mechanics."),
                ("No-mana endurance kept pressure high:", "As an Energy class, Sorry never needed drink breaks—giving the party steady cleave and single-target burn whenever Nvek pulled."),
            ],
            "fixes": [
                ("Stack WoW Forever double-imbues & Armor shred for faster kills:", "In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones</strong>, and <strong>Expose Armor coexists with Sunder Armor</strong>! On a 66-minute clear, every extra 5% DPS shaves minutes off the overtime clock."),
                ("Keep cooldowns & Shank rolling on trash packs:", "Don’t hoard Blade Flurry and Adrenaline Rush strictly for bosses—trash makes up the bulk of Stratholme’s 1:06:29 clock, and Forever’s <strong>Shank</strong> feeds free Energy into cleave windows."),
                ("Separate your 2m consumable CDs (0 WCL summary pots):", "In Forever, <strong>Potions (2m CD)</strong> and <strong>Thistle Tea / Healthstones / Runes (separate 2m CD)</strong> never block each other. Pop Thistle Tea or cheap damage pots on big undead pulls!"),
            ],
        },
        {
            "num": 2, "name": "Exige Grimshadow", "spec": "Affliction Warlock", "ilvl": "ilvl 52–53", "role": "RANGED",
            "run_label": "Stratholme Clear 1 (1:06:29 · 5-man)",
            "kpis": [
                ("Strat 1 Damage", "680.4k", "170.6 DPS — #2 in run!"),
                ("Gear Level", "ilvl 52–53", "Lowest ilvl in the 5-man!"),
                ("Deaths", "0", "Clean 0-death clear!"),
                ("Interrupts / Pots", "0 / 0", "0 Felhunter kicks · 0 WCL pots"),
            ],
            "opener": "Now THAT’S how you earn a Cartel paycheck on a budget! <strong>Exige Grimshadow</strong> (Affliction Warlock, ilvl 52–53) walked into Stratholme wearing the <strong>lowest ilvl gear in the entire 5-man</strong>, cranked out <strong>#2 DPS (170.6 DPS, 680.4k)</strong>—beating Shadow Priest Los Pants by +124k—and posted a spotless <strong>0 deaths</strong>! Still, the goblin auditor spotted <strong>0 interrupts</strong> and <strong>0 WCL summary potions/Healthstones</strong> on a 66-minute clock—time to put that Felhunter to work!",
            "ledger": [
                ("Damage & Ranking:", "<strong>680.4k total damage</strong> (<strong>170.6 DPS — #2 in Stratholme Clear 1</strong>), out-damaging ilvl 54–55 Los Pants by +124.0k despite wearing ilvl 52–53 gear."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> across 1:06:29, <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>. Exact single-run dispel and damage-taken totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Punched way above ilvl 52–53 gear (#2 DPS at 680.4k / 170.6 DPS):", "Out-damaged higher-ilvl teammates by riding Affliction’s WoW Forever toolkit—where <strong>Wrack</strong> accelerates Corruption, Siphon Life, and Bane of Agony by 100%!"),
                ("Spotless 0-death cloth discipline:", "Navigated 66 minutes of Stratholme undead packs without ever pulling fatal aggro or costing the party a wipe or repair bill."),
                ("Sustained multi-DoT value on undead trash:", "Kept consistent ranged pressure rolling on packs and bosses alike, taking real load off Sorry Apslar."),
            ],
            "fixes": [
                ("0 Interrupts—put your Felhunter’s Spell Lock & Devour Magic to work:", "Stratholme is packed with necromancers, banshees, and enemy magic buffs. A Felhunter brings <strong>Spell Lock</strong> to stop casts AND <strong>Devour Magic (8s CD)</strong> for both friendly and offensive magic dispels!"),
                ("Pass out Healthstones & stack Forever Spellstone + Wizard Oil:", "A Warlock in a 0-potion summary log needs to pass out <strong>Healthstones</strong> (separate 2m CD from Potions in Forever!), use <strong>Curse of the Elements</strong> (Curse of Shadows is gone in Forever!), and stack <strong>Spellstone + Wizard Oil</strong>!"),
                ("Help speed up the 1:06:29 clock with Life Tap + Mana Pots:", "Minimize drink downtime between pulls—use Life Tap into Sylvie’s HoTs (she had 48.23% OH!) and keep cheap 2m-CD Mana Potions handy so the party stays moving!"),
            ],
        },
        {
            "num": 3, "name": "Los Pants", "spec": "Shadow Priest", "ilvl": "ilvl 54–55", "role": "RANGED",
            "run_label": "Stratholme Clear 1 (1:06:29 · 5-man)",
            "kpis": [
                ("Strat 1 Damage", "556.4k", "139.5 DPS — #3 in run"),
                ("Deaths", "1", "24:22 Melee — ONLY death in run!"),
                ("Gear Level", "ilvl 54–55", "Trailed ilvl 52 Exige by 31 DPS"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "Oy, <strong>Los Pants</strong> (Shadow Priest, ilvl 54–55)—four of your teammates walked out of Stratholme without handing the blacksmith a single copper, and YOU had to go pick up the <strong>lone repair bill of the entire run (24:22 Melee)</strong>! Add in <strong>139.5 DPS (556.4k)</strong>—finishing 31.1 DPS behind lower-geared Warlock Exige—and <strong>0 WCL summary potions</strong> on a 1:06:29 clock, and the Steamwheedle auditor has plenty of red ink for this invoice!",
            "ledger": [
                ("Damage & Ranking:", "<strong>556.4k total damage</strong> (<strong>139.5 DPS — #3 in Stratholme Clear 1</strong>), trailing #2 Exige Grimshadow by 124.0k despite a 2-ilvl gear advantage."),
                ("Deaths & Utility Note:", "<strong>1 death</strong> (<strong>24:22 Melee</strong> — the ONLY casualty in the entire 66-minute clear!), <strong>0 WCL summary potions</strong>. Exact single-run Vampiric Embrace healing, interrupt, and dispel totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Brought essential Shadow Priest toolkit to Stratholme:", "In WoW Forever, <strong>Vampiric Embrace</strong> feeds passive party healing (10% of Shadow damage, +100% self) while Shadow Priest carries Dispel Magic, Cure Disease, and universal <strong>Fear Ward</strong> (which doesn’t break Shadowform!)."),
                ("Clean 42-minute finish after the 24:22 hiccup:", "Shook off the lone Melee death and stayed upright for the entire back two-thirds of the dungeon through the final boss."),
                ("Solid 556.4k total contribution:", "Still cleared half a million damage to keep the 5-man moving cleanly with 0 wipes."),
            ],
            "fixes": [
                ("Don’t be the lone repair bill (24:22 Melee death):", "With <strong>no Blessing of Salvation in WoW Forever</strong>, opening with Mind Blast before Nvek locks threat gets you smacked. Press <strong>Fade</strong> early and shield yourself—and remember, <strong>Power Word: Shield does NOT starve Warrior tanks of Rage</strong> in Forever!"),
                ("Push past 139.5 DPS—tighten uptime & weave Shadow Word: Death:", "At ilvl 54–55, you have the gear to break 180–200+ DPS. Keep DoTs rolling across multi-mob pulls, stack your personal <strong>Shadow Weaving</strong> (3%/stack, benefits only the caster in Forever), and weave <strong>Shadow Word: Death</strong> on executes (watch the 30% backlash!)."),
                ("0 WCL Potions—drink Mana Pots instead of sitting to drink:", "WoW Forever separates <strong>Mana Potions (2m CD)</strong> from <strong>Dark/Demonic Runes & Healthstones (2m CD)</strong>. Spending a few silver on Mana Pots eliminates drink breaks and cuts that 1:06:29 overtime!"),
            ],
        },
        {
            "num": 4, "name": "Nvek Josben", "spec": "Protection Warrior (8/9/34)", "ilvl": "ilvl 57", "role": "TANK",
            "run_label": "Stratholme Clear 1 (1:06:29 · Main Tank)",
            "kpis": [
                ("Clear Clock", "1:06:29", "Overtime pace for 5-man Strat!"),
                ("Active Time", "53.98%", "Too much downtime between pulls"),
                ("Tank Damage", "529.9k", "132.8 DPS while tanking"),
                ("Deaths / Pots", "0 / 0", "0 deaths! · 0 WCL pots"),
            ],
            "opener": "First, hats off for the repair invoice: <strong>Nvek Josben</strong> (Prot Warrior 8/9/34, ilvl 57) tanked all of Stratholme with <strong>0 personal deaths</strong>, <strong>0 wipes</strong>, and only 1 party casualty! Now look at the goblin stopwatch, friend: <strong>1 hour, 6 minutes, and 29 seconds</strong> at just <strong>53.98% active time</strong>?! Almost half the dungeon was spent staring at dead skeletons! Time is money, pal—pick up the pull tempo and push past 132.8 DPS!",
            "ledger": [
                ("Tank Output & Uptime:", "<strong>529.9k total damage</strong> (<strong>132.8 DPS</strong>) at <strong>53.98% active time</strong>, steering the 5-man to a <strong>1:06:29</strong> full clear."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> (4 of 5 party members went deathless!), <strong>0 WCL summary potions</strong>. Exact single-run damage taken, mitigation %, interrupt, and Shield Slam dispel counts are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Deathless Main Tanking (0 deaths, 0 wipes):", "Kept his own health bar rock-solid across 66 minutes of undead packs, gargoyles, and Stratholme bosses without ever costing the group a wipe."),
                ("Protected the party to a 1-death total:", "Only a single 24:22 Melee hit on Los Pants slipped past across an entire full clear—showing clean defensive control."),
                ("Solid Prot toolkit in WoW Forever:", "With Defensive Stance’s <strong>+80% threat</strong>, Defensive <strong>Thunder Clap</strong>, and <strong>Shield Slam’s 50% magic dispel on a 6s CD</strong>, Nvek has all the tools to anchor much faster clears."),
            ],
            "fixes": [
                ("Cut the overtime! (53.98% active time stretched Strat to 1:06:29):", "Sitting inactive for nearly 46% of a 1-death dungeon means way too much standing around between packs. Check Sylvie’s mana bar (she had 48.23% OH!) and chain-pull the next pack before the current mob hits 10%—time is gold!"),
                ("Pump Shield Slam, Revenge & Defensive Thunder Clap (132.8 DPS):", "Higher tank DPS = higher threat + faster kills. Remember <strong>Power Word: Shield does NOT starve Warrior Rage</strong> in WoW Forever—let Los Pants pre-shield your openers while you charge in and cleave!"),
                ("0 WCL Potions—keep Stoneshield & Healing Pots on your bar:", "WoW Forever offers <strong>unlimited potions per fight (2m CD)</strong> and decoupled <strong>15-min Shield Wall / Recklessness</strong>. Popping a cheap pot lets you pull double packs safely and shave 15–20 minutes off the clock!"),
            ],
        },
        {
            "num": 5, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "run_label": "Stratholme Clear 1 (1:06:29 · Solo Healer)",
            "kpis": [
                ("Effective Healing", "689.3k", "172.8 HPS — solo-healed!"),
                ("Overhealing", "48.23%", "Nearly half went to full bars"),
                ("Deaths", "0", "Deathless 66-minute shift!"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "Give <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61) an iron-lung overtime bonus—and then remind her not to water the Stratholme cobblestones! Sylvie <strong>solo-healed</strong> a full <strong>1:06:29</strong> clear for a hefty <strong>689.3k effective healing (172.8 HPS)</strong> with <strong>0 personal deaths</strong> and only 1 party casualty all run. Still, <strong>48.23% overheal</strong> and <strong>0 WCL summary potions</strong> meant extra mana burn and extra drink breaks on a 66-minute clock!",
            "ledger": [
                ("Solo-Healing Output:", "<strong>689.3k effective healing</strong> (<strong>172.8 HPS</strong>) with <strong>48.23% overheal</strong> carrying the entire 5-man solo across 1:06:29."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong>, <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>. Exact single-run dispel and damage totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Iron-lung solo healing (689.3k / 172.8 HPS, 0 deaths):", "Carried a 66-minute Stratholme solo without ever hitting the floor herself, keeping 4 of 5 party members completely deathless."),
                ("Zero wipes across the entire clear:", "Handled every undead pack, disease/curse spike, and boss encounter cleanly from start to finish."),
                ("Kept tank Nvek completely upright (0 tank deaths):", "Smooth HoT coverage gave Nvek total defensive stability—the foundation needed to start chain-pulling faster!"),
            ],
            "fixes": [
                ("Trim the 48.23% overheal to cut mana burn:", "In WoW Forever, Resto Druid’s passive <strong>Bloom</strong> naturally adds some overheal when HoTs expire on topped players—fair accounting!—but <strong>48.23% OH</strong> still means heavy HoT/Wild Growth casting on full bars. Let HoTs tick and save mana so Nvek doesn’t have to wait on drink breaks!"),
                ("0 WCL Potions—drink Mana Pots to speed up the 1:06:29 clock:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Popping cheap Mana Potions while walking between packs turns 66-minute slogs into brisk 45-minute paydays!"),
                ("Watch for burst aggro spikes like Los Pants’s 24:22 Melee:", "Keep a quick Swiftmend or Nature’s Swiftness ready when a caster rips a stray mob—one instant heal would have made this a spotless 0-death clear!"),
            ],
        },
    ],
}


# ==============================================================================
# RUN 3: STRATHOLME CLEAR 2 (fight=14) — 6 PAGES (Cover + 5 Players)
# Strictly Strat 2 only! Zero mentions of UBRS or Strat 1 anywhere.
# ==============================================================================
STRAT2_RUN = {
    "pdf_path": "/workspace/stratholme-run2-2026-12-20-goblin-roast.pdf",
    "html_path": "/workspace/stratholme-run2-2026-12-20-goblin-roast.html",
    "doc_title": "Stratholme Clear 2 — Goblin Roast & Cartel Audit · Sunday, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Stratholme Clear 2 — Goblin Roast & Cartel Audit · Sun, Dec 20, 2026",
    "banner_sub": "“Time is money, friend!” &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 44:29 Speed Pace (10:03 PM CT) &nbsp;·&nbsp; 5-Man Party &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=14)",
    "footer_label": "Steamwheedle Cartel Audit · Stratholme Clear 2 (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL b4NjtX6WRhDmQZAY (fight=14)",
    "eyebrow_run": "STRATHOLME CLEAR 2",
    "compact_table": False,
    "summary_cards": [
        ("accent-green", "Clear Time", "44:29", "0 wipes · 10:03 PM CT · Crisp pace!"),
        ("", "DPS + Tank Dmg", "2.25m", "842.2 DPS (4 verified players)"),
        ("accent-amber", "Solo Healer", "355.8k", "Sylvie 133.3 HPS · 53.00% OH!"),
        ("accent-green", "Repair Bill", "1 Death", "Sylvie 21:10 Mind Flay · 4 deathless"),
    ],
    "strip_boxes": [
        ("Steamwheedle Speed Pace", "44:29 · 0 Wipes", "tag-kill",
         "Now THAT’S how you print gold! Prot Tank <strong>Aludra Vashai (76.78% active, 198.4 DPS, 0 deaths)</strong> steered a crisp sub-45-minute clear while <strong>Sorry Apslar</strong> blazed to <strong>257.1 DPS</strong>!"),
        ("Deathless DPS & Tank Corps", "4 of 5 at 0D", "tag-kill",
         "<strong>Sorry, Los Pants, Aludra, and Pill Papa</strong> all went <strong>0-death</strong>! Special Cartel salute to <strong>Pill Papa (ilvl 53)</strong>: 180.3 DPS, 4 dispels, 37.7k VE healing, and zero repair copper!"),
        ("Healer & Potion Audit", "53% OH · 0 Pots", "tag-red",
         "Only two smudges on the ledger: <strong>Sylvie’s 53.00% overheal</strong> plus the run’s lone death (<strong>21:10 Mind Flay</strong>), and <strong>0 WCL summary potions</strong> across all 5 players!"),
    ],
    "table_title": "5-Player Stratholme Clear 2 Payroll & Performance Ledger (fight=14)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "686.3k (257.1 DPS — #1 in run!)", "—*", "—*", "0"),
        ("2. Los Pants", "Shadow Priest", "RANGED", "54–55", "551.1k (206.4 DPS — #2 in run!)", "—*", "—*", "0"),
        ("3. Aludra Vashai", "Prot Warrior (11/8/32)", "TANK", "61", "529.7k (198.4 DPS · 76.78% active!)", "—*", "—*", "0"),
        ("4. Pill Papa", "Shadow Priest", "RANGED", "53", "481.3k (180.3 DPS · 37.7k VE heal)", "0", "4", "0"),
        ("5. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "355.8k heal (133.3 HPS · 53.00% OH)", "0", "—*", "1"),
    ],
    "table_footnote": "Audited Ledger: Warcraft Logs Forever report <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=14</code>, Stratholme Clear 2, 10:03 PM CT, Sun Dec 20, 2026; duration 44:29 / 2,669s; 1 death total). *Cells marked <code>—*</code> indicate interrupt/dispel totals not split per run in the WCL summary for players who logged multiple sessions in this report; zero values (<code>0</code>) and Pill Papa’s exact 1-run counts (0 int, 4 disp) are 100% verified for this run. WCL summary Potions column = 0 for all 5 players.",
    "cover_roast": "<strong>Cartel Auditor’s Verdict:</strong> Now THIS is a Steamwheedle payday invoice! A brisk <strong>44:29 full clear</strong> with <strong>0 wipes</strong>, led by <strong>Aludra Vashai’s relentless 76.78% active tanking (198.4 DPS, 0 deaths)</strong>, <strong>Sorry Apslar’s blistering 257.1 DPS</strong>, <strong>Los Pants’s 206.4 DPS</strong>, and <strong>Pill Papa’s spotless deathless ilvl-53 shift</strong>! Only <strong>Sylvie’s 53.00% overheal + 21:10 Mind Flay death</strong> and a <strong>0-potion column</strong> keep this from a 100% goblin rebate!",
    "takeaways": [
        ("tk-green", "Audit Finding 1 · Speed-Clear Gold", "44:29 Clock & 76.78% Tank Active!",
         "Time is money, friend—and <strong>Aludra Vashai’s 76.78% active tanking</strong> kept the entire party chained from pack to pack, pushing all four DPS/Tank players between <strong>180 and 257 DPS</strong> with zero wipes!"),
        ("tk-red", "Audit Finding 2 · Lone Healer Death", "Sylvie’s 53.00% OH & 21:10 Mind Flay",
         "All four DPS and Tank teammates finished <strong>0-death</strong>, leaving solo-healer <strong>Sylvie</strong> as the lone repair bill (<strong>21:10 Mind Flay</strong>) while pouring <strong>53.00%</strong> of her healing into overheal. Kick Mind Flay and trim full-bar HoTs!"),
        ("tk-navy", "Audit Finding 3 · Penny-Pinching Pots", "0 WCL Summary Potions Across All 5",
         "Even a crisp 44:29 clear gets faster with <strong>WoW Forever’s unlimited 2m-CD potions</strong> and separate 2m CD for <strong>Runes/Healthstones/Thistle Tea</strong>. Spend a few silver on Mana/Damage Pots and break 40 minutes next time!"),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "run_label": "Stratholme Clear 2 (44:29 · 5-man)",
            "kpis": [
                ("Strat 2 Damage", "686.3k", "257.1 DPS — #1 in run!"),
                ("DPS Margin", "+50.7", "Ahead of #2 Los Pants (206.4)"),
                ("Deaths", "0", "Zero repair copper spent!"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "CHA-CHING! <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56) turned this 44:29 Stratholme blitz into a pure Steamwheedle profit machine—blazing to <strong>257.1 DPS (686.3k, #1 overall)</strong> with <strong>0 deaths</strong>! Out-pumping the entire 5-man by over 50 DPS while riding Aludra’s chain-pulls is textbook goblin efficiency. Literally the only smudge on his invoice is a <strong>0-potion</strong> WCL summary column and letting one 21:10 Mind Flay slip through onto the healer!",
            "ledger": [
                ("Damage & Ranking:", "<strong>686.3k total damage</strong> (<strong>257.1 DPS — #1 in Stratholme Clear 2</strong>), beating #2 Los Pants by +135.2k (+50.7 DPS) and #3 Aludra Vashai by +156.6k."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> across the full 44:29 blitz, <strong>0 WCL summary potions</strong>. Exact single-run interrupt and dispel counts are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Blistering #1 DPS at ilvl 56 (686.3k / 257.1 DPS):", "Matched Aludra’s relentless pull pace stride-for-stride, shredding undead packs and bosses at over 257 DPS without ever slowing down."),
                ("Spotless 0-death survival:", "Zero repair bills across a fast-paced 44-minute speed clear—pure profit for the Cartel ledger."),
                ("Elite melee tempo on chain-pulls:", "Zero mana downtime meant Sorry kept Blade Flurry and Combo Points rolling the instant every new pack was pulled."),
            ],
            "fixes": [
                ("Watch for caster channels like the 21:10 Mind Flay:", "Kick is a Rogue’s best money-maker—snapping every Mind Flay and Shadow Bolt on sight keeps solo-healer Sylvie off the floor and guarantees a 0-death party clear!"),
                ("Stack WoW Forever double-imbues & Expose Armor:", "In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones</strong>, <strong>Expose Armor coexists with Sunder Armor</strong>, and <strong>Shank</strong> feeds free Energy into Blade Flurry cleaves."),
                ("Separate your 2m consumable CDs (0 WCL summary pots):", "In Forever, <strong>Potions (2m CD)</strong> and <strong>Thistle Tea / Healthstones / Runes (separate 2m CD)</strong> never block each other—pop Thistle Tea on big pulls to push past 275+ DPS!"),
            ],
        },
        {
            "num": 2, "name": "Los Pants", "spec": "Shadow Priest", "ilvl": "ilvl 54–55", "role": "RANGED",
            "run_label": "Stratholme Clear 2 (44:29 · 5-man)",
            "kpis": [
                ("Strat 2 Damage", "551.1k", "206.4 DPS — #2 in run!"),
                ("Twin SP Lead", "+26.1", "Ahead of Pill Papa (180.3 DPS)"),
                ("Deaths", "0", "Deathless 44:29 blitz!"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "Now THAT’S what the Steamwheedle Cartel calls high-margin Shadow damage! <strong>Los Pants</strong> (Shadow Priest, ilvl 54–55) locked into the 44:29 pace, ripped <strong>206.4 DPS (551.1k, #2 overall)</strong>—beating co-Shadow Priest Pill Papa by +26.1 DPS—and finished completely <strong>deathless (0 deaths)</strong>! Only a <strong>0-potion</strong> WCL summary column and letting Sylvie eat a 21:10 Mind Flay give the goblin auditor anything to grumble about!",
            "ledger": [
                ("Damage & Ranking:", "<strong>551.1k total damage</strong> (<strong>206.4 DPS — #2 in Stratholme Clear 2</strong>), finishing +69.8k ahead of co-Shadow Priest Pill Papa at ilvl 54–55."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> across all 44 minutes and 29 seconds, <strong>0 WCL summary potions</strong>. Exact single-run Vampiric Embrace healing, interrupt, and dispel totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Crisp #2 DPS at ilvl 54–55 (551.1k / 206.4 DPS):", "Pushed past the 200 DPS mark in a brisk 44:29 clear, keeping DoTs and Mind Flay humming across Aludra’s chain-pulls."),
                ("Spotless 0-death discipline:", "Kept Fade and positioning tight so not a single undead mob touched the repair invoice."),
                ("Strong Forever Shadow Priest party synergy:", "Fed passive <strong>Vampiric Embrace</strong> healing (10% of Shadow damage to party, +100% self) while bringing Dispel Magic, Cure Disease, and Shadowform-safe <strong>Fear Ward</strong>."),
            ],
            "fixes": [
                ("Shield & Silence to protect solo-healer Sylvie (21:10 Mind Flay):", "Remember, in WoW Forever <strong>Power Word: Shield does NOT starve Warrior tanks of Rage</strong>—and throwing a clutch Silence or shield on Sylvie turns a 1-death clear into a spotless 0-death sweep!"),
                ("Watch dual-Shadow Priest Forever mechanics:", "In WoW Forever, <strong>Shadow Weaving benefits ONLY the casting Priest</strong> (3%/stack) and <strong>Dark Inspiration doesn’t stack</strong> across two Shadow Priests—keep your own Weaving stacked early and weave <strong>Shadow Word: Death</strong> on executes (mind the 30% backlash!)."),
                ("0 WCL Potions—fuel that 206 DPS with Mana Pots & Runes:", "Forever separates <strong>Mana Potions (2m CD)</strong> from <strong>Dark/Demonic Runes & Healthstones (2m CD)</strong>. Drinking a cheap Mana Pot on the move keeps this 44-minute squad pushing toward sub-40!"),
            ],
        },
        {
            "num": 3, "name": "Aludra Vashai", "spec": "Protection Warrior (11/8/32)", "ilvl": "ilvl 61", "role": "TANK",
            "run_label": "Stratholme Clear 2 (44:29 · Main Tank)",
            "kpis": [
                ("Clear Pace", "44:29", "Crisp sub-45m speed clear!"),
                ("Active Time", "76.78%", "Relentless chain-pull tempo!"),
                ("Tank Damage", "529.7k", "198.4 DPS while tanking!"),
                ("Deaths / Pots", "0 / 0", "0 deaths! · 0 WCL pots"),
            ],
            "opener": "STAND BACK—the Steamwheedle Cartel is printing a gold plaque for <strong>Aludra Vashai</strong> (Prot Warrior 11/8/32, ilvl 61)! Steering Stratholme to a blistering <strong>44:29 full clear</strong> with <strong>76.78% active time</strong>, <strong>198.4 DPS (529.7k)</strong> from the TANK slot, and <strong>0 personal deaths</strong> is pure Booty Bay gold! Literally the only things stopping a full Cartel bonus are a <strong>0-potion</strong> WCL summary column and letting one stray 21:10 Mind Flay clip solo-healer Sylvie!",
            "ledger": [
                ("Tank Tempo & Damage:", "<strong>529.7k total damage</strong> (<strong>198.4 DPS — #3 in the entire party while Main Tanking!</strong>) at a scorching <strong>76.78% active time</strong>, driving a <strong>44:29</strong> 0-wipe clear."),
                ("Survival & Utility Note:", "<strong>0 deaths</strong> (kept all 4 DPS/Tank party members 100% deathless!), <strong>0 WCL summary potions</strong>. Exact single-run damage taken, mitigation %, interrupt, and Shield Slam dispel counts are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Relentless 76.78% active time drove a 44:29 speed clear:", "Time is money, friend—and Aludra refused to waste a second staring at empty corridors, keeping the whole party in high-DPS rhythm from pull 1 to the final boss!"),
                ("198.4 DPS from the Prot Tank slot (529.7k):", "Nearly broke 200 DPS with a shield equipped—out-damaging Shadow Priest Pill Papa and locking down rock-solid threat with WoW Forever’s <strong>+80% Defensive Stance threat</strong> and Defensive <strong>Thunder Clap</strong>!"),
                ("Spotless 0-death tanking:", "Absorbed every Stratholme boss and chain-pulled undead pack without a single personal death or wipe."),
            ],
            "fixes": [
                ("Bash Mind Flay casters to keep Sylvie upright (21:10 Mind Flay):", "With 4 of 5 players finishing deathless, one extra <strong>Shield Bash</strong> or LoS tuck on Mind Flay casters would have delivered a pristine 0-death dungeon!"),
                ("Milk Shield Slam’s free offensive dispel on every pack:", "In WoW Forever (1.60.1), <strong>Shield Slam carries a 50% offensive magic dispel on a 6s CD</strong>. Stripping enemy magic buffs passively saves healer mana and speeds up kills even more!"),
                ("0 WCL Potions—spend a silver to push sub-40 minutes:", "WoW Forever grants <strong>unlimited potions per fight (2m CD)</strong> and decoupled <strong>15-min Shield Wall / Recklessness</strong>. Popping a cheap Stoneshield or Healing Pot lets you pull even bigger undead packs cleanly!"),
            ],
        },
        {
            "num": 4, "name": "Pill Papa", "spec": "Shadow Priest", "ilvl": "ilvl 53", "role": "RANGED",
            "run_label": "Stratholme Clear 2 (44:29 · 5-man)",
            "kpis": [
                ("Strat 2 Damage", "481.3k", "180.3 DPS at ilvl 53!"),
                ("Deaths", "0", "Zero repair bills!"),
                ("Dispels / Int.", "4 / 0", "4 dispels · 0 interrupts"),
                ("VE Healing", "37.7k", "58.85% OH (VE passive)"),
            ],
            "opener": "Hold the presses in Gadgetzan—<strong>Pill Papa</strong> (Shadow Priest, ilvl 53) walked into Stratholme wearing the <strong>lowest ilvl gear in the entire 5-man</strong>, pumped a crisp <strong>180.3 DPS (481.3k)</strong>, pitched in <strong>4 dispels</strong> and <strong>37.7k Vampiric Embrace healing</strong>, and finished with a spotless <strong>0 deaths</strong>! Only <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>, and trailing co-Shadow Priest Los Pants by 26.1 DPS give the Cartel auditor anything to grumble about!",
            "ledger": [
                ("Damage & Passive Healing:", "<strong>481.3k total damage</strong> (<strong>180.3 DPS</strong> at ilvl 53!), plus <strong>37.7k passive Vampiric Embrace healing</strong> (58.85% OH — completely normal for VE passive!)."),
                ("Survival & Utility (Exact 1-Run Totals):", "<strong>0 deaths</strong> (zero repair copper!), <strong>4 dispels</strong>, <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>."),
            ],
            "well": [
                ("Spotless 0-death run (zero repair bills!):", "Kept his health bar above zero for all 44 minutes and 29 seconds of a fast-paced chain-pull clear. That’s Steamwheedle-grade fiscal responsibility!"),
                ("Punched well above ilvl 53 gear (180.3 DPS / 481.3k):", "Delivered nearly half a million damage in a sub-45-minute clear despite being the lowest-geared player in the party."),
                ("Helped on dispels (4) & passive VE sustain (37.7k):", "Didn’t tunnel-vision meters—helped scrub Stratholme Magic/Disease debuffs (note: Priests can’t dispel Poison in Forever) and fed 37.7k passive Vampiric Embrace healing into the party!"),
            ],
            "fixes": [
                ("Step up on Interrupts & Dispels (0 kicks, 4 dispels):", "With Sylvie dying to a <strong>21:10 Mind Flay</strong>, grabbing <strong>Silence</strong> (if Shadow-talented) and stripping more enemy Magic buffs and Diseases takes huge pressure off the solo healer!"),
                ("Close the 26.1 DPS gap behind twin Shadow Priest Los Pants (180.3 vs 206.4):", "Watch a sneaky WoW Forever mechanic: <strong>Shadow Weaving benefits ONLY the casting Priest</strong> (3%/stack) and <strong>Dark Inspiration doesn’t stack</strong> across two Shadow Priests—stack your own Weaving early and weave <strong>Shadow Word: Death</strong> on executes!"),
                ("0 WCL Potions—spend a few silver on Mana Pots:", "Even a deathless 44:29 run gets faster with <strong>unlimited 2m-CD Mana Potions</strong>, separate-CD Runes, and universal <strong>Fear Ward</strong> (doesn’t break Shadowform in Forever!)."),
            ],
        },
        {
            "num": 5, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "run_label": "Stratholme Clear 2 (44:29 · Solo Healer)",
            "kpis": [
                ("Effective Healing", "355.8k", "133.3 HPS — solo-healed!"),
                ("Overhealing", "53.00%", "Over half poured into full bars!"),
                ("Deaths", "1", "21:10 Mind Flay — ONLY death!"),
                ("WCL Potions", "0", "0 WCL summary pots"),
            ],
            "opener": "Well, well—<strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61) solo-healed a blazing <strong>44:29 speed clear</strong> with <strong>0 wipes</strong> and kept all four teammates <strong>100% deathless</strong>! Now hand over the Cartel fine: <strong>53.00% overheal</strong>—literally more than half your healing watering full health bars—plus eating the <strong>ONLY death of the entire run (21:10 Mind Flay)</strong> and logging <strong>0 WCL summary potions</strong>! Trim the HoT spam and duck the purple beams!",
            "ledger": [
                ("Solo-Healing Output:", "<strong>355.8k effective healing</strong> (<strong>133.3 HPS</strong>) with <strong>53.00% overheal</strong> keeping all 4 DPS/Tank teammates completely deathless across a 44:29 sprint."),
                ("Deaths & Utility Note:", "<strong>1 death</strong> (<strong>21:10 Mind Flay</strong> — the run’s sole casualty!), <strong>0 interrupts</strong>, <strong>0 WCL summary potions</strong>. Exact single-run dispel and damage totals are not split per run in the WCL summary ledger."),
            ],
            "well": [
                ("Kept all 4 teammates 100% deathless on a 44:29 speed pace:", "Matched Aludra’s relentless 76.78% active chain-pulling without ever letting the tank or any DPS hit the floor!"),
                ("Solo-healed a 0-wipe full clear (355.8k / 133.3 HPS):", "Anchored the entire backline cleanly while letting dual Shadow Priests’ passive Vampiric Embrace help cushion chip damage."),
                ("Zero downtime bottleneck:", "Kept mana moving fast enough to support a sub-45-minute clear from start to finish."),
            ],
            "fixes": [
                ("Slash the 53.00% overheal (especially with 2 Shadow Priests!):", "Yes, WoW Forever’s passive Resto Druid <strong>Bloom</strong> naturally bumps overheal when HoTs expire on topped players—fair accounting!—but with TWO Shadow Priests feeding passive <strong>Vampiric Embrace</strong> healing (Pill Papa alone did 37.7k!), <strong>53.00% OH</strong> means way too many HoTs/Wild Growths on full bars. Downrank or cancel-cast!"),
                ("Duck the 21:10 Mind Flay (lone death of the run!):", "Getting melted by Mind Flay when nobody else died all dungeon is an avoidable repair bill. Line-of-sight caster packs, pop <strong>Barkskin</strong> early, and yell for Sorry’s Kick or Los Pants’s Silence!"),
                ("0 WCL Potions—carry Mana & Health Pots for speed pulls:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. One 20-silver Healing Potion at 21:10 would have made this a spotless 0-death speed clear!"),
            ],
        },
    ],
}


def render_roster_table(rows):
    out = []
    for name, spec, role, ilvl, output, intr, disp, deaths in rows:
        rc = ROLE_CLASS[role]
        out.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><br><span class="sub-spec">{spec}</span></td>
          <td><span class="role-pill {rc}">{role}</span></td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{output}</td>
          <td class="num">{intr}</td>
          <td class="num">{disp}</td>
          <td class="num">{deaths}</td>
        </tr>""")
    return "\n".join(out)


def render_player_page(run, p, page_num, total_pages):
    rc = ROLE_CLASS[p["role"]]
    total_players = len(run["players"])
    kpis_html = "\n".join(
        f"""<div class="kpi-tile">
              <div class="kpi-label">{lbl}</div>
              <div class="kpi-val">{val}</div>
              <div class="kpi-sub">{sub}</div>
            </div>"""
        for lbl, val, sub in p["kpis"]
    )
    ledger_html = "\n".join(
        f"""<li><span class="lead">{lead}</span> {body}</li>"""
        for lead, body in p["ledger"]
    )
    well_html = "\n".join(
        f"""<li><span class="lead-well">{lead}</span> {body}</li>"""
        for lead, body in p["well"]
    )
    fixes_html = "\n".join(
        f"""<li><span class="fix-num">{i}</span><div class="fix-body"><span class="lead-fix">{lead}</span> {body}</div></li>"""
        for i, (lead, body) in enumerate(p["fixes"], 1)
    )
    last_cls = " last-page" if page_num == total_pages else ""
    return f"""
    <section class="page{last_cls}">
      <div class="page-inner">
        <header class="player-header">
          <div class="ph-left">
            <div class="ph-eyebrow">STEAMWHEEDLE CARTEL AUDIT · {run['eyebrow_run']} · #{p['num']} OF {total_players}</div>
            <div class="ph-title-row">
              <h1>{p['name']}</h1>
              <span class="role-pill {rc}">{p['role']}</span>
            </div>
            <div class="ph-meta">{p['spec']} &nbsp;·&nbsp; <strong>{p['ilvl']}</strong> &nbsp;·&nbsp; {p['run_label']} &nbsp;·&nbsp; Sun, Dec 20, 2026</div>
          </div>
          <div class="kpi-strip">
            {kpis_html}
          </div>
        </header>

        <div class="opener-box">
          {p['opener']}
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-navy"></span>Run Ledger &amp; Verified Numbers</h2>
          <ul class="boss-list">
            {ledger_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What They Did Really Well</h2>
          <ul class="well-list">
            {well_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Biggest Fixes for Next Run</h2>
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
    cover_roast_html = (
        f'<div class="cover-roast-box">{run["cover_roast"]}</div>'
        if run.get("cover_roast")
        else ""
    )
    table_cls = "roster-table compact" if run["compact_table"] else "roster-table"
    player_pages_html = "\n".join(
        render_player_page(run, p, i + 2, total_pages)
        for i, p in enumerate(run["players"])
    )

    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{run['doc_title']}</title>
<style>{CSS}</style>
</head>
<body>

  <!-- PAGE 1: COVER / RUN LEDGER -->
  <section class="page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-eyebrow">{run['banner_eyebrow']}</div>
        <div class="cover-title">{run['banner_title']}</div>
        <div class="cover-sub">{run['banner_sub']}</div>
      </div>

      <div class="summary-grid">
        {cards_html}
      </div>

      <div class="encounter-strip">
        {strip_html}
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>{run['table_title']}</div>
      <table class="{table_cls}">
        <thead>
          <tr>
            <th>Player &amp; Spec</th>
            <th>Role</th>
            <th class="num">ilvl</th>
            <th>Verified Run Output</th>
            <th class="num">Int.</th>
            <th class="num">Disp.</th>
            <th class="num">Deaths</th>
          </tr>
        </thead>
        <tbody>
          {render_roster_table(run['roster_rows'])}
        </tbody>
      </table>
      <div class="table-footnote">
        {run['table_footnote']}
      </div>

      {cover_roast_html}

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
        "google-chrome",
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={run['pdf_path']}",
        f"file://{run['html_path']}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Chrome failed for {run['pdf_path']}: {res.stderr}")
    size = os.path.getsize(run["pdf_path"])
    print(f"Built {run['pdf_path']} ({size:,} bytes, expected {total_pages} pages)")


if __name__ == "__main__":
    for run in (UBRS_RUN, STRAT1_RUN, STRAT2_RUN):
        build_pdf(run)
