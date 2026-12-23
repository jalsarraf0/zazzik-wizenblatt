
HIGHLIGHT = {
 "Kaze Moonstalker": "Best damage (+12.3% avg) and fewest deaths (4)",
 "Lumbro Jack": "Solo-tanked the WoS kill as Guardian, +35.3% vs bear tank median",
 "Sorry Apslar": "#1 DPS on the WoS kill (951.5); 4 Power Overwhelming deaths",
 "Sylvie Stormrider": "21 Khalith dispels; died on all 6 WoS wipes",
 "Gördan Cole": "#1 on Chillhowl; Subtlety on Khalith -32.4%",
 "Pill Papa": "Near median on WoS kill (-1.4%); 6 wipe deaths",
 "Daemon Grimveil": "Died 0:08 on Chillhowl; smart Frost swap on Khalith",
 "Los Pants": "Chillhowl only: 283.0 HPS (-47.2%), 0 deaths",
 "Aludra Vashai": "2 Hydraulic Press deaths; Fury on kill -61.7%",
 "Sirena Celese": "-35.8% avg vs Ret median; 8 Khalith dispels",
 "Nvek Josben": "8 deaths incl. 3 on wipe #6; solo-tanked wipe #5 to 18%",
}
SPECS = {
 "Kaze Moonstalker": "BM Hunter",
 "Lumbro Jack": "Feral Druid → Guardian (WoS kill)",
 "Sorry Apslar": "Combat Rogue",
 "Sylvie Stormrider": "Resto Druid",
 "Gördan Cole": "Combat Rogue → Subtlety (Khalith)",
 "Pill Papa": "Holy Priest (Amethrax onward)",
 "Daemon Grimveil": "Arcane Mage → Frost (Khalith)",
 "Los Pants": "Holy Priest (Chillhowl only)",
 "Aludra Vashai": "Prot Warrior → Fury (WoS #5 &amp; kill)",
 "Sirena Celese": "Ret Paladin → Prot (WoS wipe #4)",
 "Nvek Josben": "Prot Warrior → Fury (Khalith, WoS kill)",
}
ILVL = {"Kaze Moonstalker":"63","Lumbro Jack":"60","Sorry Apslar":"58","Sylvie Stormrider":"61","Gördan Cole":"61","Pill Papa":"56","Daemon Grimveil":"60","Los Pants":"59","Aludra Vashai":"61","Sirena Celese":"57","Nvek Josben":"56"}

LEDGER = [
 ("1", "Chillhowl", "6", "8:12 PM", "3:27", "KILL", False, "Los Pants healing with Sylvie. Daemon dead at 0:08 (23.0 DPS); Kaze to Snowlder Toss at 3:08."),
 ("2", "Amethrax", "22", "8:40 PM", "3:15", "KILL", False, "Pill Papa takes over healing. <strong>0 deaths.</strong> Kaze 621.9 DPS."),
 ("3", "Elder Tangleclaw", "32", "9:00 PM", "4:17", "KILL", False, "<strong>0 deaths.</strong> Chain Lightning is handled by spreading, not interrupting."),
 ("4", "Khalith &amp; Arrax", "38", "9:36 PM", "4:11", "KILL", False, "1 tank (Aludra); Daemon Frost, Gördan Subtlety, Nvek Fury. 47 dispels. 3 deaths at 4:10–4:11."),
 ("5", "Well of Sorrow · wipe #1", "47", "10:08 PM", "2:18", "WIPE 68%", True, "9 deaths; Daemon 0:43 and Lumbro 0:55 early; 3 to Power Overwhelming."),
 ("6", "Well of Sorrow · wipe #2", "49", "10:31 PM", "2:35", "WIPE 59%", True, "9 deaths; Gördan first at 1:26 (PO); Daemon last to Violent Swell 2:35."),
 ("7", "Well of Sorrow · wipe #3", "50", "10:39 PM", "2:50", "WIPE 44%", True, "10 deaths—full raid down. Aludra to Hydraulic Press 2:49."),
 ("8", "Well of Sorrow · wipe #4", "51", "10:46 PM", "2:11", "WIPE 54%", True, "3-tank experiment (Sirena Prot). 10 deaths; Pill Papa first at 1:17."),
 ("9", "Well of Sorrow · wipe #5", "52", "10:58 PM", "3:09", "WIPE 18%", True, "Nvek solo tank, Aludra Fury. Aludra first death 2:02; 9 deaths."),
 ("10", "Well of Sorrow · wipe #6", "53", "11:10 PM", "4:13", "WIPE 5.4%", True, "<strong>Heartbreaker:</strong> Nvek died 3 times (1:36, 1:53, 2:19); Kaze last to Violent Swell."),
 ("11", "Well of Sorrow · pull #7", "54", "11:25 PM", "3:24", "KILL", False, "<strong>Lumbro solo tank (Guardian)</strong>, Aludra &amp; Nvek Fury. <strong>0 deaths.</strong>"),
]

def render_cover(total):
    cards = [
        ("navy", "Bosses Cleared", "5 / 5", "Open-wing bosses · 11 boss pulls"),
        ("red", "Well of Sorrow", "6 Wipes", "68% → 59% → 44% → 54% → 18% → 5.4%, then kill"),
        ("amber", "Deaths on Boss Pulls", "64", "59 of them on the 6 Well of Sorrow wipes"),
        ("red", "Raid Consumables", "0 Potions", "Combat &amp; health potions, every player, every boss"),
    ]
    cards_html = "".join(f'<div class="stat-card {c}"><div class="stat-label">{l}</div><div class="stat-val">{v}</div><div class="stat-sub">{s}</div></div>' for c, l, v, s in cards)
    led = ""
    for n, b, fid, t, dur, res, wipe, note in LEDGER:
        cls = ' class="wipe-row"' if wipe else ""
        tag = "tag-red" if wipe else "tag-kill"
        led += f'<tr{cls}><td>{n}</td><td class="left"><strong>{b}</strong></td><td>{fid}</td><td>{t}</td><td>{dur}</td><td><span class="res-pill {tag}">{res}</span></td><td class="left">{note}</td></tr>'
    score = ""
    for p in PLAYERS:
        g = {c: gr for c, gr, _ in p["grades"]}
        dd = player_deaths(p["name"])
        tdn = sum(len(v) for v in dd.values())
        _, avg = render_pb(p["name"])
        rc = ROLE_CLASS[p["role"]]
        score += f"""<tr><td class="left"><strong>{p['name']}</strong><span class="sp">{SPECS[p['name']]}</span></td>
          <td><span class="role-badge {rc}">{p['role']}</span></td><td>{ILVL[p['name']]}</td><td>{dpct(avg)}</td><td>{tdn}</td>
          <td>{pill(g['Output vs Median'])}</td><td>{pill(g['Survivability'])}</td><td>{pill(g['Mechanics / Execution'])}</td>
          <td>{pill(g['Raid Consumables'])}</td><td>{pill('TBD')}</td><td>{pill(p['overall'])}</td>
          <td class="hl">{HIGHLIGHT[p['name']]}</td></tr>"""
    return f"""
  <section class="page cover-page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-banner-left">
          <div class="cover-eyebrow">Steamwheedle Cartel Performance &amp; Loot Audit · WoW Forever 1.60.1</div>
          <div class="cover-title">The Barrow Deeps — Zazzik Wizenblatt’s Graded Roast</div>
          <div class="cover-sub">Tue, Dec 22, 2026 · WCL Forever <strong>vwdmXjQR84Z9nrTp</strong> (“Barrow Deeps 2.0”) · 10-player raid, 11 participants · 5/5 open-wing bosses cleared · 6 Well of Sorrow wipes before the Fight 54 kill</div>
        </div>
        <div class="auditor-stamp"><div class="stamp-label">Certified Audit By</div><div class="stamp-name">Zazzik Wizenblatt</div><div class="stamp-role">Senior Raid Auditor · Steamwheedle Cartel</div></div>
      </div>
      <div class="summary-grid">{cards_html}</div>
      <div class="cover-roast"><div class="opener-tag">Zazzik’s Opening Statement</div><br>
        “Four bosses, four clean kills, and I was already counting my cut. Then the <strong>Well of Sorrow</strong> opened for business and charged you rent <strong>six times</strong>—68%, 59%, 44%, 54%, 18%, and a gut-punch <strong>5.4%</strong>—for <strong>59 deaths</strong>, roughly an hour and seventeen minutes of clock, and <strong>not one potion</strong> drunk by anybody. The seventh pull finally died with a bear named Lumbro tanking alone. Pay attention, buy consumables, and stop donating repair bills to a puddle.”</div>

      <div class="cover-sec-title"><span class="sec-bar bar-red"></span>Boss-by-Boss Ledger — 5 Kills, 6 Well of Sorrow Wipes (times as displayed on the Warcraft Logs report)</div>
      <table class="ledger-table"><thead><tr><th>#</th><th class="left">Boss</th><th>Fight</th><th>Time</th><th>Dur.</th><th>Result</th><th class="left">Zazzik’s Audit Note</th></tr></thead><tbody>{led}</tbody></table>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>Roster Scorecard — Graded Per Boss Against the Spec &amp; Role Actually Played</div>
      <table class="score-table"><thead><tr><th class="left">Player &amp; Spec(s)</th><th>Role</th><th>ilvl</th><th>Avg vs<br>Median</th><th>Deaths</th><th>Output<br>vs Median</th><th>Surviv-<br>ability</th><th>Mechanics /<br>Execution</th><th>Raid<br>Consumables</th><th>Loot<br>Goblin</th><th>Overall</th><th class="left">Key Highlight</th></tr></thead><tbody>{score}</tbody></table>
      <div class="benchmark-note"><strong>Grading Key (F–S+):</strong> <span class="legend-inline"><span class="legend-chip g-s">S+ / S</span> <span class="legend-chip g-a">A</span> <span class="legend-chip g-b">B</span> <span class="legend-chip g-c">C</span> <span class="legend-chip g-d">D</span> <span class="legend-chip g-f">F</span></span> &nbsp;<strong>S</strong> = Cartel Hall of Fame; <strong>A</strong> = well above median; <strong>B</strong> = solid; <strong>C</strong> = mixed; <strong>D</strong> = leaking gold; <strong>F</strong> = Cartel disaster. “Avg vs Median” averages each attended kill’s delta against the WCL Forever 50th-percentile median for the spec/role played on that kill (Daemon’s Chillhowl death pull drags his average to -24.9%).</div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Spec Swaps Detected — Each Graded Fairly Against the Spec Played</div>
      <div class="swap-box"><strong>Healers:</strong> Los Pants (Holy) healed <strong>Chillhowl only</strong>; Pill Papa (Holy) joined from Amethrax on—neither is penalized for missed bosses. &nbsp;<strong>Khalith &amp; Arrax:</strong> Daemon → <strong>Frost</strong> (Khalith slows), Gördan → <strong>Subtlety</strong>, Nvek → <strong>Fury</strong> (Aludra solo tank). &nbsp;<strong>Well of Sorrow:</strong> wipe #4 (Fight 51) Sirena → <strong>Protection</strong> (3 tanks); wipe #5 (Fight 52) Aludra → <strong>Fury</strong> (Nvek solo tank); <strong>kill (Fight 54) Lumbro solo-tanked as Guardian while both Aludra &amp; Nvek went Fury.</strong></div>

      <div class="goblin-award-box">
        <div class="goblin-card shame"><div class="goblin-head"><span class="goblin-title">Loot Goblin Audit — TBD</span><span class="goblin-badge">Pending</span></div>Warcraft Logs doesn’t track loot rolls—hand Zazzik the loot list and he’ll audit the freeloaders. Loot Goblin counts <strong>actual loot won</strong>, not gear or ilvl.</div>
        <div class="goblin-card value"><div class="goblin-head"><span class="goblin-title">The Potion Drought (Real Raid = Real Rules)</span><span class="goblin-badge">All F</span></div>Every boss summary shows <strong>Combat Potions 0</strong> and <strong>Healthstones &amp; Potions 0</strong> for every player. Wipe #6 did show a Demonic Rune (894 self-damage). Greater Frost Protection Potions, Health Potions and Natural Flasks matter on a Frost healer check like Well of Sorrow.</div>
      </div>
      <div class="table-footnote">Benchmarks: live Warcraft Logs Forever Barrow Deeps statistics, 2-week 50th percentile, per boss and spec. WCL Forever offers no ilvl-bracket filter, so medians span all gear levels; raid ilvl was 59.3–59.7. Zero interrupts were recorded on any boss pull—none of these bosses has a required interrupt (Elder Tangleclaw’s Chain Lightning is handled by spreading 8–10 yards). This report covers tonight’s run only.</div>
      <footer class="page-footer"><span>{FOOT}</span><span>Page 1 of {total}</span></footer>
    </div>
  </section>"""

def build():
    total = 1 + len(PLAYERS)
    pages = "".join(render_player(p, i + 1, i + 2, total) for i, p in enumerate(PLAYERS))
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Zazzik Wizenblatt Audit — Barrow Deeps (Dec 22, 2026)</title>
<style>{base.CSS}{EXTRA_CSS}</style></head><body>{render_cover(total)}{pages}</body></html>"""
    with open(HTML, "w", encoding="utf-8") as fh:
        fh.write(html)
    res = subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox", "--print-to-pdf-no-header", f"--print-to-pdf={PDF}", f"file://{HTML}"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr)
    print("built", PDF)

if __name__ == "__main__":
    build()
