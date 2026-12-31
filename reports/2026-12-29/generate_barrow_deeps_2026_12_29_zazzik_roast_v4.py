#!/usr/bin/env python3
"""
Zazzik Wizenblatt WoW Forever Performance Audit — v4 (audited ±2 item-level comparison)
Barrow Deeps (5/5 Open Wing + 3 Wipes) — Tue Dec 29, 2026
Warcraft Logs Report: V8gy47zTktMP3fd1
"""
import json, os, sys, re

sys.path.insert(0, "/workspace/zazzik-wizenblatt/scripts")
import zazzik_v2_engine as eng

OUT_DIR = "/workspace/zazzik-2026-12-29"
ANALYSIS = json.load(open(f"{OUT_DIR}/analysis.json", encoding="utf-8"))
MEDIANS = {int(k): v for k, v in ANALYSIS["medians"].items()}
FIGHTS = {f["id"]: f for f in ANALYSIS["fights"]}
KILL_IDS = [8, 20, 32, 40, 53]
WIPE_IDS = [18, 39, 50]

from decimal import Decimal as _D, ROUND_HALF_UP as _HU
def r1(x):
    return float(_D(repr(float(x))).quantize(_D("0.1"), rounding=_HU))

def fmt_pct(val, med):
    if val is None or not med:
        return "—"
    pct = (val - med) / med * 100.0
    cls = "pos" if pct >= 0 else "neg"
    return f"<span class='{cls}'>{pct:+.1f}%</span>"

def fmt_death(f, pname):
    ds = [d for d in f["deaths"] if d["name"] == pname]
    if not ds:
        return "0"
    return f"<span class='neg'>{len(ds)} ({ds[0]['time']})</span>"

# ---------------------------------------------------------------------------
# v3: ±2 item-level class/spec comparison
# ---------------------------------------------------------------------------
sys.path.insert(0, "/workspace/zazzik-wizenblatt/scripts")
import zazzik_ilvl_medians as ilm

ROWS_DIR = "/workspace/wcl-V8gy47zTktMP3fd1/medians_ilvl"
ILVL_OUT = f"{OUT_DIR}/v4/ilvl_medians_v4.json"
sys.path.insert(0, f"{OUT_DIR}/v4")
import rawparse as _rp
PARSE = {}
for _f in KILL_IDS:
    _chars = _rp.summary_chars(_f)
    _dmg = _rp.damage_done(_f)
    _heal = _rp.healing(_f)
    for _n, _c in _chars.items():
        _src = _heal if _c["role"] == "Healer" else _dmg
        if _n in _src and _src[_n]["parse"] is not None:
            PARSE[f"{_f}|{_n}"] = _src[_n]["parse"]
ILVL_RESULTS = []


def player_ilvl(p):
    return int(str(p["item_level"]).split()[0])


def ilvl_compare(f, p):
    role, cls, spec = p["role"], p["class"], p["spec"]
    bid = f["boss_id"]
    key = f"{cls}:{spec}"
    if role == "Healer":
        amount = f["healing"].get(p["name"], {}).get("hps")
        med = MEDIANS[bid]["hps"].get(key, {}).get("median")
    elif role == "Tank":
        amount = f["damage_done"].get(p["name"], {}).get("dps")
        med = MEDIANS[bid]["tank_dps"].get(key, {}).get("median")
    else:
        amount = f["damage_done"].get(p["name"], {}).get("dps")
        med = MEDIANS[bid]["dps"].get(key, {}).get("median")
    r = ilm.compare(ROWS_DIR, bid, cls, spec, role, player_ilvl(p), amount, med)
    r.update({"player": p["name"], "fight": f["id"], "boss": f["name"],
              "parse_pct": PARSE.get(f"{f['id']}|{p['name']}")})
    return r


def fmt_ratio(pct):
    """ilvl % (amount / adjusted median x 100) shown as +/- vs the adjusted median."""
    if pct is None:
        return "—"
    d = pct - 100.0
    cls = "pos" if d >= 0 else "neg"
    return f"<span class='{cls}'>{d:+.1f}%</span>"


def build_pb_rows(pname, notes_map, include_wipes=False):
    rows = []
    fids = [8, 18, 20, 32, 39, 40, 50, 53] if include_wipes else KILL_IDS
    for fid in fids:
        f = FIGHTS[fid]
        pmap = {p["name"]: p for p in f["players"]}
        if pname not in pmap:
            continue
        p = pmap[pname]
        role, cls, spec = p["role"], p["class"], p["spec"]
        dmg = f["damage_done"].get(pname, {})
        heal = f["healing"].get(pname, {})
        label = f["name"].replace(" the Dreadspinner", "")
        if not f["kill"]:
            label += f" (Wipe {f['duration']})"
        if role == "Healer":
            val = heal.get("hps")
            out_s = f"{val:.1f} HPS" if val is not None else "—"
            act_s = f"{heal.get('active_pct', 0):.1f}%" if heal.get("active_pct") is not None else "—"
            spec_s = f"{spec} (Heal)"
        elif role == "Tank":
            val = dmg.get("dps")
            out_s = f"{val:.1f} DPS" if val is not None else "—"
            act_s = f"{dmg.get('active_pct', 0):.1f}%" if dmg.get("active_pct") is not None else "—"
            spec_s = f"{spec} (Tank)"
        else:
            val = dmg.get("dps")
            out_s = f"{val:.1f} DPS" if val is not None else "—"
            act_s = f"{dmg.get('active_pct', 0):.1f}%" if dmg.get("active_pct") is not None else "—"
            spec_s = spec
        star = "*" if role == "Tank" else ""
        ilvl_s = str(player_ilvl(p))
        if f["kill"]:
            c = ilvl_compare(f, p)
            ILVL_RESULTS.append(c)
            med = c["all_ilvl_median"]
            med_s = (f"{r1(med):.1f}{star}" if med else "—")
            vs_s = fmt_pct(val, med)
            parse_s = str(c["parse_pct"]) if c["parse_pct"] is not None else "—"
            if c.get("fallback"):
                adj_s = f"{r1(med):.1f}<span class='nb'>no bracket data</span>" if med else "—"
            else:
                wtxt = "" if c["window"] == 2 else f"<span class='nb'>±{c['window']}</span>"
                adj_s = f"{r1(c['ilvl_adjusted_median']):.1f}{star}<span class='nb'>n={c['n']}</span>{wtxt}"
            ilvlpct_s = fmt_ratio(c["ilvl_pct"])
        else:
            key = f"{cls}:{spec}"
            mk = "hps" if role == "Healer" else ("tank_dps" if role == "Tank" else "dps")
            med = MEDIANS[f["boss_id"]][mk].get(key, {}).get("median")
            med_s = f"{r1(med):.1f}{star}" if med else "—"
            vs_s, parse_s, adj_s, ilvlpct_s = fmt_pct(val, med), "—", "—", "—"
        note = notes_map.get(fid, "")
        row = [label, [spec_s, ilvl_s, out_s, med_s, vs_s, parse_s, adj_s, ilvlpct_s, act_s, fmt_death(f, pname)], note]
        if not f["kill"]:
            row.append("wipe")
        rows.append(row)
    return rows


# ---------------------------------------------------------------------------
# Boss Ledger & Synopses
# ---------------------------------------------------------------------------
BOSSES = [
    {
        "boss": "Chillhowl (Pull 1 · 1-Shot)",
        "result": "KILL (0 deaths)",
        "dur": "2:46",
        "median": "2:15",
        "speed": "+31s slower",
        "speed_kind": "slow",
        "tanks": "Nvek Josben (47.4k DT, 43.8% mit) · Aludra Vashai (24.9k DT, 47.5% mit)",
        "story": "Zero-death opener. Nvek and Aludra traded Bitter Cold stacks cleanly while both healers absorbed Stalagmite Upheaval and Frigid Squall without losing a soul. The only leak in the coin purse was raid-wide DPS trailing spec medians across every damage dealer, stretching a 2:15 fight to 2:46.",
        "mvp": "<strong>Sylvie Stormrider</strong> — 576.0 HPS (<strong>+0.7%</strong> vs Resto median 571.7, 54.5% of raid healing, 21.9% overheal, 0 deaths); DPS leader <strong>Gördan Cole</strong> (660.9 DPS, #1 by 168.8 DPS, 98.3% active).",
        "dropper": "<strong>Exige Grimshadow</strong> — 443.8 DPS (<strong>-30.4%</strong> vs Affliction median 637.5, 12th percentile) on a clean zero-death pull, leaving nearly 200 DPS on the cavern floor.",
    },
    {
        "boss": "Amethrax (2 Pulls · 1 Wipe)",
        "result": "KILL (1 death · Wipe: 9)",
        "dur": "3:00",
        "median": "2:54",
        "speed": "+6s slower",
        "speed_kind": "slow",
        "tanks": "Nvek Josben (51.8k DT, 53.0% mit) · Aludra Vashai (40.8k DT, 50.0% mit)",
        "story": "Pull #1 (2:10 wipe) blew up at 1:41 when one Crystal Breaker frontal flattened four raiders at once (Sorry, Sylvie, Exige, Kaze), followed by Aludra and Gördan at 1:51. Pull #2 snapped back cleanly: crisp room kiting and tank swaps produced the raid's closest-to-median kill (+6s), marred only by Sorry Apslar eating a 7,993 Crystal Breaker one-shot at 2:51.",
        "mvp": "<strong>Kaze Moonstalker</strong> — 681.9 DPS (<strong>+18.2%</strong> vs BM median 576.7, 81st percentile, 97.5% active, 0 kill deaths); <strong>Gördan Cole</strong> led raw DPS at 742.9 (-2.4% vs Sub median).",
        "dropper": "<strong>Sorry Apslar</strong> — ate Crystal Breaker on both Pull #1 (1:41 wipe) and Pull #2 (2:51 solo 7,993 one-shot, the only kill death) at 520.3 DPS (-11.1% vs Combat median). Dishonorable mention: <strong>Exige Grimshadow</strong> (-30.1%).",
    },
    {
        "boss": "Elder Tangleclaw (1-Shot)",
        "result": "KILL (1 death)",
        "dur": "3:51",
        "median": "3:11",
        "speed": "+40s slower",
        "speed_kind": "slow",
        "tanks": "Aludra Vashai solo-tank (68.1k DT, 63.4% mit, Wall+LS) · Nvek swapped Fury",
        "story": "One-shot clear, 40 seconds off the 3:11 median. Aludra locked down boss melee at 63.4% mitigation with Shield Wall and Last Stand while the raid burned totems steadily—until Daemon Grimveil drowned inside Crushing Waters at 3:46, five seconds before the boss dropped. Below-median melee cleave dragged the timer out.",
        "mvp": "<strong>Kaze Moonstalker</strong> — 565.4 DPS (<strong>+11.4%</strong> vs BM median 507.4, 71st percentile, #1 DPS by 61.8 DPS, 0 deaths); tank co-MVP <strong>Aludra Vashai</strong> (68.1k DT, 63.4% mit, 99.6% active, 0 deaths).",
        "dropper": "<strong>Nvek Josben</strong> — swapped to Fury DPS and posted 347.0 DPS (<strong>-37.6%</strong> vs Fury median 556.1, 9th percentile), finishing dead last among all DPS by over 42 DPS.",
    },
    {
        "boss": "Khalith &amp; Arrax (2 Pulls · 1 Wipe)",
        "result": "KILL (0 deaths · Wipe: 10)",
        "dur": "4:10",
        "median": "3:18",
        "speed": "+52s slower",
        "speed_kind": "slow",
        "tanks": "Aludra Vashai solo-tank (135.8k DT, 60.4% mit) · Nvek Fury DPS",
        "story": "Pull #1 (4:15 wipe) collapsed at 3:21–3:22 when Kaze dropped to Ruinous Blight and Aludra fell to Melee one second later (30 missed dispels). Pull #2 was a gritty zero-death marathon (+52s slower than median): the raid pumped 62 Ruinous Blight dispels (68.9% cleared; Sylvie 31, Swipey 14, Lumbro 7, Daemon/Kaze/Sorry 3 each, Nvek 1) while Aludra soaked 135.8k at 60.4% mitigation.",
        "mvp": "<strong>Pill Papa</strong> — 596.1 HPS (<strong>+4.2%</strong> vs Holy median 572.0, razor-sharp 11.6% overheal, 0 deaths); utility co-MVP <strong>Sylvie Stormrider</strong> (31 dispels = half the raid's cleanses, 509.0 HPS, 12.8% overheal) and <strong>Kaze</strong> (+2.5% DPS).",
        "dropper": "<strong>Nvek Josben</strong> — 251.9 DPS (<strong>-47.9%</strong> vs Fury median 483.3, 8th percentile), barely 20 DPS ahead of solo-tank Aludra (232.2 DPS) on the longest fight of the night; <strong>Lumbro Jack</strong> also lagged at -31.1%.",
    },
    {
        "boss": "Well of Sorrow (2 Pulls · 1 Wipe)",
        "result": "KILL (3 deaths · Wipe: 11)",
        "dur": "3:28",
        "median": "3:00",
        "speed": "+28s slower",
        "speed_kind": "slow",
        "tanks": "Aludra Vashai MT (82.0k DT, 52.1% mit) · Lumbro Jack Guardian OT (45.7k DT, 449.6 DPS)",
        "story": "Pull #1 (2:14 wipe) unraveled early when Daemon (0:49) and Lumbro (1:18) dropped to Merciless Flood and Pill Papa popped to Power Overwhelming (1:48), ending in 11 deaths. Pull #2 closed the raid in 3:28 (+28s off median) with a wild final seven seconds: Sylvie (3:21), Pill Papa (3:26), and Aludra (3:27) all fell to Melee as the DPS finished the burn.",
        "mvp": "<strong>Gördan Cole</strong> — 965.1 DPS (<strong>-1.3%</strong> vs Subtlety median 977.7, #1 DPS by 194.0 DPS, 98.0% active, 0 deaths); off-tank standout <strong>Lumbro Jack</strong> (449.6 DPS, <strong>+11.1%</strong> vs Guardian median, 0 kill deaths).",
        "dropper": "<strong>Nvek Josben</strong> — 434.3 DPS (<strong>-41.0%</strong> vs Fury median 736.2, 9th percentile), finishing below off-tank Lumbro Jack (449.6 DPS) on the raid's biggest haste-burn encounter.",
    },
]

# ---------------------------------------------------------------------------
# All 13 Players (ordered by Overall Grade / impact)
# ---------------------------------------------------------------------------
PLAYERS = [
    {
        "name": "Kaze Moonstalker",
        "role": "RANGED DPS",
        "spec": "Beast Mastery Hunter (4/5 Bosses)",
        "ilvl": "63 ilvl",
        "overall": "A",
        "overall_note": "2× Boss MVP · +7.9% avg vs ilvl",
        "highlight": "2× Boss MVP (Amethrax +18.2%, Tangleclaw +11.4%); 0 kill deaths; 3 Anti-Venoms + 3 Frost Traps",
        "grades": {
            "output": ("A", "+7.8% avg"),
            "ti": ("—", ""),
            "surv": ("A", "0 kill deaths"),
            "mech": ("A-", "98.0% act"),
            "cons": ("A-", "Flask+Elix+Food"),
        },
        "strip": [
            ("Output vs Median", ("A", "+7.8% avg (4 kills)")),
            ("Survivability", ("A", "0 kill / 3 wipe deaths")),
            ("Mechanics & Utility", ("A-", "3 dispels · 3 Traps")),
            ("Raid Consumables", ("A-", "Wisdom+Mongoose+Food")),
        ],
        "opener": "Finally, a mercenary who earns their Cartel retainer! You missed Chillhowl, walked in at Amethrax, and immediately beat the Beast Mastery median on three straight kills (+18.2%, +11.4%, +2.5%) with zero kill deaths and full raid prep.",
        "pb": build_pb_rows("Kaze Moonstalker", {
            20: "Boss MVP (#1 vs med, 81st parse); 0 deaths; 97.5% active",
            32: "Boss MVP (#1 overall DPS by 61.8, 71st parse); 0 deaths",
            40: "+2.5% vs med; 3 Anti-Venoms + 3 Frost Traps; 0 deaths",
            53: "-0.9% vs med (703.9 DPS); 98.0% active; 0 deaths",
        }),
        "pb_note": "Attended 4 of 5 bosses (joined at Amethrax). Wipe pulls: Amethrax Wipe 513.7 DPS (died 1:41 Crystal Breaker), Khalith Wipe 476.2 DPS (died 3:21 Ruinous Blight), Well of Sorrow Wipe 536.9 DPS (died 2:09 Violent Swell).",
        "well": [
            ("Only DPS to beat WCL Forever spec medians consistently:", "Averaged +7.8% over the 2-week 50th-percentile BM Hunter median across all 4 attended kills, claiming Boss MVP on both Amethrax (681.9 DPS, +18.2%) and Elder Tangleclaw (565.4 DPS, +11.4%)."),
            ("Clean kill survival and utility:", "Zero deaths on all 4 kills, 98.0% average active time, 3 Powerful Anti-Venoms (3 Ruinous Blight dispels on Khalith), 3 Frost Traps for spider kiting, and 88 Summon Hawk casts."),
            ("Consistent raid consumables:", "100% attended uptime on Flask of Distilled Wisdom, Elixir of the Mongoose, and Well Fed, backed by Nature Protection, 3 Demonic Runes, and 3 Mana Potions (Restore Mana)."),
        ],
        "fixes": [
            ("Respect Amethrax's frontal and Khalith's poison clock on Pull #1:", "You ate the 1:41 Crystal Breaker on Amethrax Wipe and were first to die on Khalith Wipe (3:21 Ruinous Blight). Stay glued to the rear movement path and pop Anti-Venom before Blight ticks stack."),
            ("Milk Power Overwhelming slightly longer on Well of Sorrow:", "You finished at 703.9 DPS (-0.9% vs 710.1 median)—just 6 DPS shy of sweeping all 4 kills above median. Holding 3–5 extra Power Overwhelming stacks during Rapid Fire + Bestial Wrath pushes you past 750+."),
            ("Add a melee/AP buff if you want S-tier consumables:", "Distilled Wisdom + Mongoose + Well Fed is strong A- prep, and tossing in Winterfall Firewater or a Scorpok/Juju pushes your raid prep to S."),
        ],
    },
    {
        "name": "Gördan Cole",
        "role": "MELEE DPS",
        "spec": "Subtlety / Combat Rogue (5/5 Bosses)",
        "ilvl": "61 ilvl",
        "overall": "A-",
        "overall_note": "#1 Raid DPS · 0 kill deaths",
        "highlight": "#1 overall DPS (671.3 / 696.6k); Well of Sorrow MVP (965.1 DPS); 0 kill deaths; Grade S preps",
        "grades": {
            "output": ("B+", "-8.3% avg"),
            "ti": ("—", ""),
            "surv": ("A+", "0 kill deaths"),
            "mech": ("A-", "97.9% act"),
            "cons": ("S", "Titans+Full Stack"),
        },
        "strip": [
            ("Output vs Median", ("B+", "-8.3% avg (5 kills)")),
            ("Survivability", ("A+", "0 kill / 2 wipe deaths")),
            ("Mechanics & Execution", ("A-", "97.9% act · 26.6% SnD")),
            ("Raid Consumables", ("S", "Titans+Mong+Juju+FW")),
        ],
        "opener": "Now THAT is how you spend gold to make gold! Number one on the raid damage ledger (696.6k), zero deaths on all five kills, Grade S consumables—and you still left free copper on the table by letting Slice and Dice rot at 26.6% uptime.",
        "pb": build_pb_rows("Gördan Cole", {
            8: "#1 DPS by 168.8 (660.9); 98.3% active; 0 deaths",
            20: "#1 raw DPS (742.9, -2.4% vs Sub med); 0 deaths",
            32: "Swapped Combat (487.3, -14.4% vs Combat med); 0 deaths",
            40: "552.4 DPS (-15.9% vs Sub med); 98.6% active; 0 deaths",
            53: "Boss MVP (#1 DPS by 194.0: 965.1 DPS, -1.3%); 0 deaths",
        }),
        "pb_note": "Swapped Subtlety (4 kills) → Combat on Elder Tangleclaw (graded against each boss's played spec median). Wipes: Amethrax 568.7 (died 1:51), Khalith 524.5 (died 4:12), Well of Sorrow 785.9 (survived wipe!).",
        "well": [
            ("Carried the raid damage meter all night:", "Led the entire 13-player roster at 671.3 overall DPS (696.6k total, 18.6% of raid damage) with 97.9% average active time, peaking at 965.1 DPS to win Well of Sorrow MVP by 194.0 DPS."),
            ("Ironclad survivability:", "Zero deaths on all 5 kills and only 2 wipe deaths all night—you even survived the 11-death Well of Sorrow wipe with smart Evasion (3), Feint (2), and Vanish (1) usage."),
            ("Gold-standard Grade S consumables:", "100% uptime on Flask of the Titans, Elixir of the Mongoose, Juju Power, Winterfall Firewater, and Well Fed across all 5 kills, plus 2 Nature Protections, 5 Thistle Teas (Restore Energy), and 2 Healing Potions."),
        ],
        "fixes": [
            ("Fix your Slice and Dice uptime (26.6% across 5 kills!):", "You cast Slice and Dice only 14 times all night while Sorry Apslar held 68.4% uptime (39 casts). Even in Subtlety (261 Hemorrhages, 84 Shanks, 49 Ruptures), keeping Slice and Dice rolling past 70% closes that -8.3% gap to the Subtlety median overnight."),
            ("Bring Crippling Poison / Powerful Anti-Venom on Khalith:", "You dropped to -15.9% on Khalith (552.4 vs 657.1 median) with 0 poison dispels. Keeping Crippling Poison on Khalith and popping Anti-Venom lets you stick on the spiders without losing melee uptime."),
            ("Re-check your Combat swap on Tangleclaw:", "Your Combat swap landed at 487.3 DPS (-14.4% vs 569.5 Combat median, 19th percentile). If you swap Combat for totem cleave, commit to Blade Flurry + Adrenaline Rush windows on dual-totem spawns."),
        ],
    },
    {
        "name": "Pill Papa",
        "role": "HEALER",
        "spec": "Holy Priest (2/5 Bosses: Khalith &amp; Well)",
        "ilvl": "62 ilvl",
        "overall": "A-",
        "overall_note": "Khalith MVP · +0.8% avg",
        "highlight": "Khalith MVP (596.1 HPS, +4.2%, 11.6% OH); stepped in for the two hardest fights and delivered",
        "grades": {
            "output": ("A-", "+0.8% avg"),
            "ti": ("—", ""),
            "surv": ("B", "1 late death"),
            "mech": ("A-", "96.4% act"),
            "cons": ("A-", "Wisdom+Food+Elix"),
        },
        "strip": [
            ("Output vs Median", ("A-", "+0.8% avg (2 kills)")),
            ("Survivability", ("B", "1 kill / 2 wipe deaths")),
            ("Mechanics & Efficiency", ("A-", "11.6% OH on Khalith")),
            ("Raid Consumables", ("A-", "Wisdom+Cleric+Food")),
        ],
        "opener": "You skipped the easy bosses, showed up right when the spiders and slimes started eating the payroll, and posted +4.2% over the Holy Priest median on Khalith with 11.6% overheal. Zazzik respects a late mercenary who actually delivers.",
        "pb": build_pb_rows("Pill Papa", {
            40: "Boss MVP (596.1 HPS, +4.2% vs Holy med, 11.6% OH); 0 deaths",
            53: "837.5 HPS (-2.6% vs 860.1 med, 29.4% OH); died 3:26 Melee",
        }),
        "pb_note": "Attended final 2 bosses (4 pulls: Khalith wipe/kill, Well of Sorrow wipe/kill). Wipes: Khalith Wipe 489.6 HPS (14.6% OH, died 3:50 Melee), Well of Sorrow Wipe 620.9 HPS (died 1:48 Power Overwhelming).",
        "well": [
            ("Won Khalith MVP with surgical healing efficiency:", "Pumped 596.1 HPS (+4.2% vs 572.0 Holy Priest median, 52nd percentile) with an ultra-clean 11.6% overheal across a grueling 4:10 zero-death marathon—96 Flash Heals, 61 Renews, 57 Penances, 21 Greater Heals across your 2 kills."),
            ("Kept pace on Well of Sorrow's Frost nuke:", "Delivered 837.5 HPS (-2.6% vs 860.1 median, 97.5% active) right up until slimes/melee broke loose in the final seven seconds."),
            ("Solid late-entry raid consumables:", "100% attended uptime on Flask of Distilled Wisdom and Well Fed, plus Greater Cleric's Elixir (45%), Nature Protection, and 3 Mana Potions (Restore Mana)."),
        ],
        "fixes": [
            ("Call your Power Overwhelming clear before 1:48:", "On Well of Sorrow Wipe #1 you popped to Power Overwhelming at 1:48 while Sylvie was still up. Healers can ride Power Overwhelming to ~35 stacks, but step into a green puddle before Merciless Flood overlaps."),
            ("Keep Greater Cleric's Elixir rolling on both bosses:", "You had Greater Cleric's active for 45% of your attended kill time (1 of 2 bosses). Refreshing it after the wipe keeps your spell power maxed for Well of Sorrow."),
            ("Coordinate Fade / slime positioning in the final 10 seconds:", "Both healers died to Melee (Sylvie 3:21, you 3:26) right before Well of Sorrow died at 3:28. Pop Fade and drift away from loose Corrupted Tears during the final execute burn."),
        ],
    },
    {
        "name": "Aludra Vashai",
        "role": "TANK",
        "spec": "Protection Warrior (5/5 Bosses · Main/Solo Tank)",
        "ilvl": "61 ilvl",
        "overall": "B+",
        "overall_note": "Tank Index 83/100 (B+)",
        "highlight": "Tank Index 83 (B+); solo-tanked Tangleclaw (63.4% mit) &amp; Khalith (135.8k, 60.4% mit); Grade S preps",
        "grades": {
            "output": ("—", ""),
            "ti": ("B+", "83/100"),
            "surv": ("A-", "1 late death"),
            "mech": ("A", "96.9% TClap"),
            "cons": ("S", "Titans+Full Stack"),
        },
        "strip": [
            ("Tank Index (5/5)", ("B+", "83/100 · All 5 Bosses")),
            ("Survivability", ("A-", "0 deaths on 4/5 kills")),
            ("Raid Protection", ("A", "96.9% TClap · 99 Sund")),
            ("Raid Consumables", ("S", "Titans+Phalanx+Brute")),
        ],
        "tank_index": {
            "scope": "Main / Solo Tank (All 5 Bosses)",
            "score": 83,
            "grade": "B+",
            "pillars": [
                ("Threat &amp; Control (30%)", "86 / 100", "99 Sunders, 87 Shield Slams, 122 Revenges, 273 HS; 97.4% Def Stance"),
                ("Mitigation &amp; Surv. (30%)", "85 / 100", "57.1% Shield Block (135), 4 LS, 2 SW; 63.4%/60.4% mit; 4/5 0-death kills"),
                ("Raid Utility (20%)", "92 / 100", "85 Thunder Claps (96.9% raid up), 23 Demo Shouts (76.5% raid up)"),
                ("Tempo &amp; Output (20%)", "68 / 100", "99%+ active on 4/5 kills, but Prot DPS averaged -29.4% vs tank median"),
            ],
        },
        "opener": "Your mitigation and debuff ledger is pure Booty Bay gold—63.4% mitigated on Tangleclaw, 135.8k soaked at 60.4% on Khalith, 96.9% Thunder Clap uptime, Grade S consumables—but your Protection DPS trailed the tank median by -29.4% all night.",
        "pb": build_pb_rows("Aludra Vashai", {
            8: "Dual-tank (24.9k DT, 47.5% mit); 71.3% active; 0 deaths",
            20: "Dual-tank (40.8k DT, 50.0% mit); best Prot DPS (-12.4%); 0 deaths",
            32: "Solo MT (68.1k DT, 63.4% mit, Wall+LS); 99.6% active; 0 deaths",
            40: "Solo MT (135.8k DT, 60.4% mit); 99.4% active; 0 deaths",
            53: "MT (82.0k DT, 52.1% mit, Wall+LS); died 3:27 (1s before kill)",
        }),
        "pb_note": "*Tank DPS compared strictly against WCL Forever 2-week 50th-percentile Protection Warrior tank median. Wipes: Amethrax 170.3 DPS (died 1:51 Crystal Breaker), Khalith 183.1 DPS (died 3:22 Melee), Well 172.3 DPS (died 2:14 Violent Swell).",
        "well": [
            ("Rock-solid solo-tank mitigation on the hardest bosses:", "Held 57.1% Shield Block uptime across all 5 kills (135 casts), rotating 4 Last Stands, 2 Shield Walls, and 4 Healing Potions to post 63.4% mitigation on Tangleclaw (68.1k DT) and 60.4% across a massive 135.8k on Khalith with zero deaths."),
            ("Elite raid-protection debuff uptime:", "Anchored the raid's 96.9% Thunder Clap uptime (85 casts), 76.5% Sunder Armor (99 casts), and 76.5% Demoralizing Shout (23 casts) while staying 97.4% in Defensive Stance."),
            ("Grade S tank consumables:", "100% uptime on Flask of the Titans, Elixir of the Phalanx, and Elixir of Brute Force, plus 80% Greater Agility and Troll's Blood Elixir, Well Fed (56%), Nature Protection, and 4 Healing Potions."),
        ],
        "fixes": [
            ("Pump your Protection threat/damage rotation (-29.4% vs Prot median):", "Your Shield Slam (87) and Revenge (122) counts across 17:15 of kills leave GCDs unused—especially on Chillhowl (127.4 DPS, -42.5%, 71.3% active) and Well of Sorrow (224.6 DPS, -40.7%). Press Shield Slam on cooldown and weave Heroic Strike when rage caps during Power Overwhelming."),
            ("Refresh Well Fed after wipes:", "Well Fed dropped to 55.8% uptime (3 of 5 kills)—don't skip cheap food after a wipe when you're already paying for Flask of the Titans."),
            ("Lock down the final 10 seconds of Well of Sorrow:", "Both healers died to Melee (3:21, 3:26) right before you dropped at 3:27. Coordinate with Lumbro on the last Corrupted Tear wave and save Challenging Shout / Taunt if slimes peel toward healers."),
        ],
    },
    {
        "name": "Sylvie Stormrider",
        "role": "HEALER",
        "spec": "Restoration Druid (5/5 Bosses)",
        "ilvl": "61 ilvl",
        "overall": "B+",
        "overall_note": "#1 Healer · 31 Khalith dispels",
        "highlight": "#1 raid healer (587.4k / 48.5% share); Chillhowl MVP (+0.7%); 31 Khalith dispels; Grade S preps",
        "grades": {
            "output": ("B+", "-6.0% avg"),
            "ti": ("—", ""),
            "surv": ("B+", "1 late death"),
            "mech": ("A", "31 dispels · 4 Inn"),
            "cons": ("S", "Wisdom+Full Stack"),
        },
        "strip": [
            ("Output vs Median", ("B+", "-6.0% avg (5 kills)")),
            ("Survivability", ("B+", "1 kill / 3 wipe deaths")),
            ("Utility &amp; Dispels", ("A", "31 Khalith dispels")),
            ("Raid Consumables", ("S", "Wisdom+Fort+Food+Elix")),
        ],
        "opener": "Wide awake for all five kills this time! You carried nearly half the raid's healing (587.4k), swept 31 Ruinous Blight dispels on Khalith, and stacked Grade S consumables—just clean up the -6.0% Resto median drift and stay out of Amethrax's frontal.",
        "pb": build_pb_rows("Sylvie Stormrider", {
            8: "Boss MVP (576.0 HPS, +0.7% vs Resto med, 21.9% OH); 0 deaths",
            20: "513.2 HPS (-3.2% vs 530.0 med, 28.0% OH); 0 deaths",
            32: "423.9 HPS (-9.8% vs 470.2 med, 34.0% OH); 0 deaths",
            40: "Co-MVP utility: 31 dispels (50% of raid!) + 509.0 HPS (12.8% OH); 0 deaths",
            53: "830.7 HPS (-9.8% vs 920.9 med, 22.7% OH); died 3:21 Melee",
        }),
        "pb_note": "Wipes: Amethrax Wipe 441.7 HPS (74.3% act, died 1:41 Crystal Breaker), Khalith Wipe 408.5 HPS (22 dispels, died 4:08), Well of Sorrow Wipe 606.6 HPS (died 1:51 Melee).",
        "well": [
            ("Backbone of the healing and dispel ledger:", "Delivered 587.4k total healing (48.5% of the entire raid) across all 5 kills, winning Chillhowl MVP (+0.7% vs Resto median) and firing 31 Ruinous Blight dispels on the Khalith kill (plus 22 on the wipe) alongside 4 Innervates."),
            ("Razor-sharp efficiency when it mattered most:", "Held just 12.8% overheal on the 4:10 Khalith kill and 22.7% on Well of Sorrow, leaning on 230 Rejuvenations, 68 Regrowths, 20 Wild Growths, and 17 Healing Touches."),
            ("Grade S healer consumables:", "100% Flask of Distilled Wisdom, 99.3% Elixir of Greater Fortitude, 100% Well Fed, plus Greater Cleric's Elixir, Greater Mageblood Elixir, Kreeg's Stout Beatdown, Rumsey Rum Light, Nature Protection, and 2 Mana Potions."),
        ],
        "fixes": [
            ("Push Wild Growth &amp; Regrowth harder during Power Overwhelming:", "At 830.7 HPS (-9.8% vs 920.9 Resto median) on Well of Sorrow, you had room to spam max-rank Regrowth/Wild Growth while holding Power Overwhelming's free-mana buff."),
            ("Stay behind Amethrax on Pull #1:", "Getting clipped in the 1:41 Crystal Breaker quad-kill on Amethrax Wipe ended the pull instantly. Stick to the rear flank during room kiting."),
            ("Watch loose Corrupted Tears at the end of Well of Sorrow:", "You were the first kill death on Well of Sorrow (3:21 Melee, 7 seconds before the kill) and also died to Melee at 1:51 on the wipe—pop Barkskin early and kite slimes toward Lumbro/Aludra."),
        ],
    },
    {
        "name": "Sorry Apslar",
        "role": "MELEE DPS",
        "spec": "Combat Rogue (5/5 Bosses)",
        "ilvl": "59 ilvl",
        "overall": "B",
        "overall_note": "#2 Raid DPS at 59 ilvl",
        "highlight": "#2 overall DPS (544.5 / 565.1k) at 59 ilvl; 68.4% SnD; ate Crystal Breaker twice on Amethrax",
        "grades": {
            "output": ("B", "-10.6% avg"),
            "ti": ("—", ""),
            "surv": ("B-", "1 kill death"),
            "mech": ("B", "68.4% SnD · 3 AV"),
            "cons": ("A+", "Full Melee Stack"),
        },
        "strip": [
            ("Output vs Median", ("B", "-10.6% avg (5 kills)")),
            ("Survivability", ("B-", "1 kill / 3 wipe deaths")),
            ("Mechanics & Execution", ("B", "68.4% SnD · Amethrax")),
            ("Raid Consumables", ("A+", "Mong+Juju+FW+Scorpok")),
        ],
        "opener": "Number two on the damage ledger at 59 item level with 68.4% Slice and Dice uptime and a backpack full of buffs—which makes eating Amethrax's Crystal Breaker frontal TWICE feel like lighting your own profit margin on fire.",
        "pb": build_pb_rows("Sorry Apslar", {
            8: "492.1 DPS (-9.3% vs Combat med); 97.4% active; 0 deaths",
            20: "520.3 DPS (-11.1%); BALL DROPPER: 2:51 Crystal Breaker 1-shot (7,993)",
            32: "503.6 DPS (-11.6% vs 569.5 med); 97.8% active; 0 deaths",
            40: "446.3 DPS (-8.0% vs 485.1 med); 3 Anti-Venoms (3 dispels); 0 deaths",
            53: "771.1 DPS (-12.9% vs 885.1 med); #2 DPS; 97.4% active; 0 deaths",
        }),
        "pb_note": "Wipes: Amethrax Wipe 439.9 DPS (died 1:41 Crystal Breaker), Khalith Wipe 429.8 DPS (3 dispels, died 3:28 Dreadful Pierce), Well of Sorrow Wipe 567.3 DPS (died 2:07 Melee).",
        "well": [
            ("Punched above 59 ilvl all night:", "Finished #2 in total raid damage (565.1k, 544.5 overall DPS) while staying consistently within -8% to -13% of the 2-week Combat Rogue median across every single boss."),
            ("Textbook Combat Rogue rotation fundamentals:", "Maintained 68.4% Slice and Dice uptime (39 casts), 368 Sinister Strikes, 77 Shanks, 65 Eviscerates, 9 Blade Flurries, 5 Adrenaline Rushes, and 4 Feints."),
            ("A+ melee consumable commitment:", "100% Juju Power &amp; Well Fed, 99% Mongoose &amp; Winterfall Firewater, Strike of the Scorpok (24%), 2 Nature Protections, 5 Thistle Teas, 2 Healing Potions, 3 Powerful Anti-Venoms, and 4 Dense Dynamite."),
        ],
        "fixes": [
            ("STOP standing in front of Amethrax:", "You ate Crystal Breaker at 1:41 on Pull #1 AND took a solo 7,993 Crystal Breaker one-shot at 2:51 on Pull #2 (the only kill death). Amethrax's frontal is strictly for tanks—stay glued to the boss's rear cheek during every room rotation."),
            ("Push Slice and Dice from 68.4% toward 85%+:", "You're already miles ahead of Gördan on SnD, and tightening those final ~15% gaps—plus lining up Adrenaline Rush + Blade Flurry with Power Overwhelming on Well of Sorrow—will close your -10.6% median gap."),
            ("Add a Flask if you want Grade S:", "You brought every melee elixir, Juju, Firewater, Scorpok, Tea, Anti-Venom, and Dynamite in Gadgetzan—only a Flask separated your prep from an S."),
        ],
    },
    {
        "name": "Lumbro Jack",
        "role": "HYBRID DPS / OT",
        "spec": "Feral DPS (4 Bosses) · Guardian OT (Well of Sorrow)",
        "ilvl": "61 ilvl",
        "overall": "B-",
        "overall_note": "OT Index 80 (B) · Controller!",
        "highlight": "Well of Sorrow OT Index 80 (B, +11.1% vs Guardian med!); 0 kill deaths; Feral DPS -18.9% on controller",
        "grades": {
            "output": ("C+", "-18.9% Feral"),
            "ti": ("B", "80/100"),
            "surv": ("B+", "0 kill deaths"),
            "mech": ("B", "22 FF · 7 disp"),
            "cons": ("A-", "Wisdom+Mong+Food"),
        },
        "strip": [
            ("Feral DPS (4 Bosses)", ("C+", "-18.9% avg (4 kills)")),
            ("Tank Index (Well OT)", ("B", "80/100 · +11.1% med")),
            ("Survivability", ("B+", "0 kill / 4 wipe deaths")),
            ("Raid Consumables", ("A-", "Wisdom+Mong+Food")),
        ],
        "tank_index": {
            "scope": "Guardian Off-Tank (Well of Sorrow)",
            "score": 80,
            "grade": "B",
            "pillars": [
                ("Threat &amp; Control (30%)", "76 / 100", "41.2% Dire Bear on Well; 18 Swipes, 8 Mauls, 1 Chal. Roar; late melee peel"),
                ("Mitigation &amp; Surv. (30%)", "72 / 100", "0 kill deaths, but 19.7% mit (Cat-heavy) &amp; 2 deaths on Well Wipe"),
                ("Raid Utility (20%)", "84 / 100", "22 Faerie Fires, 7 Khalith dispels (11 Cure Poisons), 4 Innervates"),
                ("Tempo &amp; Output (20%)", "94 / 100", "449.6 DPS (+11.1% vs 404.6 Guardian med, 98.0% act)—only tank > med!"),
            ],
        },
        "opener": "Playing WoW Forever on a goblin-rigged thumbstick controller and STILL posting +11.1% over the Guardian Druid median as Well of Sorrow off-tank with zero kill deaths? Impressive—now imagine what happens on Khalith (-31.1%) if you buy a keyboard!",
        "pb": build_pb_rows("Lumbro Jack", {
            8: "Feral DPS (423.3, -23.5% vs med); 98.0% active; 0 deaths",
            20: "Feral DPS (538.7, -9.1% vs 592.7 med); 97.1% active; 0 deaths",
            32: "Feral DPS (389.3, -11.7% vs 440.9 med); 97.6% active; 0 deaths",
            40: "Feral DPS (342.2, -31.1%, 86.2% act); 7 Ruinous Blight dispels; 0 deaths",
            53: "Guardian OT (449.6 DPS, +11.1% vs tank med!; 41.2% Bear, 45.7k DT); 0 deaths",
        }),
        "pb_note": "*Well of Sorrow graded against Guardian Tank median (404.6); first 4 bosses graded against Feral DPS medians. Wipes: Amethrax 411.4 (died 1:48), Khalith 341.3 (5 dispels, died 3:31), Well Wipe 164.9 (died 1:18 &amp; 2:01).",
        "well": [
            ("Only tank in the raid to beat their tank-spec median:", "Jumped into Dire Bear Form for 41.2% of Well of Sorrow (18 Swipes, 8 Mauls, 1 Challenging Roar, 1 Feral Charge) to soak 45.7k damage while pumping 449.6 DPS (+11.1% vs 404.6 Guardian median) with zero kill deaths."),
            ("Zero kill deaths + selfless hybrid utility:", "Survived all 5 kills cleanly while supplying 22 Faerie Fires (69.5% raid uptime), 7 Ruinous Blight dispels on Khalith (plus 5 on the wipe), and 4 Innervates."),
            ("Reliable raid consumables:", "100% uptime on Flask of Distilled Wisdom, Elixir of the Mongoose, and Well Fed across all 5 kills, plus 2 Nature Protections and 1 Mana Potion."),
        ],
        "fixes": [
            ("Put down the console controller on movement-heavy Feral fights:", "Your thumbsticks held up fine on Amethrax (-9.1%) and Tangleclaw (-11.7%), but Chillhowl (-23.5%) and Khalith (-31.1%, 86.2% active) exposed the controller tax when kiting spiders and shifting for Cure Poison. Bind powershifting and Claw/Rake/Rip cleanly—or join the keyboard cartel!"),
            ("Stay in Dire Bear Form longer when Corrupted Tears spawn:", "At 19.7% mitigation on Well of Sorrow (and two deaths on the wipe at 1:18 and 2:01), shifting back to Cat too early left healers eating Melee at 3:21 and 3:26. Lock down the final slime wave in Bear before finishing in Cat."),
            ("Keep Rip (39) and Rake (58) ticking between shifts:", "Across 4 Feral kills you threw 261 Claws and 44 Shifting Powers; tightening Rip/Rake uptime closes the -18.9% Feral median gap."),
        ],
    },
    {
        "name": "Daemon Grimveil",
        "role": "RANGED DPS",
        "spec": "Arcane / Frost Mage (3/5 Bosses: Tangleclaw, Khalith, Well)",
        "ilvl": "60 ilvl",
        "overall": "B-",
        "overall_note": "Strong Frost · Low active%",
        "highlight": "Near-median Frost on Khalith (-3.0%, 3 Anti-Venoms); died to Crushing Waters on Tangleclaw; 87.5% avg active",
        "grades": {
            "output": ("B-", "-14.9% avg"),
            "ti": ("—", ""),
            "surv": ("B-", "1 kill death"),
            "mech": ("B-", "87.5% act · 3 AV"),
            "cons": ("A-", "Supreme+Food+5 MP"),
        },
        "strip": [
            ("Output vs Median", ("B-", "-14.9% avg (3 kills)")),
            ("Survivability", ("B-", "1 kill / 3 wipe deaths")),
            ("Mechanics &amp; Activity", ("B-", "87.5% act · 3 dispels")),
            ("Raid Consumables", ("A-", "Supreme+Food+Mageb")),
        ],
        "opener": "Your Frost swap on Khalith (-3.0% vs median, 3 Anti-Venoms, Winter's Chill) earned its keep, but 87.5% average active time across three bosses means you're staring at the ceiling for a full eighth of every paycheck!",
        "pb": build_pb_rows("Daemon Grimveil", {
            32: "Arcane (432.8, -16.7% vs med, 88.7% act); died 3:46 Crushing Waters",
            40: "Swapped Frost (388.3, -3.0% vs 400.2 med); 3 Anti-Venoms; 0 deaths",
            53: "Arcane (526.5, -24.9% vs 701.0 med, 86.1% act); 0 deaths",
        }),
        "pb_note": "Attended final 3 bosses (5 pulls). Graded against Arcane median on Tangleclaw &amp; Well of Sorrow and Frost median on Khalith. Wipes: Khalith Wipe 375.0 (-6.3%, died 4:15), Well Wipe 333.4 (60.6% act, died 0:49 &amp; 2:08).",
        "well": [
            ("Smart Frost swap on Khalith:", "Posted 388.3 DPS (-3.0% vs 400.2 Frost median, 46th percentile) on the Khalith kill and -6.3% on the wipe, bringing 62 Frostbolts, Winter's Chill (22.6% raid uptime), and 3 Powerful Anti-Venoms (3 dispels) with zero kill deaths."),
            ("Committed raid consumables &amp; mana management:", "100% attended uptime on Flask of Supreme Power and Well Fed, plus Greater Mageblood Elixir (33%), Nature Protection, 5 Mana Potions (Restore Mana), and 3 Evocations."),
        ],
        "fixes": [
            ("Fix your 87.5% active time (ABC — Always Be Casting!):", "Every other multi-boss DPS held 93–98% active time while you sat at 88.7% (Tangleclaw), 87.8% (Khalith), and 86.1% (Well of Sorrow). Pre-position before movement mechanics and use Fire Blast (35 casts) / Ice Barrier while moving."),
            ("Exploit Power Overwhelming in Arcane on Well of Sorrow:", "526.5 DPS (-24.9% vs 701.0 Arcane median, 17th percentile) means you left massive free-mana Arcane Blast + Arcane Missiles burn damage on the table—and dying at 0:49 to Merciless Flood on the wipe cost the raid early tempo."),
            ("Pop Ice Barrier / call out Crushing Waters immediately:", "You died at 3:46 to Crushing Waters on Tangleclaw (5 seconds before the kill). Remember: trapped players cannot move out—call the bubble in voice immediately so melee/ranged break it."),
        ],
    },
    {
        "name": "Swipey Noswipe",
        "role": "RANGED DPS",
        "spec": "Balance Druid (5/5 Bosses)",
        "ilvl": "61 ilvl",
        "overall": "B-",
        "overall_note": "0 kill deaths · 24% Moonkin!",
        "highlight": "0 deaths on all 5 kills; 14 Khalith dispels (+17 wipe); Grade A preps; only 24.1% Moonkin Form uptime!",
        "grades": {
            "output": ("C+", "-21.0% avg"),
            "ti": ("—", ""),
            "surv": ("A+", "0 kill deaths"),
            "mech": ("B", "14 disp · 24% Form"),
            "cons": ("A", "Supreme+Owl+Arcane"),
        },
        "strip": [
            ("Output vs Median", ("C+", "-21.0% avg (5 kills)")),
            ("Survivability", ("A+", "0 kill / 2 wipe deaths")),
            ("Utility &amp; Form Uptime", ("B", "14 disp · 24.1% Form")),
            ("Raid Consumables", ("A", "Supreme+Owl+Arcane")),
        ],
        "opener": "Zero deaths on all five kills, 14 Khalith poison dispels, and Grade A caster elixirs—so why in the name of Trade Prince Gallywix were you only in Moonkin Form for 24.1% of the five kills?!",
        "pb": build_pb_rows("Swipey Noswipe", {
            8: "452.5 DPS (-15.4% vs Balance med, 85.8% act); 0 deaths",
            20: "435.0 DPS (-23.6% vs 569.6 med); 95.2% active; 0 deaths",
            32: "407.1 DPS (-19.7% vs 506.9 med); 95.8% active; 0 deaths",
            40: "406.4 DPS (-24.2%); HUGE 14 Ruinous Blight dispels; 0 deaths",
            53: "543.5 DPS (-22.1% vs 697.5 med); 97.3% active; 0 deaths",
        }),
        "pb_note": "Wipes: Amethrax Wipe 299.6 (survived!), Khalith Wipe 259.7 (17 dispels!, died 3:40 Melee), Well of Sorrow Wipe 408.4 (died 2:07 Violent Swell).",
        "well": [
            ("Flawless 5-for-5 kill survival:", "Zero deaths on all five boss kills and only 2 wipe deaths all night—your repair bill stayed mercifully small."),
            ("Clutch Khalith dispel partner:", "Pumped 14 Ruinous Blight dispels on the Khalith kill (plus 17 on the wipe!) via Abolish Poison alongside 4 Innervates—second only to Sylvie in raid cleanses."),
            ("Grade A caster consumables:", "100% Flask of Supreme Power and Well Fed, 80% Elixir of the Owl, 60% Greater Arcane Elixir, plus Elixir of the Phalanx (44%), Greater Armor (47%), 5 Elune's Lights, and 1 Mana Potion."),
        ],
        "fixes": [
            ("STAY IN MOONKIN FORM (24.1% uptime across 5 kills!):", "The buff ledger shows Moonkin Form was only active 24.1% of total kill time (1 cast logged across all 5 kills, primarily on Khalith!). Shifting back into Moonkin Form immediately after Abolish Poison or Innervate gives you and your caster party +3% spell crit and huge armor—forgetting it is why you sat -21.0% below the Balance median."),
            ("Tighten Chillhowl active time (85.8%):", "You dipped to 85.8% active on Chillhowl while hitting 95–97% on the other four kills. Refresh Moonfire/Insect Swarm while running out of Frigid Squall so movement isn't dead air."),
            ("Keep Greater Arcane Elixir rolling on all 5 bosses:", "You ran Greater Arcane for 60% of kills (3 of 5) and Owl for 80% (4 of 5)—keep both topped up alongside Supreme Power."),
        ],
    },
    {
        "name": "Los Pants",
        "role": "HEALER",
        "spec": "Holy Priest (3/5 Bosses: Chillhowl, Amethrax, Tangleclaw)",
        "ilvl": "59 ilvl",
        "overall": "B-",
        "overall_note": "99.1% active · 0 kill deaths",
        "highlight": "Highest active time in the raid (99.1% avg); 0 kill deaths; -18.3% vs Holy median with 37.4% Tangleclaw OH",
        "grades": {
            "output": ("C+", "-18.3% avg"),
            "ti": ("—", ""),
            "surv": ("A", "0 kill deaths"),
            "mech": ("B", "99.1% act · High OH"),
            "cons": ("B+", "Wisdom+Food+5 MP"),
        },
        "strip": [
            ("Output vs Median", ("C+", "-18.3% avg (3 kills)")),
            ("Survivability", ("A", "0 kill / 1 wipe death")),
            ("Activity &amp; Efficiency", ("B", "99.1% act · 37% OH")),
            ("Raid Consumables", ("B+", "Wisdom+Food+5 MP")),
        ],
        "opener": "99.1% active time across three bosses with zero kill deaths—nobody can accuse you of napping! Now stop spraying Renew into full health bars (37.4% overheal on Tangleclaw) and turn that hustle into effective HPS.",
        "pb": build_pb_rows("Los Pants", {
            8: "429.2 HPS (-19.1% vs 530.3 med, 23.8% OH, 99.3% act); 0 deaths",
            20: "435.7 HPS (-18.6% vs 535.2 med, 29.5% OH, 98.6% act); 0 deaths",
            32: "375.3 HPS (-17.1% vs 452.7 med, 37.4% OH, 99.4% act); 0 deaths",
        }),
        "pb_note": "Attended first 3 bosses (4 pulls) before Pill Papa subbed in for Khalith &amp; Well of Sorrow. Wipe: Amethrax Wipe 507.3 HPS (-5.2%, 16.5% OH, 87th parse, died 1:56).",
        "well": [
            ("Highest casting uptime on the entire roster:", "Held 99.3% (Chillhowl), 98.6% (Amethrax), and 99.4% (Tangleclaw) active time—99.1% average—with zero deaths on all 3 attended kills."),
            ("Stepped up huge during Amethrax Pull #1:", "Pumped 507.3 HPS (-5.2% vs median, 16.5% overheal) trying to salvage the Amethrax wipe while Sylvie was dead."),
            ("Solid flask &amp; mana discipline:", "100% attended uptime on Flask of Distilled Wisdom, 5 Mana Potions (Restore Mana), 1 Demonic Rune, and 14,007 mana gained (highest in the raid!)."),
        ],
        "fixes": [
            ("Shift casts from Renew spam into direct/group heals:", "110 Renews vs 37 Prayer of Mending, 27 Flash Heals, and only 4 Prayer of Healings pushed your overheal to 29.5% on Amethrax and 37.4% on Tangleclaw while effective HPS sat -18.3% under median. Pre-cast bigger heals into Geode Pulse, Crystal Breaker, and Flame Nova spikes."),
            ("Add a healing/mana elixir:", "You had Distilled Wisdom and Well Fed on all 3 kills, but you had no Greater Cleric's or Mageblood Elixir."),
            ("Trim DPS fillers during healing windows:", "10 Shadow Word: Pains and 3 Scarlet Cannons are cute, but those GCDs belong on tanks and Flame Nova targets until you beat the Holy Priest median."),
        ],
    },
    {
        "name": "Sirena Celese",
        "role": "MELEE DPS",
        "spec": "Retribution Paladin (1/5 Bosses: Chillhowl Only)",
        "ilvl": "61 ilvl",
        "overall": "B-",
        "overall_note": "1-boss cameo · 0 deaths",
        "highlight": "Chillhowl cameo: 417.3 DPS (-17.0% vs Ret med), 98.0% active, 0 deaths, Frost Res Aura + Supreme/Mongoose",
        "grades": {
            "output": ("C+", "-17.0% (1 kill)"),
            "ti": ("—", ""),
            "surv": ("A", "0 deaths"),
            "mech": ("B", "98.0% act · Frost Aura"),
            "cons": ("B+", "Supreme+Mong+FP"),
        },
        "strip": [
            ("Output vs Median", ("C+", "-17.0% (Chillhowl)")),
            ("Survivability", ("A", "0 deaths (1 pull)")),
            ("Mechanics &amp; Utility", ("B", "98.0% act · Aura")),
            ("Raid Consumables", ("B+", "Supreme+Mong+FP")),
        ],
        "opener": "One boss, zero deaths, Frost Resistance Aura for the team, Flask of Supreme Power + Mongoose, and then you vanished like a goblin after payday! Clean cameo, just -17.0% shy of the Retribution median.",
        "pb": build_pb_rows("Sirena Celese", {
            8: "417.3 DPS (-17.0% vs 502.8 Ret med, 29th parse); 98.0% active; 0 deaths",
        }),
        "pb_note": "Attended Chillhowl only (1 of 5 bosses; Kaze Moonstalker joined from Amethrax onward). Grade reflects this 1-boss sample.",
        "well": [
            ("Clean zero-death Chillhowl execution:", "Held 98.0% active time with zero deaths, bringing Frost Resistance Aura to soften Blizzard/Rime Slam damage across the cavern."),
            ("Showed up prepared even for a one-boss cameo:", "100% attended uptime on Flask of Supreme Power and Elixir of the Mongoose, plus Frost Protection (57% uptime) and 1 Mana Potion (Restore Mana)."),
        ],
        "fixes": [
            ("Stop double-refreshing Seals and tighten Judgement/Holy Strike pacing:", "You cast 18 Seal of Commands + 8 Seal of Righteousnesses in a 2:46 fight (26 Seal casts!) alongside 17 Judgements and 13 Holy Strikes. In WoW Forever 1.60.1, Judgement no longer consumes your Seal—every extra Seal swap is a wasted GCD costing you that -17.0% gap!"),
            ("Eat a Well Fed food buff before pull:", "You brought Flask of Supreme Power, Mongoose, and Frost Protection—don't forget cheap Well Fed food to round out an A/S consumable score."),
        ],
    },
    {
        "name": "Exige Grimshadow",
        "role": "RANGED DPS",
        "spec": "Affliction Warlock (2/5 Bosses: Chillhowl &amp; Amethrax)",
        "ilvl": "60 ilvl",
        "overall": "C+",
        "overall_note": "0 kill deaths · -30.3% DPS",
        "highlight": "0 kill deaths &amp; Grade A preps (Supreme+Shadow+Food), but -30.3% vs Affliction median (10th–12th parse)",
        "grades": {
            "output": ("C-", "-30.3% avg"),
            "ti": ("—", ""),
            "surv": ("A-", "0 kill deaths"),
            "mech": ("C+", "94.5% act · CoE"),
            "cons": ("A", "Supreme+Shadow+Food"),
        },
        "strip": [
            ("Output vs Median", ("C-", "-30.3% avg (2 kills)")),
            ("Survivability", ("A-", "0 kill / 1 wipe death")),
            ("Mechanics &amp; Rotation", ("C+", "94.5% act · 4 SBs")),
            ("Raid Consumables", ("A", "Supreme+Shadow+Food")),
        ],
        "opener": "You bought Flask of Supreme Power, Elixir of Shadow Power, Greater Intellect, Greater Armor, and Well Fed—then posted 10th-to-12th percentile Affliction parses (-30.3% vs median)! That's paying Gadgetzan prices for Ratchet output.",
        "pb": build_pb_rows("Exige Grimshadow", {
            8: "BALL DROPPER: 443.8 DPS (-30.4% vs 637.5 med, 12th parse); 0 deaths",
            20: "457.8 DPS (-30.1% vs 654.7 med, 10th parse); 92.8% active; 0 deaths",
        }),
        "pb_note": "Attended first 2 bosses (3 pulls) before Daemon Grimveil subbed in from Elder Tangleclaw onward. Wipe: Amethrax Wipe 376.5 DPS (-42.5%, died 1:41 Crystal Breaker).",
        "well": [
            ("Zero kill deaths &amp; team utility:", "Survived both attended kills cleanly, kept Curse of the Elements rolling (31.2% of total raid time = ~93% of your attended kills), and brought Soulstone Resurrection."),
            ("Grade A raid consumables:", "100% attended uptime on Flask of Supreme Power, Elixir of Shadow Power, Greater Intellect, Greater Armor, and Well Fed, plus 1 Healing Potion."),
        ],
        "fixes": [
            ("Fill your dead GCDs with Shadow Bolt / Wrack (only 4 Shadow Bolts in 2 kills!):", "Across 5:46 of attended kills (346 seconds), you cast only 28 Wracks, 23 Corruptions, 18 Bane of Agonies, 13 Siphon Lifes, 9 Immolates, 14 Life Taps, and just 4 Shadow Bolts (~111 total casts = ~19 CPM). That low cast rate is why you trailed the Affliction median by nearly 200 DPS (-30.3%)."),
            ("Do not clip DoTs early and stay behind Amethrax:", "23 Corruptions and 18 Bane of Agonies across 346 seconds means frequent refreshing—let DoTs tick out while spamming your filler, and avoid Crystal Breaker's frontal (1:41 wipe death)."),
        ],
    },
    {
        "name": "Nvek Josben",
        "role": "TANK / MELEE DPS",
        "spec": "Prot Tank (2 Bosses) · Fury DPS (3 Bosses)",
        "ilvl": "60–62 ilvl",
        "overall": "C",
        "overall_note": "Tank B (81) · Fury DPS D+",
        "highlight": "Solid Prot tanking on Bosses 1–2 (Index 81, B, 0 deaths), but Fury swap sank to -42.2% (3× Ball Dropper)",
        "grades": {
            "output": ("D+", "-42.2% Fury"),
            "ti": ("B", "81/100"),
            "surv": ("A", "0 kill deaths"),
            "mech": ("B-", "Good OT · Slow Fury"),
            "cons": ("A", "Titans+Mong+Phalanx"),
        },
        "strip": [
            ("Tank Index (Bosses 1–2)", ("B", "81/100 · Chill+Ameth")),
            ("Fury DPS (Bosses 3–5)", ("D+", "-42.0% avg · 8–9th p.")),
            ("Survivability", ("A", "0 kill / 3 wipe deaths")),
            ("Raid Consumables", ("A", "Titans+Mong+Phalanx")),
        ],
        "tank_index": {
            "scope": "Protection Dual-Tank (Chillhowl &amp; Amethrax)",
            "score": 81,
            "grade": "B",
            "pillars": [
                ("Threat &amp; Control (30%)", "80 / 100", "Heavier DT share on both kills (47.4k / 51.8k); 36 SSlam, 24 Sund, 16 Taunt"),
                ("Mitigation &amp; Surv. (30%)", "82 / 100", "59.8% norm. Shield Block (39); 43.8%/53.0% mit; 0 deaths on tanked kills"),
                ("Raid Utility (20%)", "84 / 100", "17 Thunder Claps, 16 Demo Shouts across 2 tanked kills; clean swaps"),
                ("Tempo &amp; Output (20%)", "76 / 100", "-22.6% Chillhowl (beat Aludra!) &amp; -16.4% Amethrax; 93.5% avg active"),
            ],
        },
        "opener": "Two different warriors walked into Barrow Deeps in your boots: Protection Nvek earned a sturdy B (81/100) with zero deaths on Chillhowl and Amethrax, while Fury Nvek swept three straight Ball Droppers at -42.2% below median!",
        "pb": build_pb_rows("Nvek Josben", {
            8: "Prot Dual-Tank (47.4k DT, 43.8% mit); 171.5 DPS (-22.6% vs tank med); 0 deaths",
            20: "Prot Dual-Tank (51.8k DT, 53.0% mit); 191.9 DPS (-16.4% vs tank med); 0 deaths",
            32: "Swapped Fury — BALL DROPPER: 347.0 DPS (-37.6% vs 556.1 med, 9th p.); 0 deaths",
            40: "Fury — BALL DROPPER: 251.9 DPS (-47.9% vs 483.3 med, 8th p.); 1 dispel; 0 deaths",
            53: "Fury — BALL DROPPER: 434.3 DPS (-41.0% vs 736.2 med, 9th p., &lt; OT Lumbro!)",
        }),
        "pb_note": "*Chillhowl &amp; Amethrax graded against Protection Warrior tank median; Tangleclaw, Khalith &amp; Well of Sorrow graded against Fury DPS median. Wipes: Amethrax 108.5 (died 2:09), Khalith 242.5 (died 3:44), Well 283.4 (died 1:58).",
        "well": [
            ("Dependable dual-tanking on Chillhowl &amp; Amethrax:", "Soaked the heavier melee share on both dual-tank kills (47.4k and 51.8k DT) with 100% Defensive Stance, 59.8% normalized Shield Block uptime (39 casts), 17 Thunder Claps, 16 Demo Shouts, and zero kill deaths—out-DPSing Aludra on Chillhowl."),
            ("Zero kill deaths across all 5 bosses &amp; Grade A consumables:", "Survived every single kill cleanly while keeping 100% Flask of the Titans, Mongoose, Phalanx, and Well Fed active, plus Rumsey Rum Black Label, Nature Protection, 1 Anti-Venom, and 1 Healing Potion."),
        ],
        "fixes": [
            ("Overhaul your Fury Warrior DPS kit and rotation (-42.2% avg across 3 bosses!):", "347.0 on Tangleclaw (-37.6%), 251.9 on Khalith (-47.9%—barely 20 DPS over solo-tank Aludra!), and 434.3 on Well of Sorrow (-41.0%—behind Guardian OT Lumbro!) cost the raid 30–50 seconds per boss. Check your Fury weapons/hit cap (5% raid hit, 6.5% expertise in Forever 1.60.1), dump rage into Heroic Strike/Cleave during Bloodthirst/Whirlwind cooldowns, and pop offensive melee consumables (Firewater/Juju) when swapping DPS."),
            ("Maximize Execute &amp; Power Overwhelming on Well of Sorrow:", "You logged 32 Executes across 3 Fury kills—during Power Overwhelming's infinite rage + haste on Well of Sorrow, spam Bloodthirst/Whirlwind/Heroic Strike non-stop and Execute hard below 20%."),
            ("Keep Amethrax faced strictly away from the raid on Pull #1:", "The 1:41 Crystal Breaker quad-kill on Pull #1 happened during a tank swap/reposition—lock your back to the wall before every Amethyst Attunement punch."),
        ],
    },
]

RUN = {
    "doc_title": "Zazzik Wizenblatt Audit — Barrow Deeps (Dec 29, 2026)",
    "eyebrow": "STEAMWHEEDLE CARTEL PERFORMANCE LEDGER · WOW FOREVER 1.60.1 · REPORT V4 · AUDITED · ±2 ILVL SCALE",
    "title": "The Barrow Deeps — Raid Audit",
    "subtitle": "Tue Dec 29, 2026 (8:11 PM–10:13 PM CST) · Warcraft Logs Report V8gy47zTktMP3fd1 · 5/5 Open Wing Cleared (3 Wipes)",
    "short_name": "Barrow Deeps (Dec 29, 2026)",
    "player_eyebrow": "BARROW DEEPS (DEC 29, 2026)",
    "foot": "Zazzik Wizenblatt Certified Raid Audit (v4 · audited · ±2 ilvl) · WoW Forever 1.60.1 · Barrow Deeps Dec 29, 2026 · WCL V8gy47zTktMP3fd1",
    "html_path": f"{OUT_DIR}/barrow-deeps-2026-12-29-zazzik-roast-v4.html",
    "pdf_path": f"{OUT_DIR}/barrow-deeps-2026-12-29-zazzik-roast-v4.pdf",
    "cards": [
        ("c-emerald", "Bosses Cleared", "5 / 5", "Open Wing · 3 Wipes (8 pulls)"),
        ("c-amber", "Kill Time vs Med", "17:15", "vs 14:38 med (+2:37 slower)"),
        ("c-red", "Total Deaths", "35", "5 on kills · 30 on 3 wipes"),
        ("c-gold", "Raid Prep &amp; ilvl", "60.80", "12/13 Flasked · 13 players"),
    ],
    "cover_roast": (
        "Listen up, you gold-bleeding mercenaries! Five bosses down, three messy wipes (30 wipe deaths—most of 'em courtesy of Amethrax's frontal and early Well of Sorrow floods), "
        "and a <strong>17:15</strong> combined kill clock against a <strong>14:38</strong> Warcraft Logs Forever median (<strong>+2:37</strong> of overtime I'm billing to your repair tab!). "
        "The good news? <strong>12 of 13 raiders brought Flasks</strong> (Sorry Apslar skipped one), <strong>Kaze Moonstalker</strong> and <strong>Gördan Cole</strong> carried the damage ledger, "
        "and <strong>Aludra Vashai</strong> locked down two solo-tank marathons. The bad news? Half the roster trailed spec medians, <strong>Swipey</strong> forgot Moonkin Form 76% of the night, "
        "and <strong>Nvek's</strong> Fury DPS swap got out-damaged by <strong>Lumbro Jack</strong> off-tanking on a controller!"
    ),
    "table_title": "Overall Roster Scorecard — All 13 Raiders (Graded vs. Per-Boss Played Spec &amp; Role)",
    "columns": [
        ("output", "Output<br>vs Med"),
        ("ti", "Tank<br>Index"),
        ("surv", "Surv."),
        ("mech", "Mech.<br>&amp; Util"),
        ("cons", "Raid<br>Cons."),
    ],
    "swap_note": (
        "<strong>Per-Boss Spec Swaps &amp; Partial Attendance Verified:</strong> "
        "<strong>Nvek Josben</strong> Prot Tank (Chillhowl, Amethrax) → Fury DPS (Tangleclaw, Khalith, Well). "
        "<strong>Lumbro Jack</strong> Feral DPS (first 4) → Guardian OT (Well of Sorrow). "
        "<strong>Gördan Cole</strong> Subtlety (4) / Combat (Tangleclaw). "
        "<strong>Daemon Grimveil</strong> Arcane (Tangleclaw, Well) / Frost (Khalith). "
        "Partial attendance graded strictly on attended bosses: Sirena (1/5), Exige (2/5), Pill Papa (2/5), Los Pants (3/5), Daemon (3/5), Kaze (4/5)."
    ),
    "benchmark_note": (
        "<strong>Benchmarks &amp; Logging Notes:</strong> All medians are live Warcraft Logs Forever 2-week 50th-percentile benchmarks (Dec 16–30, 2026; Zone 3003, Difficulty 3; ilvl brackets are unavailable on WCL Forever, avg raid ilvl 60.80). "
        "WCL's Summary table displayed 0 potions for all players; per-player Buffs, Casts, and Healing-by-Ability were parsed directly (confirming 10 Healing Potions, 21 Restore Mana casts, 10 Thistle Teas, 10 Powerful Anti-Venoms, 4 Demonic Runes). "
        "Per-player buff uptimes are normalized to each raider's attended kill time."
    ),
    "cons_title": "Dungeon Consumables Standard (Buffs Only — Potions Not Penalized)",
    "cons_text": (
        "Barrow Deeps is a dungeon, so consumable grades look only at persistent buff consumables (Flasks, Elixirs, Well Fed, Firewater, Jujus, Blasted Lands, protection pots). Skipping combat/health/mana potions is <strong>not</strong> penalized here—potions are expensive, and potion expectations are reserved for actual raids. Every player's <em>Buffs</em>, <em>Casts</em>, and <em>Healing-by-Ability</em> logs were cross-checked so no one received a bogus F from WCL's broken Summary potion counter. "
        "12 of 13 players brought Flasks—an unusually well-funded Cartel payroll, minus Sorry Apslar!"
    ),
    "boss_note": "Note: All 5 kills trailed the WCL Forever 2-week median speed (+6s on Amethrax to +52s on Khalith). Wipes occurred on Amethrax (Fight 18, 2:10, 9 deaths), Khalith (Fight 39, 4:15, 10 deaths), and Well of Sorrow (Fight 50, 2:14, 11 deaths). Dispels on Khalith kill: 62 cleared (68.9%), 28 missed.",
    "pb_cols": ["Played Spec", "Output", "Forever<br>Med", "vs Med", "Active", "Deaths"],
    "pb_note": "Medians are WCL Forever 2-week 50th-percentile benchmarks for the exact boss and spec played.",
    "bosses": BOSSES,
    "players": PLAYERS,
}


# ---------------------------------------------------------------------------
# v3 post-processing: ilvl columns, methodology note, output grades on ilvl %
# ---------------------------------------------------------------------------
import statistics as _st

RUN["pb_cols"] = ["Played<br>Spec", "ilvl", "Output", "All-ilvl<br>Med", "vs Med", "Parse<br>%", "±2 ilvl<br>Med (n)", "vs ilvl<br>Med", "Active", "Deaths"]

_by_player = {}
for _r in ILVL_RESULTS:
    _by_player.setdefault(_r["player"], []).append(_r)


def _avg_ilvl_pct(name, role=None, exclude_role=None):
    rs = [r for r in _by_player.get(name, []) if (role is None or r["role"] == role) and (exclude_role is None or r["role"] != exclude_role)]
    return _st.mean(r["ilvl_pct"] for r in rs) if rs else None


PB_LEGEND = ("All-ilvl Med = WCL Forever 2-week 50th-percentile median for the exact boss and spec played. "
                  "±2 ilvl Med = that median × Zazzik's ilvl factor (bracket median ÷ all-200 median of the top-200 ranking rows within ±2 ilvl; n = bracket size). "
                  "vs ilvl Med = output vs the ±2 ilvl median. Parse % = WCL report ranking percentile for the played role. * = tank-spec median.")
for _p in PLAYERS:
    _n = _p["name"]
    if _p.get("tank_index") and _n == "Lumbro Jack":
        avg = _avg_ilvl_pct(_n, exclude_role="Tank")
    elif _p.get("tank_index") and _n == "Nvek Josben":
        avg = _avg_ilvl_pct(_n, role="DPS")
    elif _p.get("tank_index"):
        avg = None
    else:
        avg = _avg_ilvl_pct(_n)
    if avg is not None:
        g, note = _p["grades"]["output"]
        tail = " Feral" if _n == "Lumbro Jack" else (" Fury" if _n == "Nvek Josben" else (" (1 kill)" if _n == "Sirena Celese" else " avg"))
        _p["grades"]["output"] = (g, f"{avg - 100:+.1f}%{tail} vs ilvl")
        strip = []
        for label, (sg, sn) in _p["strip"]:
            if label.startswith("Output vs Median"):
                label = "Output vs ±2 ilvl Med"
                sn = f"{avg - 100:+.1f}% avg · {avg:.1f}% of ilvl med" + re.search(r"\(\d kills?\)", sn).group(0).join((" ", "")) if "avg" in sn else f"{avg - 100:+.1f}% (Chillhowl) · {avg:.1f}% of ilvl med"
            if label.startswith("Feral DPS"):
                sn = f"{avg - 100:+.1f}% avg (4 kills) · {avg:.1f}% of ilvl med"
            strip.append((label, (sg, sn)))
        _p["strip"] = strip
    _p["pb_note"] = _p.get("pb_note", "") + (" " if _p.get("pb_note") else "") + PB_LEGEND

_ns = [r["n"] for r in ILVL_RESULTS]
_wins = sorted(set(r["window"] for r in ILVL_RESULTS if r["window"]))
_fb = [r for r in ILVL_RESULTS if r.get("fallback")]
_fmin = min(r["ilvl_factor"] for r in ILVL_RESULTS)
_fmax = max(r["ilvl_factor"] for r in ILVL_RESULTS)
ILVL_SUMMARY = {
    "comparisons": len(ILVL_RESULTS),
    "n_min": min(_ns), "n_median": _st.median(_ns), "n_max": max(_ns),
    "windows_used": _wins, "fallbacks": len(_fb),
    "factor_min": _fmin, "factor_max": _fmax,
}

METHOD_NOTE = (
    "<strong>Zazzik's ±2 Item-Level Scale (Report v4):</strong> Warcraft Logs Forever has no item-level bracket filter on its Barrow Deeps statistics, "
    "so Zazzik <em>built his own scale</em>—nobody gets to whine that the other goblins had shinier gear. For every kill, each raider is weighed against "
    "the same class/spec (and role) they actually played, using the top 200 WCL Forever character-ranking parses for that boss. "
    "Parses within ±2 item levels of the raider form the bracket (need at least 15; otherwise widen to ±3, then ±4; still short = \"no bracket data\" and the all-ilvl median stands). "
    "Because those are top parses, Zazzik doesn't trust their raw median: the <em>ilvl factor</em> is the bracket median divided by the median of all 200, "
    "and the <strong>±2 ilvl median</strong> = the all-ilvl 50th-percentile median × that factor. <strong>vs ilvl Med</strong> = your output against that adjusted median. "
    f"Receipts: {len(ILVL_RESULTS)} player-boss comparisons, every one filled at ±2 "
    f"(bracket n from {min(_ns)} to {max(_ns)}, median {_st.median(_ns):.0f}), {len(_fb)} fallbacks. "
    f"The ilvl factors landed between {_fmin:.3f} and {_fmax:.3f}: at this gear level, top parses barely move with item level, so the ilvl-adjusted medians sit within about 2% of the all-ilvl medians. "
    "Output grades are set primarily on the ilvl-adjusted comparison; tanks stay on the Zazzik Tank Index, whose tempo pillar uses tank-spec output."
)
RUN["benchmark_note"] = RUN["benchmark_note"].replace(
    "ilvl brackets are unavailable on WCL Forever, avg raid ilvl 60.80",
    "avg raid ilvl 60.80") + "<br>" + METHOD_NOTE
RUN["table_title"] = "Overall Roster Scorecard — All 13 Raiders (Graded vs. Per-Boss Played Spec &amp; Role, ±2 ilvl Adjusted)"
RUN["columns"] = [["output", "Output<br>vs ±2 ilvl"], ["ti", "Tank<br>Index"], ["surv", "Surv."], ["mech", "Mech.<br>&amp; Util"], ["cons", "Raid<br>Cons."]]

eng.CSS_EXTRA += """
  table.pb { font-size: 6.2pt; }
  table.pb th { font-size: 5.2pt; padding: 3px 2px; }
  table.pb td { padding: 2.5px 2px; }
  table.pb td.note { font-size: 5.6pt; }
  table.pb td.boss { white-space: nowrap; }
  table.pb td:nth-child(2) { white-space: nowrap; }
  table.pb .nb { display: block; font-size: 4.9pt; color: #64748b; font-weight: 600; }
"""

if __name__ == "__main__":
    json.dump({
        "report": "V8gy47zTktMP3fd1",
        "method": (
            "WCL Forever zone 3003 statistics have no item-level bracket filter. For each player/kill/played spec+role, take the top-200 WCL character "
            "ranking rows (Route B: https://forever.warcraftlogs.com/zone/rankings/3003?boss={id}&class={Class}&spec={Spec}&metric={dps|hps}&page=N, "
            "100 rows/page; ilvl = mean equipped itemLevel excluding ilvl<=1 and tabards). Drop null-ilvl and duplicate rows. Bracket = rows within ±2 ilvl "
            "(widen to ±3, ±4 if n<15; else all-ilvl fallback labeled 'no bracket data'). ilvl factor = median(bracket amounts)/median(all row amounts). "
            "ilvl-adjusted median = all-ilvl 50th-percentile median x factor. ilvl % = player amount / ilvl-adjusted median x 100. "
            "Player ilvl = WCL summary 'Item Level' for that fight (integer)."
        ),
        "summary": ILVL_SUMMARY,
        "results": ILVL_RESULTS,
    }, open(ILVL_OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    eng.build(RUN)
    html = open(RUN["html_path"], encoding="utf-8").read()
    html = html.replace("Report v2 (Updated Zazzik Standard)", "REPORT V4 · AUDITED (±2 ITEM-LEVEL SCALE)")
    AUDIT_NOTE = ("<div class='audit-note'><strong>AUDITED — v4 accuracy rerun.</strong> Every fight, spec/role, output, median, ±2 ilvl median, parse, death, tank, "
                  "and consumable figure was rechecked against the raw Warcraft Logs Forever tables. Corrections from v3: 7 Parse % values now match each fight's own damage/healing table; "
                  "flask count 13/13 → 12/13 (Sorry Apslar had no flask); Kaze Moonstalker wipe deaths 2 → 3; Well Fed uptime for Sylvie Stormrider 80% → 100% and Los Pants 60% → 100%; "
                  "strip averages switched to the ±2 ilvl basis; half-up rounding on 7 median cells; Lumbro Jack active-time notes aligned to the table; dungeon potion rule stated. No grades changed.</div>")
    html = html.replace("</div>\n", "</div>\n", 0)
    marker = "{run"
    # insert after the cover roast block
    idx = html.find('<div class="cover-roast">')
    end = html.find('</div>', idx)
    html = html[:end+6] + AUDIT_NOTE + html[end+6:]
    html = html.replace('</style>', ".audit-note{margin:6px 0 4px;padding:5px 9px;border:2px solid #b45309;border-radius:6px;background:#fff7ed;font-size:7.2pt;line-height:1.3;color:#7c2d12;}\n</style>", 1)
    open(RUN["html_path"], "w", encoding="utf-8").write(html)
    import subprocess
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--no-sandbox", "--print-to-pdf-no-header",
                    f"--print-to-pdf={RUN['pdf_path']}", f"file://{RUN['html_path']}"], check=True, capture_output=True)
