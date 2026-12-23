import os
import subprocess

ROLE_CLASS = {
    "TANK": "badge-tank",
    "MELEE": "badge-melee",
    "RANGED": "badge-ranged",
    "HEALER": "badge-healer",
}


def grade_class(grade: str) -> str:
    g = grade.strip().upper()
    if g.startswith("S"):
        return "g-s"
    if g.startswith("A"):
        return "g-a"
    if g.startswith("B"):
        return "g-b"
    if g.startswith("C"):
        return "g-c"
    if g.startswith("D"):
        return "g-d"
    if g.startswith("F"):
        return "g-f"
    return "g-na"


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
    font-size: 9pt;
    line-height: 1.38;
  }

  .page {
    width: 8.5in;
    height: 11in;
    padding: 0.36in 0.42in 0.30in 0.42in;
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

  /* Grade Colors (F through S+) */
  .g-s  { background: linear-gradient(135deg, #4c1d95 0%, #6d28d9 100%); color: #fef08a; border-color: #f59e0b; }
  .g-a  { background: #d1fae5; color: #065f46; border-color: #34d399; }
  .g-b  { background: #e0f2fe; color: #075985; border-color: #38bdf8; }
  .g-c  { background: #fef3c7; color: #92400e; border-color: #fbbf24; }
  .g-d  { background: #ffedd5; color: #9a3412; border-color: #fb923c; }
  .g-f  { background: #fee2e2; color: #991b1b; border-color: #f87171; }
  .g-na { background: #f1f5f9; color: #475569; border-color: #cbd5e1; }

  /* Cover Banner */
  .cover-banner {
    background: linear-gradient(135deg, #0f172a 0%, #13382c 68%, #1b4332 100%);
    color: #ffffff;
    border-radius: 8px;
    padding: 12px 16px 11px 16px;
    margin-bottom: 9px;
    border-bottom: 3px solid #f59e0b;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }
  .cover-banner-left { flex: 1; }
  .cover-eyebrow {
    font-size: 6.9pt;
    letter-spacing: 1.15px;
    text-transform: uppercase;
    color: #fcd34d;
    font-weight: 700;
    margin-bottom: 2px;
  }
  .cover-title {
    font-size: 13.8pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    line-height: 1.14;
    margin-bottom: 3px;
  }
  .cover-sub {
    font-size: 7.5pt;
    color: #cbd5e1;
  }
  .auditor-stamp {
    background: rgba(255, 255, 255, 0.08);
    border: 1.5px solid #f59e0b;
    border-radius: 6px;
    padding: 6px 10px;
    text-align: right;
    white-space: nowrap;
  }
  .stamp-label {
    font-size: 6.0pt;
    letter-spacing: 0.9px;
    text-transform: uppercase;
    color: #fcd34d;
    font-weight: 700;
  }
  .stamp-name {
    font-size: 9.8pt;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.18;
  }
  .stamp-role {
    font-size: 6.4pt;
    color: #cbd5e1;
  }

  .summary-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 7px;
    margin-bottom: 8px;
  }
  .stat-card {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1e3a5f;
    border-radius: 6px;
    padding: 6px 8px;
  }
  .stat-card.accent-green { border-top-color: #059669; }
  .stat-card.accent-amber { border-top-color: #d97706; }
  .stat-card.accent-red   { border-top-color: #dc2626; }
  .stat-label {
    font-size: 6.3pt;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    color: #64748b;
    font-weight: 700;
    margin-bottom: 1px;
  }
  .stat-val {
    font-size: 11.4pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }
  .stat-sub {
    font-size: 6.7pt;
    color: #475569;
    margin-top: 1.5px;
  }

  .encounter-strip {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 7px;
    margin-bottom: 8px;
  }
  .enc-box {
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 6px 8px;
    background: #ffffff;
  }
  .enc-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 4px;
    margin-bottom: 2.5px;
  }
  .enc-name {
    font-size: 7.7pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }
  .enc-tag {
    font-size: 5.9pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 10px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }
  .tag-kill  { background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }
  .tag-mixed { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
  .tag-red   { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
  .enc-desc {
    font-size: 6.9pt;
    color: #475569;
    line-height: 1.3;
  }

  .cover-sec-title {
    font-size: 8.4pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  table.roster-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 7.15pt;
    margin-bottom: 4px;
    border: 1px solid #cbd5e1;
  }
  table.roster-table.compact {
    font-size: 6.95pt;
  }
  table.roster-table thead th {
    background: #0f172a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 4px 5.5px;
    font-size: 6.3pt;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }
  table.roster-table thead th.num,
  table.roster-table thead th.center { text-align: center; }
  table.roster-table thead th.right { text-align: right; }
  table.roster-table tbody td {
    padding: 4.5px 5.5px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: middle;
  }
  table.roster-table.compact tbody td {
    padding: 2.9px 5px;
  }
  table.roster-table tbody tr:nth-child(even) {
    background: #f8fafc;
  }
  table.roster-table td.num {
    text-align: right;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  table.roster-table td.center {
    text-align: center;
    white-space: nowrap;
  }
  table.roster-table td.col-name { line-height: 1.14; }
  .sub-spec {
    font-size: 6.2pt;
    color: #64748b;
  }
  .col-stat {
    font-weight: 600;
    color: #1e293b;
  }
  .delta-pos { color: #059669; font-weight: 700; }
  .delta-neg { color: #dc2626; font-weight: 700; }
  .delta-mid { color: #b45309; font-weight: 700; }

  .grade-pill {
    display: inline-block;
    font-size: 6.8pt;
    font-weight: 800;
    padding: 1.5px 6px;
    border-radius: 4px;
    border: 1px solid transparent;
    min-width: 24px;
    text-align: center;
    line-height: 1.2;
  }

  .benchmark-note {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3.5px solid #0f766e;
    border-radius: 4px;
    padding: 4.5px 8px;
    font-size: 6.55pt;
    color: #334155;
    line-height: 1.3;
    margin-bottom: 6px;
  }
  .legend-inline {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-left: 6px;
  }
  .legend-chip {
    display: inline-block;
    font-size: 5.9pt;
    font-weight: 800;
    padding: 0.5px 4px;
    border-radius: 3px;
    border: 1px solid transparent;
  }

  .table-footnote {
    font-size: 6.35pt;
    color: #64748b;
    margin-bottom: 7px;
    line-height: 1.28;
  }

  .cover-roast-box {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 4px solid #b45309;
    border-radius: 0 6px 6px 0;
    padding: 7px 10px;
    font-size: 7.75pt;
    line-height: 1.35;
    color: #0f172a;
    margin-bottom: 8px;
  }

  .takeaways-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 7px;
  }
  .takeaway-card {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3.5px solid #d97706;
    border-radius: 6px;
    padding: 6.5px 8px;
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
    font-size: 6.1pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    color: #92400e;
    margin-bottom: 1.5px;
  }
  .tk-red .tk-num   { color: #991b1b; }
  .tk-navy .tk-num  { color: #1e3a5f; }
  .tk-green .tk-num { color: #065f46; }
  .tk-title {
    font-size: 7.7pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 2px;
    line-height: 1.18;
  }
  .tk-body {
    font-size: 6.95pt;
    color: #334155;
    line-height: 1.32;
  }

  /* Role Badges */
  .role-badge {
    display: inline-block;
    font-size: 6.0pt;
    font-weight: 800;
    padding: 1.5px 5px;
    border-radius: 10px;
    letter-spacing: 0.35px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  .badge-tank   { background: #dbeafe; color: #1e40af; border: 1px solid #93c5fd; }
  .badge-melee  { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
  .badge-ranged { background: #ede9fe; color: #5b21b6; border: 1px solid #c4b5fd; }
  .badge-healer { background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }

  /* Player Pages */
  .player-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 8px;
    border-bottom: 2.5px solid #0f172a;
    margin-bottom: 9px;
    gap: 10px;
  }
  .player-header-left { flex: 1; }
  .player-eyebrow {
    font-size: 6.8pt;
    font-weight: 700;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 2px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .player-name {
    font-size: 16.5pt;
    font-weight: 900;
    color: #0f172a;
    line-height: 1.08;
    letter-spacing: -0.35px;
  }
  .player-meta {
    font-size: 8.1pt;
    color: #475569;
    font-weight: 600;
    margin-top: 2px;
  }
  .overall-grade-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-width: 82px;
    padding: 5px 10px;
    border-radius: 8px;
    border: 2px solid transparent;
    text-align: center;
  }
  .og-label {
    font-size: 5.8pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    opacity: 0.85;
  }
  .og-val {
    font-size: 20pt;
    font-weight: 900;
    line-height: 1.05;
    letter-spacing: -0.5px;
  }

  /* 5-Category Grade Strip */
  .grade-strip {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 6px;
    margin-bottom: 9px;
  }
  .cat-card {
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 5.5px 6px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
  }
  .cat-name {
    font-size: 6.1pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    color: #475569;
    margin-bottom: 3px;
    line-height: 1.15;
  }
  .cat-pill {
    font-size: 10.5pt;
    font-weight: 900;
    padding: 1.5px 9px;
    border-radius: 5px;
    border: 1.5px solid transparent;
    min-width: 36px;
    line-height: 1.15;
    margin-bottom: 3px;
  }
  .cat-note {
    font-size: 6.2pt;
    color: #475569;
    line-height: 1.18;
  }

  /* Zazzik Opening Roast */
  .opener-box {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 4.5px solid #b45309;
    border-radius: 0 6px 6px 0;
    padding: 8px 11px;
    font-size: 8.45pt;
    line-height: 1.42;
    color: #0f172a;
    margin-bottom: 9px;
  }
  .opener-tag {
    display: inline-block;
    font-size: 6.4pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #92400e;
    margin-bottom: 2px;
  }

  /* Per-Run Numbers Table */
  table.metrics-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 7.55pt;
    margin-bottom: 9px;
    border: 1px solid #cbd5e1;
  }
  table.metrics-table thead th {
    background: #1e293b;
    color: #ffffff;
    font-size: 6.4pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.35px;
    padding: 4.5px 7px;
    text-align: left;
  }
  table.metrics-table tbody td {
    padding: 5.5px 7px;
    background: #f8fafc;
    color: #0f172a;
    vertical-align: top;
    border-right: 1px solid #e2e8f0;
    line-height: 1.3;
  }
  table.metrics-table tbody td:last-child { border-right: none; }
  .m-big {
    font-size: 9.2pt;
    font-weight: 800;
    color: #0f172a;
    display: block;
  }
  .m-sub {
    font-size: 6.65pt;
    color: #475569;
    display: block;
    margin-top: 1px;
  }

  .section {
    margin-bottom: 8.5px;
  }
  .sec-title {
    font-size: 8.6pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 4.5px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .sec-bar {
    display: inline-block;
    width: 3.5px;
    height: 11px;
    border-radius: 2px;
  }
  .bar-navy    { background: #1e3a5f; }
  .bar-emerald { background: #059669; }
  .bar-amber   { background: #d97706; }
  .bar-red     { background: #dc2626; }

  ul.well-list, ol.fix-list {
    margin: 0;
    padding-left: 16px;
  }
  ul.well-list li {
    margin-bottom: 4.5px;
    font-size: 8.15pt;
    line-height: 1.38;
    color: #1e293b;
  }
  ol.fix-list li {
    margin-bottom: 6px;
    font-size: 8.2pt;
    line-height: 1.4;
    color: #1e293b;
  }
  ul.well-list li strong, ol.fix-list li strong {
    color: #0f172a;
  }

  .page-footer {
    margin-top: auto;
    padding-top: 5px;
    border-top: 1px solid #cbd5e1;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 6.6pt;
    color: #64748b;
  }
"""


# ==============================================================================
# RUN 1: UPPER BLACKROCK SPIRE (fight=3) — 11 PAGES (Cover + 10 Players)
# Strictly UBRS only! ZERO mentions of Stratholme anywhere.
# ==============================================================================
UBRS_RUN = {
    "pdf_path": "/workspace/ubrs-2026-12-20-zazzik-roast.pdf",
    "html_path": "/workspace/ubrs-2026-12-20-zazzik-roast.html",
    "doc_title": "Upper Blackrock Spire — Zazzik Wizenblatt Graded Roast & Audit · Sun, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Upper Blackrock Spire — Zazzik’s Graded Roast & Audit",
    "banner_sub": "Sun, Dec 20, 2026 (6:50 PM CT) &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 1:02:02 &nbsp;·&nbsp; 10-Man &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=3)",
    "footer_label": "Audited & Signed by Zazzik Wizenblatt, Senior Raid & Dungeon Auditor, Steamwheedle Cartel · UBRS (fight=3) · Dec 20, 2026",
    "eyebrow_run": "UPPER BLACKROCK SPIRE",
    "compact_table": True,
    "summary_cards": [
        ("accent-amber", "Clock & Clear", "1:02:02", "0 wipes · 6:50 PM CT · Sluggish"),
        ("", "Total Damage", "4.91m", "1,318.6 DPS · 10-man squad"),
        ("", "Healer Output", "1.17m", "Sjock 614.4k + Sylvie 555.5k"),
        ("accent-red", "Repair Bill", "27 Deaths", "16 Melee · 3 Conflag · 2 MS"),
    ],
    "strip_boxes": [
        ("WCL Median Reality Check", "Only 2 Beat 50th%", "tag-red",
         "Against 2-week WCL Forever spec medians, only <strong>Kaze (+6.9%)</strong> and <strong>Sjock (+4.1%)</strong> cleared average—everyone else trailed by <strong>-4.1% to -40.1%</strong>!"),
        ("Blacksmith’s Jackpot", "27 Deaths", "tag-red",
         "Every single contractor hit the floor! <strong>16 Melee</strong>, <strong>3 Conflagrations</strong>, <strong>2 Mortal Strikes</strong>, <strong>2 Fire Blasts</strong>, 1 Cleave, 1 Shield Charge, 1 Fire Nova, 1 Shadow Bolt."),
        ("Miserly Potion Ledger", "0 WCL Pots*", "tag-red",
         "WCL’s Potions column printed <strong>0 across all 10</strong> (*Sorry’s cast log proves 4 Healing Pots & 5 Restore Energy). Meanwhile <strong>4 dispellers logged 0 dispels</strong>!"),
    ],
    "table_title": "10-Player UBRS Graded Payroll & WCL Forever Median Audit (fight=3)",
    # (name, spec, role, ilvl, output_html, int_str, disp_str, deaths, grade)
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "232.4 DPS vs 242.22 <span class='delta-mid'>(-4.1%)</span> · 865.1k", "—*", "—*", "2", "B"),
        ("2. Kaze Moonstalker", "BM Hunter", "RANGED", "63", "211.3 DPS vs 197.59 <span class='delta-pos'>(+6.9%)</span> · 786.5k", "0", "0", "1", "B-"),
        ("3. Aludra Vashai", "Fury Warrior", "MELEE", "62", "182.5 DPS vs 223.67 <span class='delta-neg'>(-18.4%)</span> · 679.2k", "—*", "—*", "3", "D+"),
        ("4. Sirena Celese", "Ret Paladin", "MELEE", "55", "162.3 DPS vs 219.72 <span class='delta-neg'>(-26.1%)</span> · 604.2k", "0", "0", "3", "D"),
        ("5. Shadory Santigold", "Ret Paladin", "MELEE", "55", "162.3 DPS vs 219.72 <span class='delta-neg'>(-26.1%)</span> · 603.9k", "0", "0", "3", "D"),
        ("6. Lumbro Jack", "Feral Druid", "MELEE", "60", "134.1 DPS vs 161.24 <span class='delta-neg'>(-16.8%)</span> · 31.3% act.", "0", "0", "4", "F"),
        ("7. Exige Grimshadow", "Affliction Warlock", "RANGED", "52–53", "126.1 DPS vs 210.37 <span class='delta-neg'>(-40.1%)</span> · 469.2k", "0", "—*", "4", "F"),
        ("8. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "57", "104.1 DPS vs 137.79 <span class='delta-neg'>(-24.5%)</span> · 387.5k", "—*", "—*", "2", "C-"),
        ("9. Sjock Sparkypants", "Resto Shaman (0/10/41)", "HEALER", "60", "165.1 HPS vs 158.56 <span class='delta-pos'>(+4.1%)</span> · 33.4% OH", "2", "0", "3", "C+"),
        ("10. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "149.2 HPS vs 187.18 <span class='delta-neg'>(-20.3%)</span> · 53.5% OH", "0", "—*", "2", "C-"),
    ],
    "table_footnote": "Audited Ledger: WCL Forever <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=3</code>, UBRS, 6:50 PM CT, Sun Dec 20, 2026; 1:02:02; 4.91m dmg / 27 deaths). *<code>—*</code> marks interrupt/dispel totals not split per run in the WCL summary for multi-session players; <code>0</code> values are 100% verified for this run. WCL Potions column = 0 for all 10 (Sorry’s cast log verifies 4 Healing Pots, 5 Restore Energy, 10 Blackhand’s Breadth).",
    "cover_roast": "<strong>Zazzik Wizenblatt’s Verdict:</strong> Twenty-seven deaths in a zero-wipe Blackrock Spire?! By the profits of Gadgetzan, you paid the Blackrock blacksmith more copper than you looted off General Drakkisath! Only <strong>Kaze (+6.9%)</strong> and <strong>Sjock (+4.1%)</strong> even cleared the WCL Forever spec median, <strong>Sorry Apslar</strong> was the lone soul actually drinking potions, and half the melee line treated Blackhand cleave like a complimentary Ratchet massage. Read your grades, fix your buttons, and stop billing the Cartel for overtime!",
    "takeaways": [
        ("tk-red", "Audit Finding 1 · Repair Bleed", "16 Melee Deaths = Free Blacksmith Gold",
         "Sixteen of 27 deaths were raw Melee hits! Remember: <strong>no Blessing of Salvation in WoW Forever</strong>—give Nvek 2 seconds on pull, stand behind dragons, and stop ripping cleave!"),
        ("tk-navy", "Audit Finding 2 · Zero-Dispel Club", "4 Dispellers Logged 0 Dispels!",
         "<strong>Sirena, Shadory, Lumbro, and Sjock</strong> all posted <strong>0 dispels</strong> across 62 minutes—while Main Tank Nvek died under an undispelled <strong>Curse of Thorns</strong> at 10:41!"),
        ("tk-amber", "Audit Finding 3 · Hoarded Potions", "Unlimited 2m Pots—Use ’Em!",
         "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Sitting on 0 WCL pots while dying 27 times is financial malpractice!"),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "overall": "B",
            "cats": [
                ("Output vs. Median", "B+", "-4.1% @ ilvl 56"),
                ("Uptime & Pace", "C+", "38.21% active"),
                ("Survivability", "C-", "2 late deaths"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "A-", "4 Pots·5 Eng·10 BB"),
            ],
            "opener": "Time is money, friend, and <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56) is the only contractor in Blackrock Spire who didn’t try to embezzle his retainer—mostly because he actually bought his own potions! Finishing <strong>#1 in the raid at 232.4 DPS</strong> while wearing ilvl 56 gear puts him just <strong>-4.1% shy of the all-ilvl WCL Forever Combat Rogue median (242.22 DPS)</strong>. Still, don’t ask Zazzik for a bonus yet: <strong>38.21% active time</strong> means you stood around watching paint dry between packs, and two sloppy late deaths (<strong>45:33 Fire Blast</strong>, <strong>56:46 Mortal Strike</strong>) still fed the blacksmith!",
            "metrics": [
                ("865.1k", "232.4 DPS (#1 in UBRS)"),
                ("242.22 DPS", "Combat Rogue (n=23,707)"),
                ("<span class='delta-mid'>-4.1%</span>", "Wearing ilvl 56 gear"),
                ("38.21% Act. · 2D", "45:33 FB · 56:46 MS"),
                ("4/5/10 Casts", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Out-pumped the ilvl 60–63 crowd at ilvl 56 (232.4 DPS / -4.1% vs all-ilvl median):", "Finishing within 4.1% of the all-ilvl Rogue median while wearing ilvl 56 blues—and beating ilvl 63 Kaze by +78.6k—is lean goblin margin."),
                ("Actually opened his coin purse for consumables (4 Healing Pots, 5 Restore Energy, 10 Blackhand’s Breadth):", "The only player in the cast audit proven to press potions and trinkets on cooldown instead of hoarding them for the next expansion."),
            ],
            "fixes": [
                ("Quit eating late-Spire burst (45:33 Fire Blast & 56:46 Mortal Strike):", "You survived the first 45 minutes cleanly, then handed the repair goblin two late invoices. You have <strong>Evasion</strong>, <strong>Vanish</strong>, and Forever’s 2m-CD Healing Potions—neither a stray Fire Blast nor a Mortal Strike should flatten a Rogue."),
                ("Fix that 38.21% active time & stack WoW Forever double-imbues:", "Nearly 62% of the clock spent not swinging is why you fell 9.8 DPS short of the median. In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones and Windfury Totem</strong>, and <strong>Expose Armor coexists with Sunder Armor</strong>—stack every copper!"),
                ("Abuse separate 2m consumable CDs & feed Blade Flurry with Shank:", "In Forever, <strong>Potions (2m CD)</strong> and <strong>Thistle Tea / Healthstones / Runes (separate 2m CD)</strong> never share a lockout, and <strong>Shank</strong> funnels free Energy straight into Blade Flurry cleaves."),
            ],
        },
        {
            "num": 2, "name": "Kaze Moonstalker", "spec": "Beast Mastery Hunter", "ilvl": "ilvl 63", "role": "RANGED",
            "overall": "B-",
            "cats": [
                ("Output vs. Median", "A-", "+6.9% vs median"),
                ("Uptime & Pace", "C", "37.31% active"),
                ("Survivability", "B-", "1 late death"),
                ("Utility (Kicks/Disp.)", "N/A", "No BM kick/disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Well, well—<strong>Kaze Moonstalker</strong> (BM Hunter, ilvl 63) strutted into Blackrock Spire wearing the <strong>richest ilvl 63 gear in the entire 10-man</strong>, cleared the WCL Forever BM Hunter median by <strong>+6.9% (211.3 vs 197.59 DPS)</strong>, and somehow STILL got out-damaged by an ilvl 56 Rogue! Why? Because <strong>37.31% active time</strong> means your bowstring was napping for nearly two-thirds of the dungeon, you logged <strong>0 WCL summary potions</strong>, and you ate a <strong>1:00:38 Conflagration</strong> ninety seconds before the finish line!",
            "metrics": [
                ("786.5k", "211.3 DPS (#2 in UBRS)"),
                ("197.59 DPS", "BM Hunter (n=11,802)"),
                ("<span class='delta-pos'>+6.9%</span>", "Highest gear: ilvl 63"),
                ("37.31% Act. · 1D", "1:00:38 Conflagration"),
                ("0 Int · 0 Disp", "0 WCL Pots (N/A util)"),
            ],
            "well": [
                ("Only DPS to beat the WCL Forever spec median (+6.9% / 211.3 DPS):", "Cleared the 197.59 BM Hunter median cleanly and carried #2 overall raid damage (786.5k)."),
                ("Lowest repair bill in a 27-death bloodbath (1 death):", "Stayed upright for an entire hour before finally eating Drakkisath’s 1:00:38 Conflagration."),
            ],
            "fixes": [
                ("Wake up that Auto Shot! (37.31% active at ilvl 63 is criminal):", "You out-geared Sorry Apslar by 7 item levels and lost by 78.6k damage because you were idle 62.7% of the run. Pre-position before packs die and keep your pet glued to targets—at ilvl 63 you should be pushing 250+ DPS!"),
                ("Stop hoarding potions like a Booty Bay miser (0 WCL pots):", "In WoW Forever (1.60.1), <strong>Potions have an unlimited 2m CD</strong> and Runes sit on a separate 2m CD. Even cheap Mana/Agility potions pay for themselves in faster clears."),
                ("Dodge Drakkisath’s 1:00:38 Conflagration & track Forever pet buffs:", "Conflagration at 1:00:38 ruined a spotless 0-death invoice—keep Feign Death ready on threat spikes and weave <strong>Steady Shot / Kill Command</strong> cleanly between Auto Shots without clipping swings."),
            ],
        },
        {
            "num": 3, "name": "Aludra Vashai", "spec": "Fury Warrior", "ilvl": "ilvl 62", "role": "MELEE",
            "overall": "D+",
            "cats": [
                ("Output vs. Median", "C-", "-18.4% @ ilvl 62"),
                ("Uptime & Pace", "C+", "40.41% active"),
                ("Survivability", "D", "3 deaths"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Explain this invoice to Zazzik, <strong>Aludra Vashai</strong>: you walked into Blackrock Spire wearing <strong>ilvl 62 Fury gear</strong>—the #2 fattest gear score in the raid—and delivered <strong>182.5 DPS</strong>, a hefty <strong>-18.4% BELOW the all-ilvl WCL Forever Fury Warrior median (223.67 DPS)</strong>! Sure, <strong>40.41% active</strong> was technically the highest DPS uptime in this sleepy raid, which is like bragging you’re the tallest goblin in Ratchet. Three deaths (<strong>10:30 Melee</strong>, <strong>45:51 Fire Blast</strong>, <strong>56:51 Conflagration</strong>) and <strong>0 WCL potions</strong> turned an ilvl 62 Ferrari into a smoking shredder!",
            "metrics": [
                ("679.2k", "182.5 DPS (#3 in UBRS)"),
                ("223.67 DPS", "Fury Warrior (n=18,129)"),
                ("<span class='delta-neg'>-18.4%</span>", "#2 gear: ilvl 62"),
                ("40.41% Act. · 3D", "Melee · FB · Conflag"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Highest DPS active time in the raid (40.41%) & #3 damage (679.2k):", "At least you stayed moving between packs better than the rest of the melee line."),
                ("Zero-wipe contribution across the Spire:", "Kept swinging through Rend and The Beast despite three costly floor naps."),
            ],
            "fixes": [
                ("Close the -18.4% gap at ilvl 62—stop dying on pulls (3 deaths):", "Dying to <strong>10:30 Melee</strong>, <strong>45:51 Fire Blast</strong>, and <strong>56:51 Conflagration</strong> kills your Rage pool and costs you 40+ DPS. Remember: <strong>no Blessing of Salvation in WoW Forever</strong>—give Nvek 2 seconds on pull, then unload behind the mob!"),
                ("Zero WCL potions on a Fury Warrior?! Drink up!:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong>—<strong>Mighty Rage Potions</strong> and <strong>Healing Potions</strong> are dirt cheap compared to three plate repair bills, and Forever’s <strong>15-min decoupled Recklessness / Shield Wall</strong> should actually be pressed!"),
                ("Stack WoW Forever melee multipliers to blow past 223.7 DPS:", "Remember <strong>Sharpening/Weightstones stack with Windfury Totem</strong> in Forever (1.60.1). Keep <strong>Battle Shout</strong> up, spam <strong>Whirlwind + Cleave</strong> on 2+ Blackrock packs, and stop letting an ilvl 56 Rogue lap you by 50 DPS!"),
            ],
        },
        {
            "num": 4, "name": "Sirena Celese", "spec": "Retribution Paladin", "ilvl": "ilvl 55", "role": "MELEE",
            "overall": "D",
            "cats": [
                ("Output vs. Median", "D+", "-26.1% @ ilvl 55"),
                ("Uptime & Pace", "C-", "Slow 1:02 pace"),
                ("Survivability", "D", "3 deaths"),
                ("Utility (Kicks/Disp.)", "F", "0 Cleanse in 62m!"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Congratulations, <strong>Sirena Celese</strong> (Retribution Paladin, ilvl 55)—you beat your twin Ret Paladin Shadory by literally <strong>300 damage</strong> (604.2k vs 603.9k), which is like winning a footrace in Un’Goro tar! Against the actual WCL Forever Ret Paladin median (<strong>219.72 DPS</strong>), your <strong>162.3 DPS</strong> landed a painful <strong>-26.1% in the red</strong>. Wearing ilvl 55 gear explains part of the shortfall, sure—but <strong>3 deaths</strong> (10:58 Melee, 55:56 Mortal Strike, 57:07 Melee), <strong>0 Cleanse dispels</strong> across 62 minutes, and <strong>0 WCL potions</strong> are pure goblin-grade negligence!",
            "metrics": [
                ("604.2k", "162.3 DPS (#4 in UBRS)"),
                ("219.72 DPS", "Ret Paladin (n=19,960)"),
                ("<span class='delta-neg'>-26.1%</span>", "Wearing ilvl 55 gear"),
                ("3 Deaths", "10:58 · 55:56 MS · 57:07"),
                ("0 Disp · 0 Pots", "0 Int (no Ret kick)"),
            ],
            "well": [
                ("Out-damaged higher-geared ilvl 60 Lumbro Jack by +105k:", "Even at ilvl 55, you still put 604.2k on the board and edged out your twin Ret Paladin."),
                ("Brought Paladin Blessings & Auras to a 0-wipe clear:", "Blessing of Kings/Might/Wisdom kept the 10-man running smoothly."),
            ],
            "fixes": [
                ("Bind Cleanse! ZERO dispels in 62 minutes is an automatic F:", "Paladins have one of the best dispels in Azeroth (Poison, Disease, Magic), yet you pressed Cleanse <strong>ZERO times</strong> all hour. One GCD saves healers thousands of mana and keeps tanks alive!"),
                ("Three deaths—including back-to-back deaths at 55:56 & 57:07:", "You have <strong>Divine Shield (Bubble)</strong> and <strong>Lay on Hands</strong>! Eating a 55:56 Mortal Strike and a 57:07 Melee swing means you died with your panic buttons collecting dust. Wait 2 seconds on pull (no Salvation in Forever!)."),
                ("Close the -26.1% Ret gap with Forever’s Crusader Strike & 2m Pots:", "In WoW Forever (1.60.1), keep <strong>Crusader Strike</strong>, <strong>Judgement</strong>, and <strong>Consecration</strong> rolling on cooldown, slap a <strong>Weightstone/Sharpening Stone</strong> on your 2-hander (stacks with Windfury!), and actually drink Mana/Healing Potions (2m CD)!"),
            ],
        },
        {
            "num": 5, "name": "Shadory Santigold", "spec": "Retribution Paladin", "ilvl": "ilvl 55", "role": "MELEE",
            "overall": "D",
            "cats": [
                ("Output vs. Median", "D+", "-26.1% @ ilvl 55"),
                ("Uptime & Pace", "C-", "Slow 1:02 pace"),
                ("Survivability", "D", "3 Melee deaths"),
                ("Utility (Kicks/Disp.)", "F", "0 Cleanse in 62m!"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Double trouble in Blackrock Spire! <strong>Shadory Santigold</strong> (Retribution Paladin, ilvl 55) matched twin Sirena down to the decimal at <strong>162.3 DPS</strong>—meaning you BOTH crashed <strong>-26.1% below the WCL Forever Ret Paladin median (219.72 DPS)</strong>—and then you lost the sibling rivalry by 300 damage! Even worse: all <strong>3 of your deaths were 100% pure Melee</strong> (<strong>9:27</strong>, <strong>11:01</strong>, <strong>56:56</strong>), you logged <strong>0 Cleanse dispels</strong> across an entire hour, and you spent <strong>0 copper on WCL potions</strong>. Zazzik’s ledger is bleeding red ink!",
            "metrics": [
                ("603.9k", "162.3 DPS (#5 in UBRS)"),
                ("219.72 DPS", "Ret Paladin (n=19,960)"),
                ("<span class='delta-neg'>-26.1%</span>", "Wearing ilvl 55 gear"),
                ("3 Deaths", "9:27 · 11:01 · 56:56 Melee"),
                ("0 Disp · 0 Pots", "0 Int (no Ret kick)"),
            ],
            "well": [
                ("Beat ilvl 60 Feral Lumbro Jack (+104.7k) while wearing ilvl 55:", "At least you out-pumped teammates carrying 5 extra item levels."),
                ("Stayed alive for a clean 45-minute middle stretch (11:01 to 56:56):", "Proved you can avoid Melee cleave when you stop charging ahead of the tank."),
            ],
            "fixes": [
                ("Three pure Melee deaths (9:27, 11:01, 56:56)—use Divine Shield!:", "Two deaths in the opening 11 minutes scream opener aggro. Remember: <strong>no Blessing of Salvation in WoW Forever</strong>—let Nvek establish Threat, stand behind mobs, and hit <strong>Bubble</strong> or <strong>Blessing of Protection</strong> before you eat a repair bill!"),
                ("ZERO Cleanse dispels in 62 minutes—put it on your main bar:", "Between you and Sirena, two Paladins cast <strong>ZERO Cleanses</strong> across an hour of Blackrock Spire. Dispel poisons, diseases, and magic debuffs on sight!"),
                ("Tighten Ret rotation & drink 2m Mana Pots to climb past -26.1%:", "Even at ilvl 55, keeping <strong>Crusader Strike</strong> and <strong>Judgement</strong> glued to cooldown—backed by <strong>Windfury + Weightstone</strong> stacking and Forever’s <strong>unlimited 2m Mana Potions</strong>—will easily add 30–40 DPS."),
            ],
        },
        {
            "num": 6, "name": "Lumbro Jack", "spec": "Feral Druid", "ilvl": "ilvl 60", "role": "MELEE",
            "overall": "F",
            "cats": [
                ("Output vs. Median", "C-", "-16.8% @ ilvl 60"),
                ("Uptime & Pace", "F", "31.29% — LOWEST!"),
                ("Survivability", "F", "4 deaths (T-#1!)"),
                ("Utility (Kicks/Disp.)", "F", "0 Remove Curse!"),
                ("Prep & Consumes", "F", "0 pots (in-form!)"),
            ],
            "opener": "HOO BOY—lock the doors and call the Gadgetzan tax collector! <strong>Lumbro Jack</strong> (Feral Druid, ilvl 60) rolled in wearing <strong>ilvl 60 gear</strong> (4–5 ilvls richer than Sorry, Sirena, and Shadory) and proceeded to post the <strong>LOWEST DPS active time in the entire raid (31.29%)</strong>, trail the WCL Forever Feral median by <strong>-16.8% (134.1 vs 161.24 DPS)</strong>, tie for the <strong>worst repair bill with 4 deaths</strong> (including avoidable Fire Nova AND Conflagration!), and cast <strong>0 Remove Curses</strong> while tank Nvek died under Curse of Thorns! Straight to the Cartel audit basement!",
            "metrics": [
                ("499.2k", "134.1 DPS (#6 in UBRS)"),
                ("161.24 DPS", "Feral Druid (n=12,262)"),
                ("<span class='delta-neg'>-16.8%</span>", "Wearing ilvl 60 gear!"),
                ("31.29% Act. · 4D", "2 Melee · FN · Conflag"),
                ("0 Disp · 0 Pots", "0 Int · T-#1 worst D"),
            ],
            "well": [
                ("Brought Leader of the Pack & Mark of the Wild to the melee group:", "Your passive aura earned more copper than your claws did during 68.7% idle time."),
                ("Stayed upright for a 33-minute middle stretch (10:09 to 43:22):", "Proved you actually know where the ‘don’t stand in fire’ key is—just press it all run!"),
            ],
            "fixes": [
                ("31.29% active time & 4 deaths—stop napping on the floor!:", "Dying to <strong>10:09 Melee</strong>, <strong>43:22 Fire Nova</strong>, <strong>49:58 Melee</strong>, and <strong>56:21 Conflagration</strong> meant you spent two-thirds of UBRS dead or AFK. Step out of Fire Nova/Conflag, respect tank aggro (no Salvation!), and get active time above 50%!"),
                ("ZERO Dispels while tank Nvek died under Curse of Thorns (10:41):", "You have <strong>Remove Curse</strong> and <strong>Abolish Poison</strong>—yet you logged <strong>0 dispels</strong> in 62 minutes while your Main Tank ate a Curse of Thorns death! Shift out for 1 second and decurse!"),
                ("Zero excuses in WoW Forever: drink IN-FORM & apply Weapon Stones!:", "In WoW Forever (1.60.1), <strong>Feral Druids CAN drink potions/runes WITHOUT shifting out of Cat/Bear</strong> (unlimited 2m CD!), and <strong>Sharpening/Weightstones scale Feral damage</strong>! Slap a stone on your weapon, pop a pot to live, and earn that ilvl 60 paycheck!"),
            ],
        },
        {
            "num": 7, "name": "Exige Grimshadow", "spec": "Affliction Warlock", "ilvl": "ilvl 52–53", "role": "RANGED",
            "overall": "F",
            "cats": [
                ("Output vs. Median", "F", "-40.1% @ ilvl 52–53"),
                ("Uptime & Pace", "D-", "4 deaths tanked it"),
                ("Survivability", "F", "4 Melee/Cleave D!"),
                ("Utility (Kicks/Disp.)", "D-", "0 kicks · —* disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Somebody fetch a goblin stretcher—and a plate-mail catalog! <strong>Exige Grimshadow</strong> (Affliction Warlock, ilvl 52–53) crashed <strong>-40.1% below the WCL Forever Affliction median (126.1 vs 210.37 DPS)</strong> and tied for the <strong>worst repair bill in UBRS with 4 deaths—ALL FOUR to Melee or Cleave</strong> (<strong>9:50</strong>, <strong>33:15</strong>, <strong>53:19</strong>, <strong>56:50</strong>)! Yes, wearing ilvl 52–53 cloth explains a chunk of the DPS gap—it does NOT explain why a ranged caster kept face-tanking Blackrock orcs four separate times with <strong>0 Felhunter Spell Locks</strong> and <strong>0 WCL potions</strong>!",
            "metrics": [
                ("469.2k", "126.1 DPS (Lowest DPS)"),
                ("210.37 DPS", "Affliction (n=19,798)"),
                ("<span class='delta-neg'>-40.1%</span>", "Lowest gear: ilvl 52–53"),
                ("4 Deaths (T-#1)", "3 Melee · 1 Cleave!"),
                ("0 Int · 0 Pots", "Dispels —* (unsplit)"),
            ],
            "well": [
                ("Kept contributing 469.2k across a 0-wipe clear at lowest ilvl (52–53):", "You were 7–11 item levels under the raid’s top dogs and still helped put Drakkisath down."),
                ("Clean 23-minute stretch between 9:50 and 33:15:", "When you let Nvek grab mobs first, you stopped donating cloth repair gold."),
            ],
            "fixes": [
                ("FOUR Melee/Cleave deaths as a ranged clothie?! Back up!:", "Dying at <strong>9:50 Melee</strong>, <strong>33:15 Melee</strong>, <strong>53:19 Melee</strong>, and <strong>56:50 Cleave</strong> means you are either standing in melee range or ripping aggro on pull. Remember: <strong>no Blessing of Salvation in Forever</strong>—give Nvek 2–3 seconds, stay at 30 yards, and never stand in front of Cleave!"),
                ("Use WoW Forever’s Wrack & stop dying to climb out of -40.1%:", "Dead Warlocks do 0 DPS. In WoW Forever (1.60.1), <strong>Wrack</strong> accelerates Corruption, Siphon Life, and Bane of Agony by 100%—stay alive, multi-DoT 2–3 targets cleanly, and watch your DPS jump 50+ overnight!"),
                ("Bind Felhunter Spell Lock (0 interrupts) & use separate 2m Healthstones/Pots:", "0 interrupts in 62 minutes leaves casters nuking your tank. Plus in Forever, <strong>Healthstones/Runes (2m CD)</strong> and <strong>Potions (2m CD)</strong> sit on separate timers—use both!"),
            ],
        },
        {
            "num": 8, "name": "Nvek Josben", "spec": "Protection Warrior (8/9/34)", "ilvl": "ilvl 57", "role": "TANK",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "D+", "-24.5% tank DPS"),
                ("Uptime & Pace", "C", "1:02:02 · 0 wipes"),
                ("Survivability", "C-", "2 deaths"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Alright, <strong>Nvek Josben</strong> (Prot Warrior 8/9/34, ilvl 57)—Zazzik will give you half a copper of credit for steering a <strong>0-wipe clear</strong>, and then dock your wages for everything else! Posting <strong>104.1 DPS</strong> leaves you <strong>-24.5% below the WCL Forever Prot Warrior median (137.79 DPS)</strong>—and low tank DPS means loose threat, which helped fuel <strong>16 Melee deaths</strong> across your party! Throw in <strong>2 personal deaths</strong> (10:41 Shadow Bolt under Curse of Thorns, 56:36 Melee) and <strong>0 WCL potions</strong>, and you’ve got plenty of homework.",
            "metrics": [
                ("387.5k", "104.1 DPS (Main Tank)"),
                ("137.79 DPS", "Prot Warrior (n=27,825)"),
                ("<span class='delta-neg'>-24.5%</span>", "Wearing ilvl 57 gear"),
                ("2 Deaths · 0 Wipes", "10:41 SB · 56:36 Melee"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Anchored a full 10-man UBRS clear with ZERO wipes:", "Even when melee players were dropping like flies, you held the bosses together and finished the run."),
                ("10:41 death was partly on your asleep decursers:", "You ate a Shadow Bolt while hammered by Blackhand Veterans + an Elite + a Dreadweaver under an undispelled <strong>Curse of Thorns</strong>—Lumbro owes you repair gold!"),
            ],
            "fixes": [
                ("Pump Shield Slam, Revenge & Defensive Thunder Clap (-24.5% tank DPS):", "In WoW Forever (1.60.1), Defensive Stance gives <strong>+80% threat</strong>, <strong>Thunder Clap works in Defensive Stance</strong>, and <strong>Shield Slam carries a 50% magic dispel on a 6s CD</strong>. Pressing those on cooldown boosts both your DPS and threat so melee stop eating 16 Melee deaths!"),
                ("Use Forever’s 15-min Shield Wall & 2m Potions (0 WCL pots!):", "Sitting on <strong>0 WCL summary potions</strong> as Main Tank is asking to die at 10:41 and 56:36. Pop cheap <strong>Greater Stoneshield</strong> or <strong>Healing Potions (unlimited 2m CD)</strong> and actually burn decoupled <strong>15-min Shield Wall</strong> on nasty Blackrock packs!"),
                ("Tighten pull pace & call Skull markers:", "A 1:02:02 clear with low DPS uptime (31%–40%) means too many pauses between packs. Mark Skull, chain-pull when healers are above 60% mana, and save the Cartel 15 minutes!"),
            ],
        },
        {
            "num": 9, "name": "Sjock Sparkypants", "spec": "Restoration Shaman (0/10/41)", "ilvl": "ilvl 60", "role": "HEALER",
            "overall": "C+",
            "cats": [
                ("Output vs. Median", "A-", "+4.1% · 33.4% OH"),
                ("Uptime & Pace", "B+", "55.89% active"),
                ("Survivability", "D", "3 deaths"),
                ("Utility (Kicks/Disp.)", "C", "2 kicks · 0 disp!"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Now here’s a split-personality ledger! <strong>Sjock Sparkypants</strong> (Resto Shaman 0/10/41, ilvl 60) pumped <strong>165.1 HPS (#1 healer in UBRS, +4.1% above the 158.56 WCL Forever median)</strong> with a razor-clean <strong>33.42% overheal</strong>—20 full points leaner than co-healer Sylvie—and even landed <strong>2 Earth Shock interrupts</strong>! So why is Zazzik handing you a cranky <strong>C+</strong>? Because you ate <strong>3 avoidable deaths</strong> (10:23 Melee, 12:26 Shield Charge, 56:22 Melee), cast <strong>ZERO Purges or Cure Poison/Disease dispels</strong> all hour, and drank <strong>0 WCL potions</strong>!",
            "metrics": [
                ("614.4k Heal", "165.1 HPS (#1 Healer)"),
                ("158.56 HPS", "Resto Shaman (n=13,115)"),
                ("<span class='delta-pos'>+4.1%</span>", "33.42% OH (ilvl 60)"),
                ("55.89% Act. · 3D", "2 Melee · 1 Shield Chg"),
                ("2 Int · 0 Disp", "0 WCL Pots · 8.8k dmg"),
            ],
            "well": [
                ("Beat the WCL Forever Resto Shaman median (+4.1%) with ultra-clean 33.42% OH:", "Top healer in the 10-man (614.4k) without wasting half your mana bar on full health bars."),
                ("Actually kicked spells (2 Earth Shocks) & kept 55.89% active time:", "One of the few players in Blackrock Spire who remembered an interrupt button exists."),
            ],
            "fixes": [
                ("Three deaths—including two in 2 minutes (10:23 Melee & 12:26 Shield Charge):", "Healers on the floor heal nobody. Stay at max range behind the pack, drop <strong>Earthbind / Stoneclaw</strong> or <strong>Nature’s Swiftness</strong> on loose mobs, and stop letting melee cleave chew through your mail!"),
                ("ZERO Dispels (0 Purge, 0 Cure Poison/Disease) across 62 minutes:", "Blackrock Spire is packed with magic buffs to <strong>Purge</strong> and poisons/diseases to cure—zero dispels leaves free value sitting in the dirt."),
                ("Drink 2m Mana Potions & keep Windfury + Poison/Stone stacking rolling:", "0 WCL pots in a 62-minute raid is pure penny-pinching. Forever’s <strong>unlimited 2m Potions</strong> keep Chain Heal flowing—and remember your <strong>Windfury Totem now STACKS with Rogue Poisons and Weapon Stones</strong> in 1.60.1!"),
            ],
        },
        {
            "num": 10, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "C-", "-20.3% · 53.5% OH"),
                ("Uptime & Pace", "A-", "61.05% — #1 act.!"),
                ("Survivability", "C-", "2 Melee deaths"),
                ("Utility (Kicks/Disp.)", "—*", "0 int · —* disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Oh, <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61), you certainly worked up a sweat—<strong>61.05% active time</strong> was the <strong>highest in the entire 10-man</strong>! Too bad more than HALF of your mana went straight into watering the Blackrock cobblestones at <strong>53.50% overheal</strong>—20 percentage points sloppier than Sjock’s 33.42%! Yes, 2-healing UBRS trims raw effective HPS (<strong>149.2 HPS, -20.3% vs the 187.18 median</strong>), which Zazzik factors in fairly—but 53.50% overheal, <strong>2 Melee deaths</strong> (10:59, 56:51), and <strong>0 WCL potions</strong> still earn a stern Cartel warning!",
            "metrics": [
                ("555.5k Heal", "149.2 HPS (Co-Healer)"),
                ("187.18 HPS", "Resto Druid (n=19,356)"),
                ("<span class='delta-neg'>-20.3%</span>", "2-healer split · ilvl 57–61"),
                ("61.05% Act. · 2D", "53.50% OH · 2 Melee D"),
                ("0 Int · 0 Pots", "Dispels —* (unsplit)"),
            ],
            "well": [
                ("Highest active time in the entire raid (61.05%) & 555.5k effective healing:", "Nobody can accuse you of being AFK—you kept HoTs rolling nonstop across a chaotic 27-death run."),
                ("Anchored a 0-wipe full clear alongside Sjock:", "Kept the raid moving through every boss encounter without a single reset."),
            ],
            "fixes": [
                ("Slash that 53.50% overheal (20 pts worse than Sjock’s 33.42%):", "Fair accounting: WoW Forever’s passive <strong>Bloom</strong> naturally adds some overheal when HoTs expire on topped players—but <strong>53.50% OH</strong> is still massive HoT/Wild Growth spam into full bars. Let HoTs tick instead of sniping Sjock’s Chain Heals!"),
                ("Stop eating Melee swings (10:59 & 56:51 Melee deaths):", "Both deaths were pure Melee—hold off pre-HoTing the tank 0.1s into a pull before Nvek establishes threat (no Salvation in Forever!), and pop <strong>Barkskin</strong> or Bear Form if a mob turns on you."),
                ("Drink 2m Mana Potions & keep Remove Curse glued to your raid frames:", "0 WCL summary potions in a 62-minute clear means unnecessary drink breaks. Pop cheap <strong>Mana Pots (unlimited 2m CD)</strong> and snipe <strong>Curse of Thorns</strong> off Nvek immediately!"),
            ],
        },
    ],
}


# ==============================================================================
# RUN 2: STRATHOLME CLEAR 1 (fight=5) — 6 PAGES (Cover + 5 Players)
# Strictly Strat 1 only! ZERO mentions of UBRS or Strat 2 anywhere.
# ==============================================================================
STRAT1_RUN = {
    "pdf_path": "/workspace/stratholme-run1-2026-12-20-zazzik-roast.pdf",
    "html_path": "/workspace/stratholme-run1-2026-12-20-zazzik-roast.html",
    "doc_title": "Stratholme Clear 1 — Zazzik Wizenblatt Graded Roast & Audit · Sun, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Stratholme Clear 1 — Zazzik’s Graded Roast & Audit",
    "banner_sub": "Sun, Dec 20, 2026 (8:42 PM CT) &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 1:06:29 Overtime &nbsp;·&nbsp; 5-Man &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=5)",
    "footer_label": "Audited & Signed by Zazzik Wizenblatt, Senior Raid & Dungeon Auditor, Steamwheedle Cartel · Stratholme Clear 1 (fight=5) · Dec 20, 2026",
    "eyebrow_run": "STRATHOLME CLEAR 1",
    "compact_table": False,
    "summary_cards": [
        ("accent-amber", "Clear Clock", "1:06:29", "0 wipes · 8:42 PM CT · Overtime!"),
        ("", "DPS + Tank Dmg", "2.62m", "656.3 DPS (4 verified players)"),
        ("", "Solo Healer", "689.3k", "Sylvie 172.8 HPS · 48.23% OH"),
        ("accent-green", "Repair Bill", "1 Death", "Los Pants 24:22 · 4 deathless"),
    ],
    "strip_boxes": [
        ("Overtime Clock Tax", "1:06:29 · 0 Wipes", "tag-mixed",
         "Zero wipes is lovely—taking <strong>66 minutes and 29 seconds</strong> to do it is NOT! Tank <strong>Nvek’s 53.98% active time</strong> burned 20+ minutes standing around between packs."),
        ("WCL Median Audit", "0 of 5 Beat 50th%", "tag-red",
         "Not a single player cleared their 2-week WCL Forever Stratholme median! Deltas ranged from <strong>-8.0% (Sylvie)</strong> down to a brutal <strong>-44.6% (Los Pants)</strong>."),
        ("Clean Survival, 0 Pots", "1 Death · 0 Pots", "tag-mixed",
         "Four of five stayed deathless (only <strong>Los Pants’s 24:22 Melee</strong> cost copper), but <strong>0 WCL summary potions</strong> across all 5 players dragged the tempo into the mud."),
    ],
    "table_title": "5-Player Stratholme Clear 1 Graded Payroll & WCL Forever Median Audit (fight=5)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "213.4 DPS vs 271.10 <span class='delta-neg'>(-21.3%)</span> · 851.2k", "—*", "—*", "0", "C+"),
        ("2. Exige Grimshadow", "Affliction Warlock", "RANGED", "52–53", "170.6 DPS vs 251.06 <span class='delta-neg'>(-32.0%)</span> · 680.4k", "0", "—*", "0", "C-"),
        ("3. Los Pants", "Shadow Priest", "RANGED", "54–55", "139.5 DPS vs 251.95 <span class='delta-neg'>(-44.6%)</span> · 556.4k", "—*", "—*", "1", "D-"),
        ("4. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "57", "132.8 DPS vs 190.85 <span class='delta-neg'>(-30.4%)</span> · 54.0% act.", "—*", "—*", "0", "C-"),
        ("5. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "172.8 HPS vs 187.93 <span class='delta-mid'>(-8.0%)</span> · 48.2% OH", "0", "—*", "0", "B-"),
    ],
    "table_footnote": "Audited Ledger: WCL Forever <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=5</code>, Stratholme Clear 1, 8:42 PM CT, Sun Dec 20, 2026; 1:06:29 / 3,989s; 1 death). *<code>—*</code> marks interrupt/dispel totals not split per run in the WCL summary for multi-session players; <code>0</code> values are 100% verified for this run. WCL summary Potions column = 0 for all 5 players.",
    "cover_roast": "<strong>Zazzik Wizenblatt’s Verdict:</strong> Time is money, friend—and you five just turned a 45-minute undead demolition into a <strong>66-minute sightseeing tour of Stratholme</strong>! Sure, <strong>4 of 5 went deathless</strong> with zero wipes, so the blacksmith went hungry—but <strong>ZERO players beat their WCL Forever Stratholme median</strong> because half the run was spent idling between packs (<strong>Nvek 53.98% active</strong>), drinking after <strong>48.23% overheal</strong>, and refusing to touch a single potion! Pick up the pace or Zazzik starts charging hourly!",
    "takeaways": [
        ("tk-amber", "Audit Finding 1 · Overtime Tax", "53.98% Tank Active = 1:06:29 Slog",
         "When a 1-death 5-man takes 66.5 minutes, every single DPS number gets crushed by downtime! Chain-pull when Sylvie is above 55% mana and watch everyone’s DPS jump +40–60!"),
        ("tk-red", "Audit Finding 2 · Zero-Median Roster", "Every Player Trailed WCL 50th%",
         "From <strong>Sorry (-21.3%)</strong> to <strong>Exige (-32.0%)</strong> to <strong>Los Pants (-44.6%)</strong>, slow tempo + <strong>0 WCL potions</strong> + unpressed cooldowns left hundreds of thousands of damage uncollected."),
        ("tk-navy", "Audit Finding 3 · Mana & Overheal", "48.23% Overheal + 0 Mana Pots",
         "Sylvie solo-healed cleanly without dying, but pouring 48.23% into full bars while nobody drank a single <strong>2m Mana Potion</strong> created needless drink breaks after every other pack."),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "overall": "C+",
            "cats": [
                ("Output vs. Median", "C-", "-21.3% @ ilvl 56"),
                ("Uptime & Pace", "C", "1:06:29 slow pace"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Being the tallest goblin in a slow dungeon doesn’t earn an A, <strong>Sorry Apslar</strong>! Yes, you topped the party at <strong>213.4 DPS (851.2k)</strong> with a spotless <strong>0 deaths</strong>—but against the actual WCL Forever Stratholme Combat Rogue median (<strong>271.10 DPS</strong>), you landed <strong>-21.3% in the red</strong>! Wearing ilvl 56 gear and getting dragged through a <strong>1:06:29</strong> snail-pace clear explains part of the gap, sure, but <strong>0 WCL summary potions</strong> means you left your own nitro boost at the bank!",
            "metrics": [
                ("851.2k", "213.4 DPS (#1 in run)"),
                ("271.10 DPS", "Combat Rogue (n=15,918)"),
                ("<span class='delta-neg'>-21.3%</span>", "Wearing ilvl 56 gear"),
                ("0 Deaths", "Clean 1:06:29 shift"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Deathless #1 DPS in the party (851.2k / +170.8k ahead of #2):", "Zero copper paid to the repair goblin across 66.5 minutes while carrying the group’s damage."),
                ("Reliable melee execution on undead bosses:", "Never ripped lethal aggro despite carrying the heaviest threat load in the 5-man."),
            ],
            "fixes": [
                ("Close that -21.3% gap to the 271.10 Rogue median—burn CDs on trash!:", "Don’t hoard <strong>Blade Flurry</strong> and <strong>Adrenaline Rush</strong> for bosses that only last 40 seconds! In Stratholme, trash IS the dungeon—pop Blade Flurry every 2 minutes on undead packs and feed it with Forever’s <strong>Shank</strong>!"),
                ("Stack WoW Forever double-imbues & Expose Armor:", "In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones</strong>, and <strong>Expose Armor coexists with Sunder Armor</strong>—slap an Instant Poison + Stone on both weapons for free DPS!"),
                ("Break the 0 WCL potions streak (separate 2m CDs!):", "Forever separates <strong>Potions (2m CD)</strong> from <strong>Thistle Tea / Healthstones / Runes (2m CD)</strong>. Popping Thistle Tea + Agility/Healing pots keeps momentum rolling instead of waiting on a 66-minute clock."),
            ],
        },
        {
            "num": 2, "name": "Exige Grimshadow", "spec": "Affliction Warlock", "ilvl": "ilvl 52–53", "role": "RANGED",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "D", "-32.0% @ ilvl 52–53"),
                ("Uptime & Pace", "C-", "1:06:29 slow pace"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "D-", "0 kicks · —* disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Well, at least you kept your cloth robe off the cobblestones this time, <strong>Exige Grimshadow</strong>! Going <strong>0 deaths</strong> across 66 minutes while wearing the lowest gear in the 5-man (<strong>ilvl 52–53</strong>) keeps the blacksmith away—but Zazzik’s abacus doesn’t lie: <strong>170.6 DPS</strong> is a steep <strong>-32.0% below the WCL Forever Stratholme Affliction median (251.06 DPS)</strong>! Add <strong>0 Felhunter Spell Lock interrupts</strong> and <strong>0 WCL potions</strong>, and you’re leaving serious copper on the Strat cobblestones.",
            "metrics": [
                ("680.4k", "170.6 DPS (#2 in run)"),
                ("251.06 DPS", "Affliction (n=12,342)"),
                ("<span class='delta-neg'>-32.0%</span>", "Lowest gear: ilvl 52–53"),
                ("0 Deaths", "Clean 1:06:29 shift"),
                ("0 Int · 0 Pots", "Dispels —* (unsplit)"),
            ],
            "well": [
                ("Spotless 0-death run & #2 party damage (680.4k) at ilvl 52–53:", "Out-damaged ilvl 54–55 Los Pants by +124.0k without spending a single copper on repairs."),
                ("Clean threat discipline across 66 minutes:", "Stayed at range and never pulled loose undead packs onto the healer."),
            ],
            "fixes": [
                ("Climb out of -32.0% by abusing WoW Forever’s Wrack on every pack:", "Even factoring ilvl 52–53 gear, -32.0% leaves huge room to grow. In WoW Forever (1.60.1), <strong>Wrack</strong> accelerates Corruption, Siphon Life, and Bane of Agony by 100%—multi-DoT 2–3 mobs per pull and keep <strong>Life Tap</strong> rolling while walking between packs!"),
                ("ZERO interrupts across 66 minutes of Stratholme casters:", "Stratholme is crawling with Necromancers, Banshees, and Acolytes. Put <strong>Felhunter Spell Lock</strong> on a quick keybind—stopping one Shadow Bolt volley saves Sylvie a full heal!"),
                ("Stop sitting on 0 WCL potions & separate 2m Healthstone/Rune CDs:", "Forever gives <strong>unlimited 2m Potions</strong> plus a separate 2m timer for Healthstones/Runes. Life Tap + Healthstone/Healing Pot eliminates downtime so Nvek can chain-pull!"),
            ],
        },
        {
            "num": 3, "name": "Los Pants", "spec": "Shadow Priest", "ilvl": "ilvl 54–55", "role": "RANGED",
            "overall": "D-",
            "cats": [
                ("Output vs. Median", "F", "-44.6% @ ilvl 54–55"),
                ("Uptime & Pace", "D", "Low cast cadence"),
                ("Survivability", "C+", "1 death (only one!)"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Yikes—someone check if <strong>Los Pants</strong> left his wand in Ironforge! Posting <strong>139.5 DPS (556.4k)</strong> in Stratholme lands a jaw-dropping <strong>-44.6% BELOW the WCL Forever Shadow Priest median (251.95 DPS)</strong>—and you even got beaten by +124.0k by a Warlock wearing lower ilvl 52–53 gear! To put the rotten cherry on top, you ate the <strong>ONLY death in the entire 66-minute clear (24:22 Melee)</strong> and drank <strong>0 WCL summary potions</strong>. Zazzik is docking your share of the Righteous Orbs until you press your buttons!",
            "metrics": [
                ("556.4k", "139.5 DPS (#3 in run)"),
                ("251.95 DPS", "Shadow Priest (n=9,632)"),
                ("<span class='delta-neg'>-44.6%</span>", "Wearing ilvl 54–55 gear"),
                ("1 Death (Sole!)", "24:22 Melee killing blow"),
                ("0 WCL Pots", "Int/Disp/VE —* (unsplit)"),
            ],
            "well": [
                ("Brought Shadow utility & Fortitude to a 0-wipe clear:", "Kept the party buffed and contributed passive Vampiric Embrace healing across the run."),
                ("Stayed alive for the remaining 42 minutes after 24:22:", "Didn’t chain-die once you settled into your rhythm."),
            ],
            "fixes": [
                ("Close a massive -44.6% DPS crater—stop drinking and keep casting!:", "Even at ilvl 54–55, 139.5 DPS vs a 251.95 median means huge dead air between casts. Keep <strong>Shadow Word: Pain</strong> rolling on multi-mob undead pulls, press <strong>Mind Blast</strong> on cooldown, and don’t clip <strong>Mind Flay</strong> ticks!"),
                ("Avoid being the sole repair bill (24:22 Melee death):", "You have <strong>Fade</strong>, <strong>Psychic Scream</strong>, and <strong>Power Word: Shield</strong>—eating a raw Melee death as a Priest means Fade wasn’t pressed early enough. Bonus WoW Forever (1.60.1) fact: <strong>Power Word: Shield does NOT starve Warrior Rage</strong>, so pre-shield Nvek freely on openers!"),
                ("ZERO WCL potions on a mana-hungry Shadow Priest?!:", "Shadow Priests burn mana fast—sitting on <strong>0 WCL pots</strong> when WoW Forever offers <strong>unlimited 2m Mana Potions</strong> (plus a separate 2m Rune CD) is literally choosing to sit and drink while the clock ticks to 1:06:29!"),
            ],
        },
        {
            "num": 4, "name": "Nvek Josben", "spec": "Protection Warrior (8/9/34)", "ilvl": "ilvl 57", "role": "TANK",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "D", "-30.4% tank DPS"),
                ("Uptime & Pace", "D+", "53.98% → 1:06:29!"),
                ("Survivability", "S", "0 deaths · 0 wipes"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Zazzik loves a tank who doesn’t die—<strong>0 personal deaths</strong> and <strong>0 wipes</strong> is great for the repair budget! What Zazzik HATES is paying 20 minutes of overtime wages! Posting <strong>53.98% active time</strong> stretched a routine 1-death Stratholme out to <strong>1:06:29</strong>, and your <strong>132.8 DPS</strong> trailed the WCL Forever Prot Warrior median (<strong>190.85 DPS</strong>) by a hefty <strong>-30.4%</strong>! With Sylvie overhealing 48% behind you and <strong>0 WCL potions</strong> on your bar, you were driving a steam tank in first gear!",
            "metrics": [
                ("529.9k", "132.8 DPS (Main Tank)"),
                ("190.85 DPS", "Prot Warrior (n=17,311)"),
                ("<span class='delta-neg'>-30.4%</span>", "Wearing ilvl 57 gear"),
                ("53.98% Act. · 0D", "1:06:29 overtime clock!"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Deathless Main Tanking with 0 wipes (4 of 5 party deathless):", "Rock-solid defensive survival across every undead pack and boss in Stratholme."),
                ("Protected the party to just 1 stray death all hour:", "Only Los Pants’s 24:22 Melee slipped past across 66.5 minutes."),
            ],
            "fixes": [
                ("Cut the overtime! (53.98% active turned a 45m clear into 1:06:29):", "Nearly 46% of the dungeon was spent parked between packs! Glance at Sylvie’s mana bar (she was overhealing 48%!) and chain-pull the next pack when the current mob hits 10%—faster pulls instantly lift everyone’s DPS!"),
                ("Pump Shield Slam, Revenge & Defensive Thunder Clap (-30.4% tank DPS):", "In WoW Forever (1.60.1), Defensive Stance gives <strong>+80% threat</strong>, <strong>Thunder Clap works in Defensive Stance</strong>, <strong>Shield Slam dispels magic (50%, 6s CD)</strong>, and <strong>Power Word: Shield does NOT starve Warrior Rage</strong>—let Los Pants pre-shield your Charge and cleave!"),
                ("Use 2m Potions & 15-min decoupled Shield Wall (0 WCL pots!):", "WoW Forever gives <strong>unlimited 2m Potions</strong> and decoupled <strong>15-min Shield Wall / Recklessness</strong>. Popping a cheap Stoneshield or Healing Pot lets you double-pull trash safely and shave 20 minutes off the clock!"),
            ],
        },
        {
            "num": 5, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "overall": "B-",
            "cats": [
                ("Output vs. Median", "B-", "-8.0% · 48.2% OH"),
                ("Uptime & Pace", "B-", "Solo-healed 66.5m"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "—*", "0 int · —* disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Alright, <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61)—you get the highest grade on this sleepy invoice (<strong>B-</strong>) for solo-healing <strong>689.3k effective healing (172.8 HPS, just -8.0% off the 187.93 WCL Forever median)</strong> with a spotless <strong>0 personal deaths</strong>! Still, Zazzik isn’t letting you walk out without a lecture: <strong>48.23% overheal</strong> meant nearly half your mana watered the Stratholme flagstones, and <strong>0 WCL summary potions</strong> forced extra drink breaks on a 1:06:29 overtime clock!",
            "metrics": [
                ("689.3k Heal", "172.8 HPS (Solo Healer)"),
                ("187.93 HPS", "Resto Druid (n=15,170)"),
                ("<span class='delta-mid'>-8.0%</span>", "Wearing ilvl 57–61 gear"),
                ("48.23% OH · 0D", "4 of 5 deathless!"),
                ("0 Int · 0 Pots", "Dispels —* (unsplit)"),
            ],
            "well": [
                ("Deathless iron-lung solo healing (689.3k / -8.0% vs WCL median):", "Carried the entire 5-man solo for 66.5 minutes with 0 wipes and 0 tank deaths."),
                ("Kept Nvek rock-solid so the party stayed upright:", "Smooth HoT coverage gave the group zero-wipe stability from entrance to Baron."),
            ],
            "fixes": [
                ("Trim the 48.23% overheal so Nvek can chain-pull:", "Fair accounting: WoW Forever’s passive <strong>Bloom</strong> naturally adds some overheal when HoTs expire on topped bars—but <strong>48.23% OH</strong> still means heavy HoT/Wild Growth casting on full health. Let HoTs tick and save your mana bar!"),
                ("Drink Mana Potions on the move (0 WCL pots!):", "WoW Forever offers <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes. Popping cheap Mana Pots between packs eliminates sit-and-drink downtime and turns 66-minute slogs into 45-minute paydays!"),
                ("Hold Swiftmend / Nature’s Swiftness for caster aggro spikes:", "One instant heal on Los Pants’s <strong>24:22 Melee</strong> spike would have locked in a spotless 0-death full clear!"),
            ],
        },
    ],
}


# ==============================================================================
# RUN 3: STRATHOLME CLEAR 2 (fight=14) — 6 PAGES (Cover + 5 Players)
# Strictly Strat 2 only! ZERO mentions of UBRS or Strat 1 anywhere.
# ==============================================================================
STRAT2_RUN = {
    "pdf_path": "/workspace/stratholme-run2-2026-12-20-zazzik-roast.pdf",
    "html_path": "/workspace/stratholme-run2-2026-12-20-zazzik-roast.html",
    "doc_title": "Stratholme Clear 2 — Zazzik Wizenblatt Graded Roast & Audit · Sun, Dec 20, 2026",
    "banner_eyebrow": "STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY & GADGETZAN · WOW FOREVER (1.60.1)",
    "banner_title": "Stratholme Clear 2 — Zazzik’s Graded Roast & Audit",
    "banner_sub": "Sun, Dec 20, 2026 (10:03 PM CT) &nbsp;·&nbsp; Full Clear (0 Wipes) &nbsp;·&nbsp; 44:29 Speed Pace &nbsp;·&nbsp; 5-Man &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY (fight=14)",
    "footer_label": "Audited & Signed by Zazzik Wizenblatt, Senior Raid & Dungeon Auditor, Steamwheedle Cartel · Stratholme Clear 2 (fight=14) · Dec 20, 2026",
    "eyebrow_run": "STRATHOLME CLEAR 2",
    "compact_table": False,
    "summary_cards": [
        ("accent-green", "Clear Clock", "44:29", "0 wipes · 10:03 PM CT · Crisp!"),
        ("", "DPS + Tank Dmg", "2.25m", "842.2 DPS (4 verified players)"),
        ("accent-amber", "Solo Healer", "355.8k", "Sylvie 133.3 HPS · 53.00% OH!"),
        ("accent-green", "Repair Bill", "1 Death", "Sylvie 21:10 Mind Flay · 4 at 0D"),
    ],
    "strip_boxes": [
        ("Steamwheedle Tempo", "44:29 · 0 Wipes", "tag-kill",
         "<strong>Aludra Vashai (76.78% active, +4.0% vs tank median, 0D)</strong> drove a brisk sub-45-minute clear that finally stopped burning Cartel overtime!"),
        ("WCL Median Reality Check", "Only Aludra Beat 50th%", "tag-mixed",
         "<strong>Sorry (-5.2% @ ilvl 56)</strong> came close, while both Shadow Priests trailed the 251.95 median (<strong>Los Pants -18.1%</strong>, <strong>Pill Papa -28.4%</strong>)."),
        ("Two Smudges on the Ledger", "53% OH · 0 Pots", "tag-red",
         "<strong>Sylvie’s 53.00% overheal + 21:10 Mind Flay death</strong> (the run’s sole casualty) and <strong>0 WCL summary potions</strong> across all 5 players kept grades off the ceiling!"),
    ],
    "table_title": "5-Player Stratholme Clear 2 Graded Payroll & WCL Forever Median Audit (fight=14)",
    "roster_rows": [
        ("1. Sorry Apslar", "Combat Rogue", "MELEE", "56", "257.1 DPS vs 271.10 <span class='delta-mid'>(-5.2%)</span> · 686.3k", "—*", "—*", "0", "B+"),
        ("2. Los Pants", "Shadow Priest", "RANGED", "54–55", "206.4 DPS vs 251.95 <span class='delta-neg'>(-18.1%)</span> · 551.1k", "—*", "—*", "0", "C+"),
        ("3. Aludra Vashai", "Prot Warrior (11/8/32)", "TANK", "61", "198.4 DPS vs 190.85 <span class='delta-pos'>(+4.0%)</span> · 76.8% act.", "—*", "—*", "0", "A-"),
        ("4. Pill Papa", "Shadow Priest", "RANGED", "53", "180.3 DPS vs 251.95 <span class='delta-neg'>(-28.4%)</span> · 37.7k VE", "0", "4", "0", "C"),
        ("5. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "57–61", "133.3 HPS vs 187.93 <span class='delta-neg'>(-29.1%)</span> · 53.0% OH", "0", "—*", "1", "C-"),
    ],
    "table_footnote": "Audited Ledger: WCL Forever <strong>b4NjtX6WRhDmQZAY</strong> (<code>fight=14</code>, Stratholme Clear 2, 10:03 PM CT, Sun Dec 20, 2026; 44:29 / 2,669s; 1 death). *<code>—*</code> marks interrupt/dispel totals not split per run in the WCL summary for multi-session players; <code>0</code> values and Pill Papa’s exact 1-run counts (0 int, 4 disp) are 100% verified for this run. WCL summary Potions column = 0 for all 5 players.",
    "cover_roast": "<strong>Zazzik Wizenblatt’s Verdict:</strong> Now THIS at least looks like a group that understands time is money! <strong>Aludra Vashai’s 76.78% active tanking (+4.0% vs WCL median, 0 deaths)</strong> dragged everyone to a crisp <strong>44:29 full clear</strong>, and <strong>Sorry Apslar (-5.2% at ilvl 56, 0 deaths)</strong> nearly cracked the all-ilvl Rogue median. Before anyone asks for a bonus, though: both Shadow Priests still sat <strong>-18.1% and -28.4% below median</strong>, <strong>Sylvie ate the lone death to Mind Flay while overhealing 53%</strong>, and all five of you still logged <strong>0 WCL potions</strong>!",
    "takeaways": [
        ("tk-green", "Audit Finding 1 · Tempo Pays Gold", "76.78% Tank Active = 44:29 Clear",
         "Aludra’s relentless chain-pulling kept all four DPS/Tank players between <strong>180 and 257 DPS</strong> with zero wipes—proof that tank pace is the biggest DPS buff in 5-mans!"),
        ("tk-amber", "Audit Finding 2 · Shadow Priest Gap", "Los Pants (-18.1%) & Pill Papa (-28.4%)",
         "Lower ilvl (53–55) softens part of the shortfall vs the 251.95 Shadow Priest median, but <strong>0 WCL Mana Pots</strong> and missed multi-DoT uptime left 45–70 DPS on the floor."),
        ("tk-red", "Audit Finding 3 · Lone Healer Slip", "53.00% Overheal & 21:10 Mind Flay",
         "Sylvie kept all 4 teammates 100% deathless, then ate the run’s only death to a <strong>Mind Flay</strong> while pouring over half her healing into full bars—trim OH and kick casters!"),
    ],
    "players": [
        {
            "num": 1, "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 56", "role": "MELEE",
            "overall": "B+",
            "cats": [
                ("Output vs. Median", "B+", "-5.2% @ ilvl 56"),
                ("Uptime & Pace", "A-", "44:29 speed pace"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Alright, <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56), Zazzik’s pencil is grudgingly impressed: pumping <strong>257.1 DPS (686.3k)</strong> with <strong>0 deaths</strong> puts you just <strong>-5.2% shy of the all-ilvl WCL Forever Stratholme Combat Rogue median (271.10 DPS)</strong> while wearing ilvl 56 gear! That’s solid Booty Bay ROI—so why didn’t you grab an A? Because you STILL printed <strong>0 WCL summary potions</strong>! Spend two silver on consumables next run and you’ll blow right past 271.10!",
            "metrics": [
                ("686.3k", "257.1 DPS (#1 in run)"),
                ("271.10 DPS", "Combat Rogue (n=15,918)"),
                ("<span class='delta-mid'>-5.2%</span>", "Wearing ilvl 56 gear"),
                ("0 Deaths", "Brisk 44:29 sprint"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("Within 5.2% of the all-ilvl Rogue median at ilvl 56 (257.1 DPS, 0 deaths):", "Carried #1 damage (+135.2k ahead of #2 Los Pants) without donating a single copper to the repair anvil."),
                ("Matched Aludra’s 44:29 speed pace seamlessly:", "Stayed glued to packs so Blade Flurry and Adrenaline Rush paid full dividends."),
            ],
            "fixes": [
                ("Spend a few silver on consumables (0 WCL pots!) to crush 271.10 DPS:", "You were only 14 DPS short of the all-ilvl median—popping <strong>Thistle Tea (separate 2m CD from Potions!)</strong> and cheap Agility/Mongoose elixirs clears that bar effortlessly."),
                ("Stack WoW Forever double-imbues & Shank into Blade Flurry:", "In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones</strong>, <strong>Expose Armor coexists with Sunder Armor</strong>, and <strong>Shank</strong> feeds free Energy directly into Blade Flurry undead cleaves!"),
                ("Kick Stratholme Mind Flays before they flatten your healer:", "Sylvie’s lone <strong>21:10 Mind Flay</strong> death could have been stopped cold by a quick Kick or Gouge—protect your healer’s repair bill!"),
            ],
        },
        {
            "num": 2, "name": "Los Pants", "spec": "Shadow Priest", "ilvl": "ilvl 54–55", "role": "RANGED",
            "overall": "C+",
            "cats": [
                ("Output vs. Median", "C-", "-18.1% @ ilvl 54–55"),
                ("Uptime & Pace", "B+", "Kept 44:29 pace"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Well, <strong>Los Pants</strong> (Shadow Priest, ilvl 54–55)—you kept your robe clean with <strong>0 deaths</strong> and beat co-Shadow Priest Pill Papa by +26.1 DPS, which earns you a polite nod from Zazzik… right before I point at the big red <strong>-18.1%</strong> on your invoice! Pumping <strong>206.4 DPS (551.1k)</strong> still leaves you <strong>45.5 DPS behind the WCL Forever Stratholme Shadow Priest median (251.95 DPS)</strong>. Wearing ilvl 54–55 gear explains part of the gap, sure—printing <strong>0 WCL Mana Potions</strong> on a 44:29 sprint explains the rest!",
            "metrics": [
                ("551.1k", "206.4 DPS (#2 in run)"),
                ("251.95 DPS", "Shadow Priest (n=9,632)"),
                ("<span class='delta-neg'>-18.1%</span>", "Wearing ilvl 54–55 gear"),
                ("0 Deaths", "Clean 44:29 sprint"),
                ("0 WCL Pots", "Int/Disp/VE —* (unsplit)"),
            ],
            "well": [
                ("Spotless 0-death shift & #2 party DPS (206.4 DPS / 551.1k):", "Zero repair copper spent while keeping pace with a brisk 44:29 clear."),
                ("Out-pumped co-Shadow Priest Pill Papa by +69.8k (+26.1 DPS):", "Maintained noticeably stronger cast cadence across the undead packs."),
            ],
            "fixes": [
                ("Drink 2m Mana Potions & Runes (0 WCL pots!) to close the -18.1% gap:", "A Shadow Priest trying to match a 44:29 chain-pull tank without touching Forever’s <strong>unlimited 2m Mana Potions</strong> (or separate 2m Runes) is forced to wand or drink. Pop a pot on the move and keep blasting!"),
                ("Multi-DoT Shadow Word: Pain & weave Mind Blast cleanly:", "Stratholme’s multi-mob packs are gold mines for <strong>Shadow Word: Pain</strong>—tag 2–3 targets early, press <strong>Mind Blast</strong> on cooldown, and never clip Mind Flay ticks!"),
                ("Pre-shield Aludra freely & Silence enemy Mind Flays:", "In WoW Forever (1.60.1), <strong>Power Word: Shield does NOT starve Warrior Rage</strong>—drop shields on Aludra’s openers, and slap <strong>Silence</strong> on caster mobs before they Mind Flay Sylvie!"),
            ],
        },
        {
            "num": 3, "name": "Aludra Vashai", "spec": "Protection Warrior (11/8/32)", "ilvl": "ilvl 61", "role": "TANK",
            "overall": "A-",
            "cats": [
                ("Output vs. Median", "A-", "+4.0% tank DPS!"),
                ("Uptime & Pace", "S+", "76.78% → 44:29!"),
                ("Survivability", "S+", "0 deaths · 0 wipes"),
                ("Utility (Kicks/Disp.)", "—*", "Unsplit multi-run"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Hold everything—did someone actually earn a Cartel gold star?! <strong>Aludra Vashai</strong> (Prot Warrior 11/8/32, ilvl 61) tore through Stratholme at a scorching <strong>76.78% active time</strong>, pumped <strong>198.4 DPS (+4.0% ABOVE the 190.85 WCL Forever Prot Warrior median)</strong> while Main Tanking, kept all four DPS/Tank teammates <strong>100% deathless</strong>, and wrapped the whole dungeon in <strong>44:29</strong>! The ONLY reason Zazzik is stingily holding back an S-tier stamp is your <strong>0 WCL summary potions</strong> and letting one stray <strong>21:10 Mind Flay</strong> flatten Sylvie!",
            "metrics": [
                ("529.7k", "198.4 DPS (#3 in run!)"),
                ("190.85 DPS", "Prot Warrior (n=17,311)"),
                ("<span class='delta-pos'>+4.0%</span>", "Wearing ilvl 61 gear"),
                ("76.78% Act. · 0D", "44:29 speed clear!"),
                ("0 WCL Pots", "Int/Disp —* (unsplit)"),
            ],
            "well": [
                ("76.78% active time & +4.0% above WCL Prot Warrior median (198.4 DPS):", "Textbook Steamwheedle efficiency—relentless chain-pulling turned Stratholme into a sub-45-minute payday."),
                ("Deathless Main Tanking with 0 wipes & 4 deathless teammates:", "Held clean threat across 529.7k damage without ever forcing a reset."),
            ],
            "fixes": [
                ("Pop a single potion to turn that A- into an S (0 WCL pots!):", "WoW Forever gives <strong>unlimited 2m Potions</strong> and decoupled <strong>15-min Shield Wall / Recklessness</strong>. Keeping a Stoneshield or Healing Pot on hand lets you pull even bigger safely."),
                ("Protect Sylvie from stray caster channels (21:10 Mind Flay):", "The run’s lone death was a Mind Flay on your healer—toss a quick <strong>Shield Bash</strong>, <strong>Pummel</strong>, or LoS pull on Strat casters to lock in a flawless 0-death run!"),
                ("Maximize Forever’s Defensive Thunder Clap & Shield Slam dispel:", "Keep abusing <strong>Defensive Thunder Clap</strong> (+80% Defensive threat) and <strong>Shield Slam’s 50% magic dispel (6s CD)</strong>—and tell both Shadow Priests to pre-shield your Charge since PW:S never starves Rage in 1.60.1!"),
            ],
        },
        {
            "num": 4, "name": "Pill Papa", "spec": "Shadow Priest", "ilvl": "ilvl 53", "role": "RANGED",
            "overall": "C",
            "cats": [
                ("Output vs. Median", "D+", "-28.4% @ ilvl 53"),
                ("Uptime & Pace", "B", "Kept 44:29 pace"),
                ("Survivability", "S", "0 deaths!"),
                ("Utility (Kicks/Disp.)", "B-", "4 disp · 0 kicks"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Drop the confetti—Zazzik doesn’t throw parades for <strong>-28.4% below the WCL Forever median</strong>! Sure, <strong>Pill Papa</strong> (Shadow Priest, ilvl 53) kept a clean <strong>0-death</strong> invoice, pitched in <strong>4 dispels</strong> plus <strong>37.7k passive Vampiric Embrace healing</strong>, and walked in wearing the lowest gear in the 5-man (ilvl 53). That softens the blow—it doesn’t erase the fact that <strong>180.3 DPS</strong> sits <strong>71.6 DPS below the WCL Forever Stratholme Shadow Priest median (251.95 DPS)</strong>, with <strong>0 interrupts</strong> and <strong>0 WCL potions</strong>! Solid survival, below-par damage—that’s a textbook <strong>C</strong>.",
            "metrics": [
                ("481.3k", "180.3 DPS (#4 in run)"),
                ("251.95 DPS", "Shadow Priest (n=9,632)"),
                ("<span class='delta-neg'>-28.4%</span>", "Lowest gear: ilvl 53"),
                ("0 Deaths", "37.7k VE (58.9% OH)"),
                ("4 Disp · 0 Int", "0 WCL Pots (exact 1-run)"),
            ],
            "well": [
                ("Spotless 0-death shift & actual dispel effort (4 dispels + 37.7k VE):", "Zero copper paid to the blacksmith, and you actually pressed Dispel Magic/Cure Disease four times while keeping up with a 44:29 blitz."),
                ("Kept moving with Aludra’s 76.78% active tank pace:", "Never held up pulls despite wearing ilvl 53 leveling/pre-BiS gear."),
            ],
            "fixes": [
                ("Close the -28.4% gap vs the 251.95 Shadow Priest median:", "ilvl 53 explains roughly half of a 71.6 DPS deficit—the rest is rotation and mana! Keep <strong>Shadow Word: Pain</strong> rolling across 2–3 mobs per undead pack, press <strong>Mind Blast</strong> on cooldown, and never clip <strong>Mind Flay</strong> ticks."),
                ("Drink 2m Mana Potions (0 WCL pots!) instead of going OOM:", "WoW Forever gives <strong>unlimited 2m Potions</strong> plus a separate 2m Rune CD. Popping cheap Mana Pots on the move lets you cast Mind Blast/SW:P nonstop instead of wanding!"),
                ("Bind Silence (0 interrupts!) & pre-shield Aludra freely:", "0 interrupts let Sylvie eat a fatal <strong>21:10 Mind Flay</strong>—bind <strong>Silence</strong> to shut down Strat casters! And remember: in WoW Forever (1.60.1), <strong>Power Word: Shield does NOT starve Warrior Rage</strong>, so shield Aludra on openers!"),
            ],
        },
        {
            "num": 5, "name": "Sylvie Stormrider", "spec": "Restoration Druid (5/0/46)", "ilvl": "ilvl 57–61", "role": "HEALER",
            "overall": "C-",
            "cats": [
                ("Output vs. Median", "C-", "-29.1% · 53.0% OH"),
                ("Uptime & Pace", "B-", "Kept 44:29 pace"),
                ("Survivability", "C+", "1 death (only one!)"),
                ("Utility (Kicks/Disp.)", "—*", "0 int · —* disp"),
                ("Prep & Consumes", "F", "0 WCL potions"),
            ],
            "opener": "Well, <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61), you kept all four teammates 100% upright on a brisk <strong>44:29</strong> blitz—and then you personally donated the <strong>ONLY death of the entire run to a 21:10 Mind Flay</strong>! Fair Cartel accounting: a clean speed clear takes less raid damage, which naturally lowers effective HPS (<strong>133.3 HPS, -29.1% vs the 187.93 WCL median</strong>)—so Zazzik won’t hang you for low damage taken. What I WILL roast you for is pouring <strong>53.00% overheal</strong> into full bars while drinking <strong>0 WCL potions</strong>!",
            "metrics": [
                ("355.8k Heal", "133.3 HPS (Solo Healer)"),
                ("187.93 HPS", "Resto Druid (n=15,170)"),
                ("<span class='delta-neg'>-29.1%</span>", "Low dmg taken · ilvl 57–61"),
                ("53.00% OH · 1D", "21:10 Mind Flay (sole D!)"),
                ("0 Int · 0 Pots", "Dispels —* (unsplit)"),
            ],
            "well": [
                ("Kept all 4 DPS/Tank teammates 100% deathless on a 44:29 speed clear:", "Handled Aludra’s relentless 76.78% chain-pulling with zero wipes and zero teammate deaths."),
                ("Kept pace without dragging the clock into overtime:", "Matched the party’s sub-45-minute rhythm from gate to Baron."),
            ],
            "fixes": [
                ("Stop watering the flagstones! (53.00% overheal is wasteful):", "Even factoring WoW Forever’s passive <strong>Bloom</strong> procs when HoTs expire on topped players, <strong>53.00% OH</strong> means over half your spells landed on full health bars. Let HoTs tick—or throw Moonfire/Wrath when everyone is 100%!"),
                ("Don’t eat the run’s lone death (21:10 Mind Flay):", "If a Stratholme caster locks onto you with Mind Flay, break line-of-sight around a corner, pop <strong>Barkskin</strong> / <strong>Swiftmend</strong>, or yell for a Kick/Silence instead of standing in the purple beam!"),
                ("Break the 0 WCL potions habit (unlimited 2m CD!):", "Even on fast clears, keeping cheap <strong>Mana & Healing Potions (2m CD)</strong> bound ensures a Mind Flay spike never costs you repair copper and keeps Aludra pulling nonstop."),
            ],
        },
    ],
}


def render_roster_table(rows):
    out = []
    for name, spec, role, ilvl, stat, intr, disp, deaths, grade in rows:
        rc = ROLE_CLASS[role]
        gc = grade_class(grade)
        out.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><div class="sub-spec">{spec}</div></td>
          <td><span class="role-badge {rc}">{role}</span></td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{stat}</td>
          <td class="num">{intr}</td>
          <td class="num">{disp}</td>
          <td class="num">{deaths}</td>
          <td class="center"><span class="grade-pill {gc}">{grade}</span></td>
        </tr>""")
    return "\n".join(out)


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

    well_html = "\n".join(
        f"<li><strong>{title}</strong> {body}</li>" for title, body in p["well"]
    )
    fixes_html = "\n".join(
        f"<li><strong>{title}</strong> {body}</li>" for title, body in p["fixes"]
    )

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
          <h2 class="sec-title"><span class="sec-bar bar-navy"></span>Per-Run Numbers &amp; WCL Forever 50th% Benchmark</h2>
          <table class="metrics-table">
            <thead>
              <tr>
                <th>Run Output</th>
                <th>WCL Forever 50th%</th>
                <th>Delta % (ilvl)</th>
                <th>Uptime / OH / Deaths</th>
                <th>Utility &amp; Consumes</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                {metrics_cells}
              </tr>
            </tbody>
          </table>
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What Didn’t Completely Bankrupt Us</h2>
          <ul class="well-list">
            {well_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title"><span class="sec-bar bar-red"></span>Zazzik’s Roast &amp; Biggest Fixes (WoW Forever 1.60.1)</h2>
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
      <table class="{table_cls}">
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
          <span class="legend-chip g-na">—* / N/A</span>
        </span>
        &nbsp;<strong>S+/S/S-</strong> = Cartel Hall of Fame (crushing WCL median + spotless execution); <strong>A</strong> = strong / above median; <strong>B</strong> = solid / near median; <strong>C</strong> = passable / mixed; <strong>D</strong> = below par / leaking gold; <strong>F</strong> = Cartel disaster. Benchmarks are verified 2-week WCL Forever 50th% medians across all ilvls (no ilvl-bracket filter yet); each player’s ilvl is noted alongside their delta.
      </div>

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
