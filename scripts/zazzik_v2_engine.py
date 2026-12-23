#!/usr/bin/env python3
"""
Zazzik Wizenblatt v2 report engine — shared renderer for the updated (v2-standard) roast PDFs.
Layout mirrors the Dec 22, 2026 Barrow Deeps v2 audit:
  Page 1  Cover & Overall Ledger (F–S+ grades, Tank Index for tanks)
  Page 2  Boss-by-Boss Ledger & Per-Boss Synopses (fight recap, kill speed vs median, MVP, BALL DROPPER)
  Page 3+ Per-character pages: one-line verdict, Per-Boss Numbers, What They Did Well, Biggest Fixes
Rules enforced by the run data: no Loot Goblin anywhere, no potion penalties in dungeons/UBRS,
tanks graded on the Zazzik Tank Index, Lumbro Jack controller roast wherever he appears.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generate_zazzik_graded_pdfs as base
from generate_zazzik_graded_pdfs import grade_class, ROLE_CLASS

CSS_EXTRA = """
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
  .speed-na { background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }
  .boss-story { font-size: 6.8pt; line-height: 1.32; color: #1e293b; margin-bottom: 4px; }
  .boss-callouts { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  .boss-mvp { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 4px; padding: 3.5px 6px; font-size: 6.35pt; line-height: 1.28; color: #14532d; }
  .boss-drop { background: #fef2f2; border: 1px solid #fecaca; border-radius: 4px; padding: 3.5px 6px; font-size: 6.35pt; line-height: 1.28; color: #7f1d1d; }
  .tag-mvp { display: inline-block; font-size: 5.5pt; font-weight: 800; text-transform: uppercase; background: #16a34a; color: #fff; padding: 0.5px 4px; border-radius: 3px; margin-right: 4px; }
  .tag-drop { display: inline-block; font-size: 5.5pt; font-weight: 800; text-transform: uppercase; background: #dc2626; color: #fff; padding: 0.5px 4px; border-radius: 3px; margin-right: 4px; }
  .ti-box { background: #f8fafc; border: 1px solid #94a3b8; border-left: 4px solid #0f172a; border-radius: 5px; padding: 5px 8px; margin-bottom: 6px; }
  .ti-box-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 3.5px; }
  .ti-box-title { font-size: 7pt; font-weight: 800; color: #0f172a; text-transform: uppercase; letter-spacing: 0.3px; }
  .ti-pillars { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
  .ti-pillars { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
  .ti-pillar { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 4px; padding: 3px 5px; }
  .ti-p-name { font-size: 5.6pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .ti-p-score { font-size: 7.4pt; font-weight: 800; color: #0f172a; margin: 1px 0; }
  .ti-p-note { font-size: 5.5pt; line-height: 1.22; color: #334155; }
  table.pb { width: 100%; border-collapse: collapse; font-size: 6.7pt; border: 1px solid #cbd5e1; margin-bottom: 2px; }
  table.pb th { background: #1e293b; color: #fff; font-size: 5.7pt; text-transform: uppercase; letter-spacing: 0.3px; padding: 3px 4px; text-align: center; }
  table.pb th.left { text-align: left; background: #0f172a; }
  table.pb td { padding: 2.5px 4px; text-align: center; border-bottom: 1px solid #e2e8f0; border-right: 1px solid #f1f5f9; vertical-align: middle; line-height: 1.22; }
  table.pb td.left, table.pb td.note { text-align: left; }
  table.pb td.boss { text-align: left; font-weight: 700; background: #f1f5f9; }
  table.pb tr.wipe td { background: #fef2f2; }
  table.pb td.note { font-size: 6.1pt; color: #334155; }
  table.pb .best { color: #065f46; font-weight: 800; }
  table.pb .worst { color: #991b1b; font-weight: 800; }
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
  .cover-page .benchmark-note { margin-bottom: 5px; padding: 4px 8px; }
  .cover-page .page-footer { padding-top: 3px; }
  .stat-card.accent-green { border-top-color: #059669; }
  .stat-card.accent-amber { border-top-color: #d97706; }
  .stat-card.accent-red { border-top-color: #dc2626; }
  .stat-card.accent-navy { border-top-color: #1e3a5f; }
"""

NA_SPEED = "Median kill time not captured for this run"


def pill(g):
    if g in ("—", "", None):
        return "<span style='color:#94a3b8'>—</span>"
    return f"<span class='grade-pill {grade_class(g)}'>{g}</span>"


def render_cover(run, total):
    cards = "".join(
        f"<div class='stat-card {c}'><div class='stat-label'>{l}</div><div class='stat-val'>{v}</div><div class='stat-sub'>{s}</div></div>"
        for c, l, v, s in run["cards"])
    cols = run["columns"]  # list of (key, header)
    head = "".join(f"<th>{h}</th>" for _, h in cols)
    rows = []
    for p in run["players"]:
        cells = []
        for key, _ in cols:
            if key == "ti":
                ti = p.get("tank_index")
                if ti:
                    cells.append(f"<td><span class='ti-badge {grade_class(ti['grade'])}'>{ti['score']}·{ti['grade']}</span><span class='ti-sub'>{ti['scope']}</span></td>")
                else:
                    cells.append("<td><span style='color:#94a3b8'>—</span></td>")
            elif key == "output" and p.get("tank_index") and p["grades"].get("output", ("—",))[0] == "—":
                cells.append("<td><span style='color:#64748b;font-size:5.6pt'>See Tank Index</span></td>")
            else:
                g, n = p["grades"].get(key, ("—", ""))
                sub = f"<span class='ti-sub'>{n}</span>" if n else ""
                cells.append(f"<td>{pill(g)}{sub}</td>")
        rows.append(
            f"<tr><td class='left'><strong>{p['name']}</strong><span class='sp'>{p['spec']} · {p['ilvl']}</span></td>"
            + "".join(cells)
            + f"<td>{pill(p['overall'])}</td><td class='hl'>{p['highlight']}</td></tr>")
    swap = f"<div class='swap-box'>{run['swap_note']}</div>" if run.get("swap_note") else ""
    return f"""
  <section class="page cover-page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-banner-left">
          <div class="cover-eyebrow">{run['eyebrow']}</div>
          <div class="cover-title">{run['title']}</div>
          <div class="cover-sub">{run['subtitle']}</div>
        </div>
        <div class="cover-banner-right">
          <div class="auditor-stamp">
            <div class="stamp-label">CERTIFIED AUDIT BY</div>
            <div class="stamp-name">Zazzik Wizenblatt</div>
            <div class="stamp-role">Senior Raid &amp; Dungeon Auditor · Steamwheedle Cartel</div>
          </div>
        </div>
      </div>
      <div class="summary-grid">{cards}</div>
      <div class="cover-roast"><span class="opener-tag">Zazzik Wizenblatt's Executive Audit — Report v2 (Updated Zazzik Standard)</span><br>{run['cover_roast']}</div>
      <div class="cover-sec-title">{run['table_title']}</div>
      <table class="score-table">
        <thead><tr><th class="left" style="width:21%">Player (Spec · ilvl)</th>{head}<th style="width:6.5%">Over-<br>all</th><th class="left" style="width:28%">Key Highlight</th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
      {swap}
      <div class="benchmark-note">{run['benchmark_note']}</div>
      <footer class="page-footer"><span>{run['foot']}</span><span>Page 1 of {total}</span></footer>
    </div>
  </section>"""


def render_boss_page(run, total):
    ledger, cards = [], []
    for b in run["bosses"]:
        sp = {"fast": "speed-fast", "slow": "speed-slow"}.get(b.get("speed_kind"), "speed-na")
        ledger.append(
            f"<tr><td class='left'><strong>{b['boss']}</strong></td><td><strong>{b['result']}</strong></td>"
            f"<td>{b['dur']}</td><td>{b.get('median', '—')}</td><td><span class='speed-pill {sp}'>{b.get('speed', NA_SPEED)}</span></td>"
            f"<td class='left' style='font-size:5.9pt'>{b.get('tanks', '')}</td></tr>")
        c_cls = {"fast": "fast", "wall": "wall"}.get(b.get("speed_kind"), "")
        cards.append(f"""
        <div class="boss-card {c_cls}">
          <div class="boss-card-head">
            <span class="boss-card-title">{b['boss']}</span>
            <span class="boss-card-meta">{b['result']} · <strong>{b['dur']}</strong> &nbsp;·&nbsp; Kill speed vs Forever median: <span class="speed-pill {sp}">{b.get('speed', NA_SPEED)}</span></span>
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
      <div class="cover-sec-title" style="margin-top:0">Boss-by-Boss Ledger — {run['short_name']}</div>
      <table class="score-table">
        <thead><tr><th class="left">Boss / Encounter</th><th>Result</th><th>Duration</th><th>Forever<br>Median</th><th>Kill Speed vs Median</th><th class="left">Tanking / Roles</th></tr></thead>
        <tbody>{''.join(ledger)}</tbody>
      </table>
      <div class="cover-sec-title">Per-Boss Synopses — Fight Breakdown, MVP &amp; Ball Dropper</div>
      <div class="boss-syn-grid">{''.join(cards)}</div>
      <div class="method-grid">
        <div class="method-card">
          <div class="method-title">Zazzik Tank Index Formula (0–100 → F to S+)</div>
          Tanks are never judged on raw raid DPS or healer HPS. Every tank/off-tank is graded on four log-verifiable pillars:
          <strong>Threat &amp; Boss Control (30%)</strong>, <strong>Mitigation &amp; Survivability (30%)</strong>,
          <strong>Raid Protection &amp; Utility (20%)</strong>, and <strong>Tempo &amp; Tank-Spec Output vs. Tank Median (20%)</strong>.
          Off-tanks and spec-swappers are graded on the job they actually played on each fight.
        </div>
        <div class="method-card gold">
          <div class="method-title">{run['cons_title']}</div>
          {run['cons_text']}
        </div>
      </div>
      <div class="pb-note">{run.get('boss_note', '')}</div>
      <footer class="page-footer"><span>{run['foot']}</span><span>Page 2 of {total}</span></footer>
    </div>
  </section>"""


def render_pb(run, p):
    cols = run["pb_cols"]
    head = "".join(f"<th>{c}</th>" for c in cols)
    rows = []
    for r in p["pb"]:
        label, vals, note = r[0], r[1], r[2] if len(r) > 2 else ""
        cls = " class='wipe'" if len(r) > 3 and r[3] == "wipe" else ""
        tds = "".join(f"<td>{v}</td>" for v in vals)
        rows.append(f"<tr{cls}><td class='boss'>{label}</td>{tds}<td class='note'>{note}</td></tr>")
    return f"""<table class="pb"><thead><tr><th class="left">Boss / Pull</th>{head}<th class="left">Notes &amp; Receipts</th></tr></thead><tbody>{''.join(rows)}</tbody></table>"""


def render_player(run, p, num, page, total):
    ogc = grade_class(p["overall"])
    cats = "".join(
        f"<div class='cat-card'><div class='cat-name'>{name}</div><div class='cat-pill {grade_class(g)}'>{g}</div><div class='cat-note'>{n}</div></div>"
        for name, (g, n) in p["strip"])
    cats += f"<div class='cat-card'><div class='cat-name'>Overall Grade</div><div class='cat-pill {ogc}'>{p['overall']}</div><div class='cat-note'>{p.get('overall_note', '')}</div></div>"
    ti_html = ""
    if p.get("tank_index"):
        ti = p["tank_index"]
        pillars = "".join(
            f"<div class='ti-pillar'><div class='ti-p-name'>{a}</div><div class='ti-p-score'>{b}</div><div class='ti-p-note'>{c}</div></div>"
            for a, b, c in ti["pillars"])
        ti_html = f"""
      <div class="ti-box">
        <div class="ti-box-head"><span class="ti-box-title">Zazzik Tank Index Breakdown — {ti['scope']}</span>
          <span class="ti-badge {grade_class(ti['grade'])}">{ti['score']} / 100 · {ti['grade']}</span></div>
        <div class="ti-pillars">{pillars}</div>
      </div>"""
    well = "".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["well"])
    fixes = "".join(f"<li><strong>{t}</strong> {b}</li>" for t, b in p["fixes"])
    rc = ROLE_CLASS.get(p["role"], "badge-melee")
    last = " last-page" if page == total else ""
    return f"""
  <section class="page player-page{last}">
    <div class="page-inner">
      <div class="player-header">
        <div class="player-header-left">
          <div class="player-eyebrow"><span>{run['player_eyebrow']} · PLAYER AUDIT #{num}</span><span class="role-badge {rc}">{p['role']}</span></div>
          <div class="player-name">{p['name']}</div>
          <div class="player-meta">{p['spec']} &nbsp;·&nbsp; {p['ilvl']}</div>
        </div>
        <div class="overall-grade-box {ogc}"><span class="og-label">Overall Grade</span><span class="og-val">{p['overall']}</span></div>
      </div>
      <div class="grade-strip" style="grid-template-columns: repeat({len(p['strip']) + 1}, 1fr);">{cats}</div>
      <div class="opener-box"><div class="opener-tag">Zazzik Wizenblatt's One-Line Verdict</div><br>{p['opener']}</div>{ti_html}
      <div class="section">
        <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Per-Boss Numbers</h2>
        {render_pb(run, p)}
        <div class="pb-note">{p.get('pb_note', run.get('pb_note', ''))}</div>
      </div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What They Did Well</h2><ul class="well-list">{well}</ul></div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-red"></span>Biggest Fixes — Zazzik's Roast (WoW Forever 1.60.1)</h2><ol class="fix-list">{fixes}</ol></div>
      <footer class="page-footer"><span>{run['foot']}</span><span>Page {page} of {total}</span></footer>
    </div>
  </section>"""


def build(run):
    total = 2 + len(run["players"])
    pages = "".join(render_player(run, p, i + 1, i + 3, total) for i, p in enumerate(run["players"]))
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{run['doc_title']}</title>
<style>{base.CSS}{CSS_EXTRA}</style></head><body>{render_cover(run, total)}{render_boss_page(run, total)}{pages}</body></html>"""
    os.makedirs(os.path.dirname(run["html_path"]), exist_ok=True)
    with open(run["html_path"], "w", encoding="utf-8") as fh:
        fh.write(html)
    res = subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox", "--print-to-pdf-no-header",
                          f"--print-to-pdf={run['pdf_path']}", f"file://{run['html_path']}"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr)
    print(f"Built {run['pdf_path']} ({total} expected pages)")
