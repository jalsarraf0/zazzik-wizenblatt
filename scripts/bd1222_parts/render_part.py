
# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
EXTRA_CSS = ubrs.EXTRA_CSS + """
  .cover-page .cover-roast { font-size: 6.6pt; line-height: 1.3; padding: 5px 8px; margin-bottom: 5px;
     background: #fffbeb; border: 1px solid #fcd34d; border-left: 4px solid #d97706; border-radius: 5px; }
  .cover-page .cover-roast .opener-tag { font-size: 6pt; }
  table.score-table { width: 100%; border-collapse: collapse; font-size: 6.5pt; border: 1px solid #cbd5e1; margin-bottom: 3px; }
  table.score-table thead th { background: #0f172a; color: #fff; font-size: 5.6pt; font-weight: 700; text-transform: uppercase;
     letter-spacing: 0.3px; padding: 3px 4px; text-align: center; line-height: 1.15; }
  table.score-table thead th.left { text-align: left; }
  table.score-table tbody td { padding: 2.6px 4px; border-bottom: 1px solid #e2e8f0; text-align: center; vertical-align: middle; line-height: 1.2; }
  table.score-table tbody tr:nth-child(even) td { background: #f8fafc; }
  table.score-table td.left { text-align: left; }
  table.score-table td.hl { text-align: left; font-size: 6.1pt; color: #334155; }
  table.score-table .sp { display: block; font-size: 5.7pt; color: #64748b; }
  table.score-table .grade-pill { font-size: 6.4pt; padding: 0.8px 4px; min-width: 22px; }
  table.pb { width: 100%; border-collapse: collapse; font-size: 6.9pt; border: 1px solid #cbd5e1; margin-bottom: 2px; }
  table.pb th { background: #1e293b; color: #fff; font-size: 5.9pt; text-transform: uppercase; letter-spacing: 0.3px; padding: 3.4px 5px; text-align: center; }
  table.pb th.left { text-align: left; background: #0f172a; }
  table.pb td { padding: 3px 5px; text-align: center; border-bottom: 1px solid #e2e8f0; border-right: 1px solid #f1f5f9; vertical-align: middle; line-height: 1.25; }
  table.pb td.left { text-align: left; }
  table.pb td.boss { text-align: left; font-weight: 700; background: #f1f5f9; white-space: nowrap; }
  table.pb tr.wipe td { background: #fef2f2; }
  table.pb tr.absent td { color: #94a3b8; font-style: italic; }
  table.pb td.note { text-align: left; font-size: 6.4pt; color: #334155; }
  table.pb .swap { display:inline-block; font-size: 5.4pt; font-weight: 800; background: #fef3c7; color: #92400e; border: 1px solid #fbbf24; border-radius: 6px; padding: 0 3px; margin-left: 3px; }
  .pb-note { font-size: 6.3pt; color: #64748b; line-height: 1.3; }
  .swap-box { font-size: 6.4pt; line-height: 1.3; padding: 4px 8px; margin-bottom: 5px; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #1e3a5f; border-radius: 5px; }
  .player-page ul.well-list li, .player-page ol.fix-list li { font-size: 7.7pt; line-height: 1.34; margin-bottom: 3.5px; }
  .player-page .opener-box { font-size: 7.9pt; line-height: 1.36; padding: 7px 10px; margin-bottom: 7px; }
  .player-page .section { margin-bottom: 7px; }
  .player-page .grade-strip { margin-bottom: 7px; }
  .player-page .player-header { margin-bottom: 7px; padding-bottom: 6px; }
  .cat-card .cat-note { font-size: 5.7pt; }
"""

FOOT = "Zazzik Wizenblatt Audit · Barrow Deeps 2.0 (WCL Forever vwdmXjQR84Z9nrTp) · Tue Dec 22, 2026 · WoW Forever 1.60.1 · Raid potion rules apply"

def pill(g):
    return f'<span class="grade-pill {grade_class(g)}">{g}</span>'

def boss_notes(p, f):
    dd = player_deaths(p)
    notes = []
    if f == "6" and p == "Daemon Grimveil": notes.append("Died 0:08 (Melee)—23.0 DPS for the kill")
    if f == "6" and p == "Kaze Moonstalker": notes.append("Died 3:08 (Snowlder Toss)")
    if f == "6" and p == "Los Pants": notes.append("Only boss attended; Sylvie 655.0 HPS same pull")
    if f == "38":
        if p == "Daemon Grimveil": notes.append("Swapped to Frost for Khalith slows")
        if p == "Gördan Cole": notes.append("Swapped to Subtlety")
        if p == "Nvek Josben": notes.append("Swapped to Fury (Aludra solo tank)")
        if p == "Aludra Vashai": notes.append("Solo tank; died 4:10 Ruinous Blight")
        dz = {"Sylvie Stormrider": 21, "Lumbro Jack": 8, "Sirena Celese": 8, "Aludra Vashai": 3, "Daemon Grimveil": 3, "Kaze Moonstalker": 2, "Sorry Apslar": 2}.get(p)
        if dz: notes.append(f"{dz} dispels")
        if p in ("Gördan Cole",): notes.append("Died 4:10 Ruinous Blight")
        if p == "Sorry Apslar": notes.append("Died 4:11 Melee")
    if f == "54":
        if p == "Lumbro Jack": notes.append("SOLE TANK as Guardian; Aludra &amp; Nvek Fury")
        if p in ("Aludra Vashai", "Nvek Josben"): notes.append("Swapped to Fury DPS")
    return "; ".join(notes)

SWAPS = {("Daemon Grimveil","38"),("Gördan Cole","38"),("Nvek Josben","38"),("Lumbro Jack","54"),("Aludra Vashai","54"),("Nvek Josben","54")}

def wipe_role(p, f):
    if f == "51" and p == "Sirena Celese": return "Protection (3-tank pull)"
    if f == "52" and p == "Aludra Vashai": return "Fury DPS (Nvek solo tank)"
    if f == "52" and p == "Nvek Josben": return "Prot, solo tank"
    if p in ("Aludra Vashai", "Nvek Josben") and f in ("47","49","50","53"): return "Prot tank"
    if p == "Sirena Celese": return "Ret DPS"
    return None

def render_pb(p):
    dd = player_deaths(p)
    rows = []
    deltas = []
    for f in ["6", "22", "32", "38", "54"]:
        label = f"{BOSS_LABEL[f]}<span style='display:block;font-weight:500;color:#64748b;font-size:5.8pt'>{BOSS_DUR[f]}</span>"
        if p == "Los Pants" and f != "6":
            rows.append(f"<tr class='absent'><td class='boss'>{label}</td><td colspan='6'>Not present — Pill Papa healed from Amethrax onward (not penalized)</td></tr>")
            continue
        if p == "Pill Papa" and f == "6":
            rows.append(f"<tr class='absent'><td class='boss'>{label}</td><td colspan='6'>Not present — Los Pants healed Chillhowl (not penalized)</td></tr>")
            continue
        spec, key, bucket, role = played(p, f)
        v, oh = kill_value(p, f)
        m = med[BOSS_KEY[f]][bucket][key][0]
        d = pct(v, m)
        deltas.append(d)
        metric = "HPS" if bucket == "hps" else "DPS"
        swap = "<span class='swap'>SWAP</span>" if (p, f) in SWAPS else ""
        klass = {"Tank": "Prot"}.get(role)
        specl = f"{spec} {role}{swap}"
        val = f"<strong>{v:.1f}</strong> {metric}" + (f"<br><span style='color:#64748b;font-size:6pt'>{oh} OH</span>" if oh else "")
        dth = fmt_d(dd.get(f, []))
        note = boss_notes(p, f) or "—"
        rows.append(f"<tr><td class='boss'>{label}</td><td>{specl}</td><td>{val}</td><td>{m:.2f}</td><td>{dpct(d)}</td><td>{dth}</td><td class='note'>{note}</td></tr>")
    # wipe rows
    for i, f in enumerate(WIPES, 1):
        if p == "Los Pants":
            if i == 1:
                rows.append("<tr class='absent wipe'><td class='boss'>Well of Sorrow wipes #1–#6</td><td colspan='6'>Not present (not penalized)</td></tr>")
            continue
        dl = dd.get(f, [])
        role = wipe_role(p, f) or "—"
        cnt = len(dl)
        dtxt = fmt_d(dl) if dl else "<span style='color:#065f46;font-weight:700'>Survived</span>"
        rows.append(f"<tr class='wipe'><td class='boss'>WoS wipe #{i}<span style='display:block;font-weight:500;color:#64748b;font-size:5.8pt'>ended at {WIPE_PCT[f]}</span></td><td>{role}</td><td colspan='3' style='color:#64748b;font-size:6.2pt'>per-player wipe DPS/HPS not in extracted data</td><td>{dtxt}</td><td class='note'>{'<strong>' + str(cnt) + ' deaths</strong> this pull' if cnt > 1 else ('Died' if cnt == 1 else 'Alive at wipe')}</td></tr>")
    avg = sum(deltas) / len(deltas)
    return rows, avg

def render_player(p, num, page, total):
    rows, avg = render_pb(p)
    dd = player_deaths(p["name"])
    total_deaths = sum(len(v) for v in dd.values())
    ogc = grade_class(p["overall"])
    cats = "".join(f"""<div class="cat-card"><div class="cat-name">{c}</div><div class="cat-pill {grade_class(g)}">{g}</div><div class="cat-note">{n}</div></div>""" for c, g, n in p["grades"])
    cats += f"""<div class="cat-card"><div class="cat-name">Overall Grade</div><div class="cat-pill {ogc}">{p['overall']}</div><div class="cat-note">{total_deaths} deaths on boss pulls</div></div>"""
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
          <div class="player-meta">{p['spec']} &nbsp;·&nbsp; {p['ilvl']} &nbsp;·&nbsp; Audited by Zazzik Wizenblatt</div>
        </div>
        <div class="overall-grade-box {ogc}"><span class="og-label">Overall Grade</span><span class="og-val">{p['overall']}</span></div>
      </div>
      <div class="grade-strip" style="grid-template-columns: repeat(6, 1fr);">{cats}</div>
      <div class="opener-box"><div class="opener-tag">Zazzik Wizenblatt’s One-Line Verdict</div><br>{p['opener']}</div>
      <div class="section">
        <h2 class="sec-title"><span class="sec-bar bar-amber"></span>Per-Boss Numbers — Graded Against the Spec &amp; Role Played on Each Boss</h2>
        <table class="pb">
          <thead><tr><th class="left">Boss / Pull</th><th>Spec / Role Played</th><th>Output</th><th>WCL 50th% Median</th><th>vs Median</th><th>Deaths (cause, time)</th><th class="left">Mechanics / Notes</th></tr></thead>
          <tbody>{''.join(rows)}</tbody>
        </table>
        <div class="pb-note">Medians: live Warcraft Logs Forever zone statistics, 2-week 50th percentile, for the <strong>spec and role played on that boss</strong> (tank DPS medians for tanks, HPS for healers). WCL Forever has no ilvl-bracket filter, so medians span all gear levels. Average vs median on attended kills: <strong>{avg:+.1f}%</strong>. Killing-blow times are minutes:seconds into the pull.</div>
      </div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-emerald"></span>What They Did Well</h2><ul class="well-list">{well}</ul></div>
      <div class="section"><h2 class="sec-title"><span class="sec-bar bar-red"></span>Biggest Fixes — Zazzik’s Roast (WoW Forever 1.60.1)</h2><ol class="fix-list">{fixes}</ol></div>
      <footer class="page-footer"><span>{FOOT}</span><span>Page {page} of {total}</span></footer>
    </div>
  </section>"""
