#!/usr/bin/env python3
"""
Zazzik Wizenblatt — ±2 item-level class/spec comparison (ilvl-adjusted medians).

Why: Warcraft Logs Forever zone statistics (zone 3003) have no item-level bracket
filter, so Zazzik builds his own scale from the WCL character rankings pages
("Route B"):

  https://forever.warcraftlogs.com/zone/rankings/3003?boss={bossId}&class={Class}&spec={Spec}&metric={dps|hps}&page={1|2}

Each page lists 100 rows; pages 1-2 give the TOP 200 parses. Each row's ilvl is the
mean itemLevel of its embedded gear, excluding empty slots, items with
itemLevel <= 1 (shirts etc.) and tabards. Saved as
  rows_{bossId}_{Class}_{Spec}_{metric}.json  ->  [{"ilvl": float|null, "amount": float, "name": str}, ...]

Because these are top parses, a raw median of them is biased high. So instead of
using the bracket median directly, the bracket is used to measure how much gear
moves the top of the ladder:

  1. Drop rows with null ilvl; drop exact duplicate rows.
  2. Bracket = rows with |ilvl - player ilvl| <= 2. Need n >= 15; otherwise widen
     to +/-3, then +/-4 (record the window). Still short -> fall back to the
     all-ilvl 50th-percentile median and label "no bracket data".
  3. ilvl factor = median(amount of bracket rows) / median(amount of all rows).
  4. ilvl-adjusted median = all-ilvl 50th-percentile median (zone statistics) x factor.
  5. ilvl % = player amount / ilvl-adjusted median x 100.

Usage:
  python3 zazzik_ilvl_medians.py --rows-dir DIR --players players.json --medians medians.json --out ilvl_medians.json

players.json: [{"player": str, "fight": int, "boss_id": int, "class": str, "spec": str,
                "role": "DPS"|"Healer"|"Tank", "ilvl": float, "amount": float}, ...]
medians.json: {"<boss_id>": {"dps": {"Class:Spec": {"median": x}}, "hps": {...}, "tank_dps": {...}}}
(the analysis.json "medians" block works as-is).
"""
import argparse
import json
import os
import statistics

MIN_N = 15
WINDOWS = (2, 3, 4)


def spec_token(spec):
    return spec.replace(" ", "")


def metric_for(role):
    if role == "Healer":
        return "hps", "hps"
    if role == "Tank":
        return "dps", "tank_dps"
    return "dps", "dps"


def rows_path(rows_dir, boss_id, cls, spec, metric):
    return os.path.join(rows_dir, f"rows_{boss_id}_{cls}_{spec_token(spec)}_{metric}.json")


def load_rows(path):
    """Return (clean rows, stats about what was dropped)."""
    raw = json.load(open(path, encoding="utf-8"))
    if isinstance(raw, dict):
        raw = raw.get("rows", [])
    seen, clean, nulls, dupes = set(), [], 0, 0
    for r in raw:
        if r.get("ilvl") is None:
            nulls += 1
            continue
        key = (r.get("name"), r.get("amount"), r.get("ilvl"))
        if key in seen:
            dupes += 1
            continue
        seen.add(key)
        clean.append(r)
    return clean, {"raw_rows": len(raw), "null_ilvl_dropped": nulls, "duplicates_dropped": dupes, "rows_used": len(clean)}


def bracket(rows, ilvl, min_n=MIN_N, windows=WINDOWS):
    for w in windows:
        sel = [r for r in rows if abs(r["ilvl"] - ilvl) <= w + 1e-9]
        if len(sel) >= min_n:
            return w, sel
    return None, []


def compare(rows_dir, boss_id, cls, spec, role, ilvl, amount, all_median):
    metric, med_key = metric_for(role)
    path = rows_path(rows_dir, boss_id, cls, spec, metric)
    res = {
        "boss_id": boss_id, "class": cls, "spec": spec, "role": role,
        "metric": med_key, "ilvl": ilvl, "amount": amount,
        "all_ilvl_median": all_median,
        "rows_file": os.path.basename(path),
    }
    if all_median:
        res["vs_all_pct"] = round(amount / all_median * 100, 1)
    if not os.path.exists(path) or not all_median:
        res.update({"window": None, "n": 0, "fallback": "no bracket data",
                    "ilvl_factor": 1.0, "ilvl_adjusted_median": all_median,
                    "ilvl_pct": res.get("vs_all_pct")})
        return res
    rows, info = load_rows(path)
    res.update(info)
    w, sel = bracket(rows, ilvl)
    res["counts_by_window"] = {f"+-{x}": sum(1 for r in rows if abs(r["ilvl"] - ilvl) <= x + 1e-9) for x in WINDOWS}
    if w is None:
        res.update({"window": None, "n": len([r for r in rows if abs(r["ilvl"] - ilvl) <= 4]),
                    "fallback": "no bracket data", "ilvl_factor": 1.0,
                    "ilvl_adjusted_median": all_median, "ilvl_pct": res.get("vs_all_pct")})
        return res
    b_med = statistics.median(r["amount"] for r in sel)
    a_med = statistics.median(r["amount"] for r in rows)
    factor = b_med / a_med
    adj = all_median * factor
    res.update({
        "window": w, "n": len(sel), "fallback": None,
        "bracket_rows_median": round(b_med, 2), "all_rows_median": round(a_med, 2),
        "ilvl_factor": round(factor, 4),
        "ilvl_adjusted_median": round(adj, 2),
        "ilvl_pct": round(amount / adj * 100, 1),
    })
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rows-dir", required=True)
    ap.add_argument("--players", required=True)
    ap.add_argument("--medians", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    players = json.load(open(a.players, encoding="utf-8"))
    meds = json.load(open(a.medians, encoding="utf-8"))
    if "medians" in meds:
        meds = meds["medians"]
    out = []
    for p in players:
        _, med_key = metric_for(p["role"])
        m = meds[str(p["boss_id"])][med_key].get(f"{p['class']}:{p['spec']}", {}).get("median")
        r = compare(a.rows_dir, p["boss_id"], p["class"], p["spec"], p["role"], p["ilvl"], p["amount"], m)
        r.update({"player": p["player"], "fight": p.get("fight")})
        out.append(r)
    json.dump({"method": __doc__.strip().split("Usage:")[0].strip(), "results": out}, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for r in out:
        print(f"{r['player']:20s} f{r['fight']} {r['boss_id']} {r['class']}:{r['spec']:14s} {r['role']:6s} ilvl {r['ilvl']} amt {r['amount']} all {r['all_ilvl_median']} vsall {r.get('vs_all_pct')} win {r['window']} n {r['n']} factor {r['ilvl_factor']} adj {r['ilvl_adjusted_median']} ilvl% {r['ilvl_pct']} {r.get('fallback') or ''}")


if __name__ == "__main__":
    main()
