#!/usr/bin/env python3
"""
Zazzik Wizenblatt graded roast — WoW Forever Barrow Deeps raid, Tue Dec 22, 2026.
WCL Forever report vwdmXjQR84Z9nrTp ("Barrow Deeps 2.0"): 5/5 open-wing bosses killed,
6 Well of Sorrow wipes before the Fight 54 kill. 11 participants (Los Pants -> Pill Papa healer swap).

Reuses the proven Zazzik CSS / grade badges from generate_zazzik_graded_pdfs.py and the
ledger styling from generate_ubrs_2026_12_21_zazzik_roast.py.

Rules honored:
- Every player graded on every boss against the spec/role actually played on that boss.
- Benchmarks: live WCL Forever 2-week 50th-percentile medians (medians.json); WCL Forever has no ilvl bracket.
- Barrow Deeps is a real raid -> 0 combat/health potions is roasted.
- Loot Goblin = actual loot won -> TBD (no loot list provided).
- Tonight's run only.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, "/workspace")
import generate_zazzik_graded_pdfs as base
from generate_zazzik_graded_pdfs import grade_class, ROLE_CLASS
import generate_ubrs_2026_12_21_zazzik_roast as ubrs

DATA = "/workspace/wcl-vwdmXjQR84Z9nrTp"
PDF = "/workspace/barrow-deeps-2026-12-22-zazzik-roast.pdf"
HTML = "/workspace/bd1222/barrow-deeps-2026-12-22-zazzik-roast.html"

med = json.load(open(f"{DATA}/medians.json"))["bosses"]
pb = json.load(open(f"{DATA}/per_boss_players.json"))
deaths = json.load(open(f"{DATA}/deaths.json"))["fights"]

BOSS_KEY = {"6": "Chillhowl", "22": "Amethrax", "32": "Elder Tangleclaw", "38": "Khalith the Dreadspinner", "54": "Well of Sorrow"}
BOSS_LABEL = {"6": "Chillhowl", "22": "Amethrax", "32": "Elder Tangleclaw", "38": "Khalith &amp; Arrax", "54": "Well of Sorrow"}
BOSS_DUR = {"6": "3:27 kill", "22": "3:15 kill", "32": "4:17 kill", "38": "4:11 kill", "54": "3:24 kill"}

SHORT = {"Kaze": "Kaze Moonstalker", "Gordan": "Gördan Cole", "Sorry": "Sorry Apslar", "Lumbro": "Lumbro Jack",
         "Daemon": "Daemon Grimveil", "Sirena": "Sirena Celese", "Aludra": "Aludra Vashai", "Nvek": "Nvek Josben",
         "Sylvie": "Sylvie Stormrider", "Pill Papa": "Pill Papa"}

# spec/role actually played per kill: (spec label, median key, bucket, role)
def played(p, f):
    d = {
        "Gördan Cole": ("Combat", "Rogue Combat", "dps", "DPS"),
        "Sorry Apslar": ("Combat", "Rogue Combat", "dps", "DPS"),
        "Kaze Moonstalker": ("BM", "Hunter Beast Mastery", "dps", "DPS"),
        "Lumbro Jack": ("Feral", "Druid Feral", "dps", "DPS"),
        "Daemon Grimveil": ("Arcane", "Mage Arcane", "dps", "DPS"),
        "Sirena Celese": ("Ret", "Paladin Retribution", "dps", "DPS"),
        "Nvek Josben": ("Prot", "Warrior Protection", "tank_dps", "Tank"),
        "Aludra Vashai": ("Prot", "Warrior Protection", "tank_dps", "Tank"),
        "Sylvie Stormrider": ("Resto", "Druid Restoration", "hps", "Healer"),
        "Pill Papa": ("Holy", "Priest Holy", "hps", "Healer"),
        "Los Pants": ("Holy", "Priest Holy", "hps", "Healer"),
    }[p]
    if f == "38":
        if p == "Gördan Cole": d = ("Subtlety", "Rogue Subtlety", "dps", "DPS")
        if p == "Daemon Grimveil": d = ("Frost", "Mage Frost", "dps", "DPS")
        if p == "Nvek Josben": d = ("Fury", "Warrior Fury", "dps", "DPS")
    if f == "54":
        if p in ("Nvek Josben", "Aludra Vashai"): d = ("Fury", "Warrior Fury", "dps", "DPS")
        if p == "Lumbro Jack": d = ("Guardian", "Druid Guardian", "tank_dps", "Tank")
    return d

def kill_value(p, f):
    k = pb["kills"][f]
    if p in ("Sylvie Stormrider", "Pill Papa", "Los Pants"):
        for n, v in k["hps"].items():
            if SHORT.get(n, n) == p:
                return v[0], v[1].replace(" OH", "")
        return None, None
    for n, v in k["dps"].items():
        if SHORT.get(n, n) == p:
            return v, None
    return None, None

def player_deaths(p):
    out = {}
    for f, lst in deaths.items():
        out[f] = [(x["killing_blow"], x["time"]) for x in lst if x["player"] == p]
    return out

WIPES = ["47", "49", "50", "51", "52", "53"]
WIPE_PCT = {"47": "68%", "49": "59%", "50": "44%", "51": "54%", "52": "18%", "53": "5.4%"}

def fmt_d(lst):
    if not lst:
        return "—"
    return "<br>".join(f"{kb} {t}" for kb, t in lst)

def pct(v, m):
    return (v / m - 1) * 100

def dpct(x):
    cls = "delta-pos" if x >= 0 else "delta-neg"
    return f"<span class='{cls}'>{x:+.1f}%</span>"

# ---------------------------------------------------------------------------
# Player content. Grades: (category, grade, note). Categories identical on cover & player pages.
# ---------------------------------------------------------------------------
CATS = ["Output vs Median", "Survivability", "Mechanics / Execution", "Raid Consumables", "Loot Goblin"]

PLAYERS = [
{
 "name": "Kaze Moonstalker", "spec": "Beast Mastery Hunter", "ilvl": "ilvl 63", "role": "RANGED",
 "grades": [("Output vs Median", "A", "avg <strong>+12.3%</strong> vs BM median; above on 4 of 5 kills"),
            ("Survivability", "B+", "<strong>4 deaths</strong>—fewest of any raider; alive through 3 of 6 WoS wipes"),
            ("Mechanics / Execution", "A-", "Snowlder Toss death on Chillhowl; 2 Khalith dispels; 2 Violent Swell/PO deaths"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "A-",
 "opener": "“Well, well—somebody in this raid actually remembered which end of the gun makes the gold. <strong>+12.3%</strong> over the BM median on average, raid-best or near it on four kills, and only <strong>4 deaths</strong> all night while the rest of you were busy renting floor space. Then you brought <strong>zero potions</strong> to a real raid and ate a snowball. Even my best contractor leaves coins on the table.”",
 "well": [
   ("Best sustained damage in the raid:", "Above the BM Hunter median on <strong>Amethrax (+12.3%)</strong>, <strong>Elder Tangleclaw (+17.4%)</strong>, <strong>Khalith (+15.1%)</strong> and the <strong>Well of Sorrow kill (+17.4%, 793.8 DPS)</strong>; Chillhowl was a near-tie at -0.8%."),
   ("The raid’s sturdiest body:", "Only <strong>4 deaths</strong> across 11 boss pulls—nobody else finished under 6. You were still standing when Well of Sorrow wipes #1, #2 and #5 ended."),
   ("Pitched in on Khalith’s poison:", "<strong>2 logged dispels</strong> on Khalith &amp; Arrax, where Ruinous Blight is ~60% of raid damage taken."),
 ],
 "fixes": [
   ("Dodge the snowball (Chillhowl, 3:08):", "You died to <strong>Snowlder Toss</strong> with 19 seconds left on the kill. The toss telegraphs with a <strong>visible shadow on the ground</strong>—step off it. It’s free damage lost and a repair bill for nothing."),
   ("Bring potions—this is a raid, not a dungeon:", "<strong>0 combat potions and 0 health potions</strong> on every boss. Barrow Deeps allows <strong>Natural Flasks</strong> (they only work in Hyjal, Hyjal Summit and Barrow Deeps), and potions have <strong>no per-fight limit</strong> in Forever—just a shared 2-minute cooldown."),
   ("Stay in melee range when the Well needs a body:", "Your last death was <strong>Violent Swell at 4:13</strong> on wipe #6 (5.4%). If nobody is in melee range of the Well it pulses Frost on the whole raid—someone has to be in there, and a hunter at range doesn’t count."),
   ("Power Overwhelming discipline:", "Died to <strong>Power Overwhelming at 2:20</strong> on wipe #3. Spread &gt;8 yards and step into a slime puddle before stacks cook you (DPS usually clear around 20–30 stacks)."),
 ],
},
{
 "name": "Lumbro Jack", "spec": "Feral Druid → Guardian (Well of Sorrow kill)", "ilvl": "ilvl 60", "role": "MELEE",
 "grades": [("Output vs Median", "B+", "Feral avg <strong>-3.4%</strong>; Guardian tank <strong>+35.3%</strong> on WoS kill"),
            ("Survivability", "C-", "<strong>6 deaths</strong>, one on every Well of Sorrow wipe"),
            ("Mechanics / Execution", "A-", "<strong>Solo-tanked the kill as Guardian</strong>; 8 Khalith dispels (#2)"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "B+",
 "opener": "“Six wipes, three tank setups, and the answer was a cat in a bear suit! You went <strong>Guardian</strong>, solo-tanked the seventh pull, and posted <strong>534.9 DPS—+35.3%</strong> over the Guardian tank median—while both warriors went Fury. Then I look at the potion column: zero. A bear who saved the night and still stiffed the alchemist.”",
 "well": [
   ("Solved the Well of Sorrow tank problem:", "On the <strong>Fight 54 kill</strong> you were the <strong>only tank (Guardian)</strong> while Aludra and Nvek went Fury—and the raid died <strong>zero</strong> times."),
   ("Tank damage well above the bear median:", "<strong>534.9 DPS vs 395.32</strong> Guardian tank median on Well of Sorrow (<strong>+35.3%</strong>)."),
   ("Solid Feral and real poison duty:", "Feral within ~11% of median on all four DPS kills (best: <strong>Elder Tangleclaw +7.4%</strong>), plus <strong>8 dispels</strong> on Khalith—second only to Sylvie."),
 ],
 "fixes": [
   ("Stop dying on every Well of Sorrow wipe (6 of 6):", "Early deaths on wipe #1 (<strong>Melee 0:55</strong>) and wipe #2 (<strong>Melee 2:14</strong>), plus <strong>Power Overwhelming</strong> on wipes #3 and #4. As the kill tank, keep a healthstone/potion rhythm and clear PO stacks in a puddle on schedule."),
   ("Use Forever’s in-form consumables:", "Druids can drink <strong>potions and runes without leaving Bear/Cat</strong>, and <strong>Sharpening/Weightstones now scale Feral damage</strong>. Zero potions is leaving both survival and damage on the table."),
   ("Flask for the tank job:", "For Guardian tanking, <strong>Flask of the Titans</strong> or a <strong>Natural Flask</strong> (+30 Stamina; Barrow Deeps is one of the few places they work) adds the HP buffer Hydraulic Press demands."),
   ("Keep the slime pickup tight:", "Corrupted Tears run straight at healers—pick them up fast and have DPS kill them <strong>spread apart</strong> so the green puddles don’t overlap."),
 ],
},
{
 "name": "Sorry Apslar", "spec": "Combat Rogue", "ilvl": "ilvl 58", "role": "MELEE",
 "grades": [("Output vs Median", "B+", "avg <strong>-0.9%</strong>; <strong>#1 DPS</strong> on the WoS kill (951.5, +13.4%)"),
            ("Survivability", "D+", "<strong>7 deaths</strong>; 4 of them to Power Overwhelming"),
            ("Mechanics / Execution", "C+", "Died to <strong>Power Overwhelming</strong> on 4 of 6 WoS wipes"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "B",
 "opener": "“Top of the meter on the kill—<strong>951.5 DPS</strong>, +13.4% over the Combat median! Beautiful. Now explain the four times <strong>Power Overwhelming</strong> turned you into a frost popsicle. You had free Haste and free Energy and you spent it on dying. That’s like winning the lottery and tipping the tax collector.”",
 "well": [
   ("#1 damage on the Well of Sorrow kill:", "<strong>951.5 DPS</strong>, ahead of Gördan (841.6) and Kaze (793.8)—<strong>+13.4%</strong> vs the Combat Rogue median (838.78)."),
   ("Strong Khalith:", "<strong>523.9 DPS (+9.0%)</strong> vs Combat median on Khalith &amp; Arrax, #2 in the raid, plus <strong>2 dispels</strong>."),
   ("Near median overall:", "Five-kill average <strong>-0.9%</strong> vs the Combat median; Amethrax was close (-3.8%)."),
 ],
 "fixes": [
   ("Clear Power Overwhelming before it kills you (4 PO deaths):", "PO killed you on wipes <strong>#1 (2:08), #2 (2:14), #4 (1:41) and #6 (4:04)</strong>. Spread &gt;8 yards, ride the free-Energy Haste, and step into a <strong>green slime puddle</strong> around 20–30 stacks—each puddle clears one player."),
   ("Elder Tangleclaw was your low point (-16.9%):", "Totems and Crushing Waters bubbles only take <strong>single-target, direct damage</strong>. Swap instantly, kill <strong>Fire first</strong>, and break any bubble on a healer or tank immediately."),
   ("Potions exist, use them:", "<strong>0</strong> potions all raid. Rogues can run <strong>Poisons + Sharpening/Weightstones</strong> together in Forever, and potions can be chained on a 2-minute shared cooldown."),
   ("Poison self-cleanse on Khalith:", "Carry <strong>Potent/Powerful Anti-Venom</strong> or <strong>Potion of Poison Cleansing</strong> for Ruinous Blight—<em>not</em> Jungle Remedy, whose Cure Ailments only works up to level 35."),
 ],
},
{
 "name": "Sylvie Stormrider", "spec": "Restoration Druid", "ilvl": "ilvl 61", "role": "HEALER",
 "grades": [("Output vs Median", "B-", "avg <strong>-6.9%</strong> HPS; +9.6% on Chillhowl, below on the other 4"),
            ("Survivability", "C-", "<strong>6 deaths</strong>, one on every Well of Sorrow wipe"),
            ("Mechanics / Execution", "A", "<strong>21 dispels</strong> on Khalith—nearly half of the raid’s 47"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "B",
 "opener": "“Twenty-one dispels on Khalith! You scrubbed more poison off this raid than a Booty Bay bathhouse. Your HPS sat a polite <strong>-6.9%</strong> under the Resto median, you died on all six Well wipes, and your potion pouch was emptier than my conscience. Great hands, terrible survival instincts.”",
 "well": [
   ("Poison-dispelling MVP on Khalith &amp; Arrax:", "<strong>21 dispels</strong> of 47 logged—Ruinous Blight is ~60% of raid damage taken there, and the kill had only 3 deaths, all at 4:10–4:11."),
   ("Beat the median on Chillhowl:", "<strong>655.0 HPS (+9.6%)</strong> vs the Resto Druid median with a lean <strong>18.92% overheal</strong>."),
   ("Held the Well of Sorrow kill together:", "<strong>875.3 HPS</strong> on the kill, within 0.5% of Pill Papa (870.9), with <strong>0 deaths</strong>."),
 ],
 "fixes": [
   ("Surviving the Well of Sorrow (died on all 6 wipes):", "Five of your six wipe deaths were <strong>Melee</strong>, one <strong>Power Overwhelming</strong> (wipe #6, 4:01). <strong>Corrupted Tears run straight at healers</strong>—stand where the tank can intercept, and clear PO in a puddle around ~35 stacks."),
   ("Use Power Overwhelming as a healer:", "While holding PO your heals cost <strong>0 mana</strong>—dump your biggest heals, and coordinate with Pill Papa so <strong>one healer calls clears</strong>."),
   ("Watch your mana-regen elixirs:", "If you pair <strong>Greater Mageblood</strong> with <strong>Elixir of Wicked Regeneration</strong>, note they share the same Mana Regen group in Forever, only the higher one counts. Pick one, spend the gold once."),
   ("Don’t ‘fix’ Bloom overheal:", "Bloom is passive; overheal on tank-spike fights is normal. Focus on pre-healing <strong>Hydraulic Press</strong> (instant) on the tank."),
 ],
},
{
 "name": "Gördan Cole", "spec": "Combat Rogue → Subtlety (Khalith)", "ilvl": "ilvl 61", "role": "MELEE",
 "grades": [("Output vs Median", "B-", "Combat kills <strong>-2.3%</strong> avg; Subtlety on Khalith <strong>-32.4%</strong>"),
            ("Survivability", "D+", "<strong>7 deaths</strong> (Khalith end + all 6 WoS wipes)"),
            ("Mechanics / Execution", "B-", "PO death at 1:26 on wipe #2; top-2 DPS on Chillhowl &amp; Amethrax"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "B-",
 "opener": "“Top damage on Chillhowl, second on Amethrax—then you swapped to <strong>Subtlety</strong> for Khalith and came in <strong>-32.4%</strong> under the Subtlety median. That’s a spec swap that cost more than it paid. And seven deaths? I’m starting to charge you rent for the graveyard.”",
 "well": [
   ("#1 DPS on Chillhowl:", "<strong>530.7 DPS (+5.3%)</strong> vs Combat median."),
   ("Consistent on Amethrax and the Well kill:", "<strong>574.4 (+0.6%)</strong> on Amethrax and <strong>841.6 (+0.3%)</strong> on the Well of Sorrow kill, both at the Combat median."),
   ("Clean Khalith &amp; Arrax kill while in Subtlety:", "Rogues’ <strong>Crippling Poison</strong> is one of the mandatory Khalith slows."),
 ],
 "fixes": [
   ("Make the Subtlety swap earn its keep on Khalith:", "<strong>434.4 vs 642.46</strong> Subtlety median (<strong>-32.4%</strong>)—the Subtlety median is the highest of any spec on that boss. Keep <strong>Death Mark</strong> rolling and <strong>Crippling Poison</strong> on Khalith; she must stay slowed 100% of the fight."),
   ("Don’t die early to Power Overwhelming:", "Wipe #2 you fell to <strong>PO at 1:26</strong>, the first death of that pull, and to PO again at 4:00 on wipe #6. Step into a slime puddle before stacks overwhelm you."),
   ("Elder Tangleclaw (-15.4%):", "Swap to totems the instant they spawn with single-target attacks, Fire first; melee lose damage running between totems, so plan positioning."),
   ("Bring raid consumables:", "<strong>0</strong> potions. Poisons stack with stones in Forever; add a Natural Flask (+30 Stam + Expertise for melee) for raid bosses."),
 ],
},
{
 "name": "Pill Papa", "spec": "Holy Priest (joined from Amethrax)", "ilvl": "ilvl 56", "role": "HEALER",
 "grades": [("Output vs Median", "C", "avg <strong>-16.6%</strong> HPS; nearly median on WoS kill (-1.4%)"),
            ("Survivability", "D+", "<strong>6 deaths</strong>, one on every Well of Sorrow wipe; first death on wipe #4"),
            ("Mechanics / Execution", "C+", "2 Power Overwhelming deaths; lowest overheal of the healers"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "C",
 "opener": "“Clocked in after Chillhowl and spent the next four bosses 19–25% under the Holy median—then showed up for the Well of Sorrow kill at <strong>-1.4%</strong>. So the heals were in there somewhere! Shame they were hiding behind six wipe deaths and an empty potion bag.”",
 "well": [
   ("Near-median on the kill that mattered:", "<strong>870.9 HPS (-1.4%)</strong> vs Holy Priest median on the Well of Sorrow kill."),
   ("Efficient healing:", "Overheal stayed low: <strong>12.84%</strong> on Khalith, 20.62% on Amethrax, 23.58% on Tangleclaw—little wasted mana."),
   ("Budget gear:", "At <strong>ilvl 56</strong>, the lowest ilvl in the raid, you still matched Sylvie within half a percent on the kill."),
 ],
 "fixes": [
   ("Stop being the first corpse (wipe #4, 1:17):", "You were the <strong>first death</strong> on the 3-tank pull, to <strong>Melee at 1:17</strong>. Healers are Corrupted Tears magnets—stay near the tank’s pickup path."),
   ("Power Overwhelming killed you twice:", "PO deaths on wipe #1 (2:00) and wipe #2 (2:12). As a healer you can hold PO longer (~35 stacks) because heals are free, but clear in a puddle before it kills you."),
   ("Priests can’t dispel poison:", "On Khalith, Ruinous Blight’s poison is Sylvie’s/Sirena’s/Lumbro’s job; keep your mana on healing and <strong>Dispel Magic</strong> for magic debuffs."),
   ("Pre-shield tanks before Hydraulic Press:", "<strong>Power Word: Shield does NOT starve Warrior tanks of Rage</strong> in Forever—shield Lumbro/Aludra/Nvek before the instant tank-buster."),
 ],
},
{
 "name": "Daemon Grimveil", "spec": "Arcane Mage → Frost (Khalith)", "ilvl": "ilvl 60", "role": "RANGED",
 "grades": [("Output vs Median", "C", "avg <strong>-7.3%</strong> on 4 kills after Chillhowl; Khalith Frost -4.8%"),
            ("Survivability", "D", "<strong>7 deaths</strong>; died <strong>8 seconds</strong> into Chillhowl"),
            ("Mechanics / Execution", "C", "Frost swap for Khalith slows was right; died to Violent Swell &amp; Merciless Flood"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "C",
 "opener": "“Eight. Seconds. You face-pulled the floor on Chillhowl at <strong>0:08</strong> and finished that kill at <strong>23.0 DPS</strong>. After that you were a perfectly respectable mage (-7.3% average), and the Frost swap for Khalith’s slows was smart. But seven deaths and zero potions? I’m billing your estate.”",
 "well": [
   ("Recovered after the Chillhowl disaster:", "<strong>502.5 DPS (-2.5%)</strong> on Amethrax and within ~13% on Tangleclaw and the Well kill."),
   ("Correct Frost swap on Khalith &amp; Arrax:", "Went <strong>Frost</strong> for Khalith slows—<strong>370.7 DPS (-4.8%)</strong> vs the Frost median, your best relative boss after Chillhowl."),
   ("Some Khalith dispels:", "<strong>3 logged dispels</strong> on Khalith."),
 ],
 "fixes": [
   ("Don’t open Chillhowl by dying (0:08, Melee):", "Dead 8 seconds in means ~3:19 of a 3:27 fight doing nothing. Check positioning before the pull and let tanks establish threat."),
   ("Stay in range / position on the Well:", "Died to <strong>Violent Swell</strong> (2:35, wipe #2)—it pulses when nobody is in melee range of the Well—and <strong>Merciless Flood</strong> (2:17, wipe #6). Be topped before Flood lands."),
   ("Use the Dec 22 Arcane buffs:", "Arcane Blast base damage <strong>+14%</strong> and Arcane Missiles <strong>+13%</strong> went live with today’s maintenance—lean into Arcane Blast stacks on Arcane pulls."),
   ("Mana tools:", "Mana Gems share a 2-minute CD with Demonic Runes, <strong>not</strong> with Mana Potions—use both."),
 ],
},
{
 "name": "Los Pants", "spec": "Holy Priest (Chillhowl only)", "ilvl": "ilvl 59", "role": "HEALER",
 "grades": [("Output vs Median", "D", "<strong>283.0 HPS (-47.2%)</strong> vs Holy median on Chillhowl"),
            ("Survivability", "A", "<strong>0 deaths</strong> on the one boss attended"),
            ("Mechanics / Execution", "C", "Low 16.56% overheal, but well under half of Sylvie’s healing"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on Chillhowl"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "C-",
 "opener": "“One boss, zero deaths, and <strong>283.0 HPS</strong>—less than half of Sylvie’s 655.0 on the same pull. You kept yourself alive beautifully; the raid, less so. You weren’t here for the other four bosses, so I’m not charging you for them—just for the ones you attended.”",
 "well": [
   ("Clean survival:", "<strong>0 deaths</strong> on Chillhowl, a fight where Daemon and Kaze both died."),
   ("Efficient when casting:", "<strong>16.56% overheal</strong>, slightly better than Sylvie’s 18.92% on the same kill."),
   ("Not penalized for absence:", "Graded only on Chillhowl; Pill Papa took over from Amethrax onward."),
 ],
 "fixes": [
   ("Close the healing gap:", "<strong>283.0 vs 535.80</strong> Holy Priest median (<strong>-47.2%</strong>). With low overheal, the issue is throughput/uptime, not wasted heals—keep <strong>Prayer of Mending</strong> bouncing and Renew rolling."),
   ("Pre-heal tanks through Bitter Cold:", "Chillhowl’s Rime Slam scales with Bitter Cold stacks—save big heals for high stacks and top tanks before each Frigid Squall."),
   ("Shield the tanks:", "Power Word: Shield is safe on Warrior tanks in Forever (Rage ignores absorbs)."),
   ("Bring raid consumables:", "<strong>0</strong> potions on your one boss; flasks like Distilled Wisdom suit healers."),
 ],
},
{
 "name": "Aludra Vashai", "spec": "Protection Warrior → Fury (WoS wipe #5 & kill)", "ilvl": "ilvl 61", "role": "TANK",
 "grades": [("Output vs Median", "D", "Prot avg <strong>-17.8%</strong> on 4 tank kills; Fury on WoS kill <strong>-61.7%</strong>"),
            ("Survivability", "D", "<strong>7 deaths</strong>; died to Hydraulic Press on wipes #1 and #3; first death on wipe #5"),
            ("Mechanics / Execution", "C-", "Solo-tanked Khalith; Hydraulic Press deaths as tank; Fury swap output collapsed"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "D+",
 "opener": "“You tanked Khalith solo, fine. Then on Well of Sorrow you took a <strong>Hydraulic Press</strong> to the face on wipes #1 and #3, died first on wipe #5 as Fury at 2:02, and on the kill your Fury DPS was <strong>265.4—minus 61.7%</strong> vs the Fury median. Protection Warrior by trade, protection racket by results.”",
 "well": [
   ("Best tank boss: Amethrax:", "<strong>232.2 DPS (+4.6%)</strong> vs the Protection Warrior tank median—your only above-median kill."),
   ("Solo tank on Khalith &amp; Arrax:", "Held the 1-tank setup while Nvek went Fury, with <strong>3 dispels</strong>."),
   ("Flexible:", "Swapped to Fury for wipe #5 and the kill to give the raid more DPS."),
 ],
 "fixes": [
   ("Survive Hydraulic Press:", "Died to <strong>Hydraulic Press</strong> on wipe #1 (2:09) and wipe #3 (2:49). It’s <strong>instant</strong>, so stay topped, keep Shield Block up, and have a Health Potion / Last Stand ready when it overlaps Merciless Flood."),
   ("Fury swap needs Fury damage:", "<strong>265.4 DPS vs 693.32</strong> Fury median on the kill. If you swap to DPS, play DPS: Bloodthirst on cooldown, Whirlwind with both weapons, and don’t Heroic Strike queue (removed in Forever)."),
   ("Don’t die first as Fury (wipe #5, 2:02):", "First death of that pull. DPS must spread &gt;8 yards for Power Overwhelming and avoid melee cleave."),
   ("Tank consumables:", "<strong>0</strong> potions. Flask of the Titans or a Natural Flask, plus Healthstones/Health Potions on a tank, are raid basics."),
 ],
},
{
 "name": "Sirena Celese", "spec": "Retribution Paladin → Protection (WoS wipe #4)", "ilvl": "ilvl 57", "role": "MELEE",
 "grades": [("Output vs Median", "D-", "avg <strong>-35.8%</strong> vs Ret median; best -27.8% on WoS kill"),
            ("Survivability", "C-", "<strong>6 deaths</strong>, one on every Well of Sorrow wipe"),
            ("Mechanics / Execution", "C+", "<strong>8 dispels</strong> on Khalith (tied #2); 3-tank experiment on wipe #4"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "D+",
 "opener": "“Eight dispels on Khalith—lovely, gold star. Now the damage: <strong>-46.1%</strong> on Chillhowl, and never closer than <strong>-27.8%</strong> to the Ret median all night. Then you put on a shield for wipe #4 and the raid still wiped at 54%. Utility is nice, but the Cartel pays for damage.”",
 "well": [
   ("Poison utility on Khalith:", "<strong>8 dispels</strong>, tied with Lumbro for #2 behind Sylvie—Paladin <strong>Cleanse</strong> removes poison."),
   ("Best relative boss was the Well kill:", "<strong>439.9 DPS (-27.8%)</strong> vs Ret median, your closest to median."),
   ("Willing to tank:", "Went <strong>Protection</strong> for the 3-tank Well of Sorrow pull (wipe #4)."),
 ],
 "fixes": [
   ("Retribution damage is far below median on every boss:", "-46.1%, -35.6%, -31.1%, -38.4%, -27.8%. Keep Judgement on cooldown (it no longer consumes your Seal in Forever), maintain Seal uptime, and use Consecration on multi-target moments."),
   ("Power Overwhelming and Merciless Flood deaths:", "PO killed you at 1:29 on wipe #2; <strong>Merciless Flood</strong> at 2:05 on wipe #4. Clear PO in puddles and be topped before Flood."),
   ("Seal of Fury / Righteous Fury if tanking:", "If you tank again, <strong>Righteous Fury</strong> gives +80% threat and Seal of Fury’s Judgement taunts from 10 yards."),
   ("Consumables:", "<strong>0</strong> potions; a Natural Flask works in Barrow Deeps."),
 ],
},
{
 "name": "Nvek Josben", "spec": "Protection Warrior → Fury (Khalith & WoS kill)", "ilvl": "ilvl 56", "role": "TANK",
 "grades": [("Output vs Median", "D-", "Prot avg <strong>-32.4%</strong>; Fury <strong>-38.2%</strong> Khalith, <strong>-53.3%</strong> WoS kill"),
            ("Survivability", "F", "<strong>8 deaths</strong>—most in raid; <strong>died 3 times</strong> on wipe #6"),
            ("Mechanics / Execution", "D", "Solo-tanked wipe #5 to 18%; died 3x on wipe #6 incl. Hydraulic Press"),
            ("Raid Consumables", "F", "<strong>0</strong> combat / health potions on every boss"),
            ("Loot Goblin", "TBD", "loot list not provided")],
 "overall": "D",
 "opener": "“Eight deaths. <strong>EIGHT.</strong> On wipe #6 alone you died at 1:36, 1:53 (Hydraulic Press) and 2:19—that’s not tanking, that’s a subscription to the graveyard. You did solo-tank wipe #5 down to 18%, credit where due, but your damage sat 22–53% under your spec median on every kill. Someone buy this warrior a shield and a potion.”",
 "well": [
   ("Solo-tanked wipe #5 to 18%:", "On <strong>wipe #5</strong> you were the only tank while Aludra went Fury, and the pull reached <strong>18%</strong>—the best progress before wipe #6."),
   ("Flexible spec:", "Swapped to <strong>Fury</strong> for Khalith and the Well of Sorrow kill to add DPS."),
   ("Lowest ilvl tank:", "At <strong>ilvl 56</strong> you were tanking in the raid’s lightest gear alongside Pill Papa."),
 ],
 "fixes": [
   ("Stop dying three times in one pull (wipe #6):", "Deaths at <strong>1:36 Melee, 1:53 Hydraulic Press, 2:19 Melee</strong>. Rezzed twice and dropped again—use Shield Block/defensives on Hydraulic Press windows and call for heals early."),
   ("Tank damage well under median:", "Prot: -22.0%, -28.0%, -47.2% vs Prot tank median. Keep Shield Slam, Revenge and Devastate rolling; threat in Defensive Stance is +80% in Forever."),
   ("Fury output:", "<strong>294.2 (-38.2%)</strong> on Khalith and <strong>324.1 (-53.3%)</strong> on the Well kill vs Fury median."),
   ("Power Overwhelming on a tank:", "PO killed you on wipes #1 and #3—tanks can get it too; clear in a puddle when stacks climb."),
   ("Consumables:", "<strong>0</strong> potions. Tanks especially want Healthstones/Health Potions and a flask."),
 ],
},
]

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

  .cover-page .page-inner > * { flex-shrink: 0; }
  .cover-page .cover-banner { padding: 8px 14px; margin-bottom: 6px; }
  .cover-page .summary-grid { margin-bottom: 6px; }
  .cover-page .stat-card { padding: 4px 8px; }
  .cover-page .cover-roast { margin-bottom: 4px; padding: 4px 8px; }
  .cover-page .cover-sec-title { margin-top: 4px; margin-bottom: 2px; }
  .cover-page table.ledger-table tbody td { padding: 1.8px 5px; }
  .cover-page table.score-table tbody td { padding: 2px 4px; }
  .cover-page .benchmark-note { margin-bottom: 3px; padding: 3px 7px; }
  .cover-page .swap-box { margin-bottom: 4px; padding: 3px 8px; }
  .cover-page .goblin-award-box { margin-bottom: 3px; }
  .cover-page .goblin-card { padding: 4px 8px; }
  .cover-page .table-footnote { margin-bottom: 2px; }
  .cover-page .page-footer { padding-top: 3px; }
  .cover-page { padding-top: 0.28in; padding-bottom: 0.24in; }
  .cover-page .cover-title { font-size: 13.5pt; }
  .cover-page table.ledger-table tbody td { padding: 1.3px 5px; }
  .cover-page table.score-table tbody td { padding: 1.6px 4px; }
  .cover-page .stat-val { font-size: 11pt; }
  .cover-page .summary-grid { margin-bottom: 5px; }
  .cover-page .goblin-card { line-height: 1.22; }
  .cover-page .cover-sub { font-size: 6.9pt; }
  .cover-page .auditor-stamp { padding: 4px 9px; }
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
    rows, avg = render_pb(p["name"])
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
          <div class="player-meta">{p['spec']} &nbsp;·&nbsp; {p['ilvl']} </div>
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
          <div class="cover-sub">Tue, Dec 22, 2026 · WCL Forever <strong>vwdmXjQR84Z9nrTp</strong> (“Barrow Deeps 2.0”) · 10-player raid, 11 participants<br><strong>5/5 open-wing bosses cleared</strong> · 6 Well of Sorrow wipes before the Fight 54 kill</div>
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
      <div class="benchmark-note"><strong>Grading Key (F–S+):</strong> <span class="legend-inline"><span class="legend-chip g-s">S+ / S</span> <span class="legend-chip g-a">A</span> <span class="legend-chip g-b">B</span> <span class="legend-chip g-c">C</span> <span class="legend-chip g-d">D</span> <span class="legend-chip g-f">F</span></span> &nbsp;<strong>S</strong> = Cartel Hall of Fame; <strong>A</strong> = well above median; <strong>B</strong> = solid; <strong>C</strong> = mixed; <strong>D</strong> = leaking gold; <strong>F</strong> = Cartel disaster. “Avg vs Median” averages each attended kill’s delta against the WCL Forever 50th-percentile median for the spec/role played on that kill (Daemon’s Chillhowl death pull drags his average to -24.9%). Benchmarks: WCL Forever 2-week 50th percentile per boss/spec, no ilvl-bracket filter (raid ilvl 59.3–59.7). 0 interrupts recorded—none of these bosses needs one (Tangleclaw’s Chain Lightning is handled by spreading). Tonight’s run only.</div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Spec Swaps Detected — Each Graded Fairly Against the Spec Played</div>
      <div class="swap-box"><strong>Healers:</strong> Los Pants (Holy) healed <strong>Chillhowl only</strong>; Pill Papa (Holy) joined from Amethrax on—neither is penalized for missed bosses. &nbsp;<strong>Khalith &amp; Arrax:</strong> Daemon → <strong>Frost</strong> (Khalith slows), Gördan → <strong>Subtlety</strong>, Nvek → <strong>Fury</strong> (Aludra solo tank). &nbsp;<strong>Well of Sorrow:</strong> wipe #4 (Fight 51) Sirena → <strong>Protection</strong> (3 tanks); wipe #5 (Fight 52) Aludra → <strong>Fury</strong> (Nvek solo tank); <strong>kill (Fight 54) Lumbro solo-tanked as Guardian while both Aludra &amp; Nvek went Fury.</strong></div>

      <div class="goblin-award-box">
        <div class="goblin-card shame"><div class="goblin-head"><span class="goblin-title">Loot Goblin Audit — TBD</span><span class="goblin-badge">Pending</span></div>Warcraft Logs doesn’t track loot rolls—hand Zazzik the loot list and he’ll audit the freeloaders. Loot Goblin counts <strong>actual loot won</strong>, not gear or ilvl.</div>
        <div class="goblin-card value"><div class="goblin-head"><span class="goblin-title">The Potion Drought (Real Raid = Real Rules)</span><span class="goblin-badge">All F</span></div>Every boss summary shows <strong>Combat Potions 0</strong> and <strong>Healthstones &amp; Potions 0</strong> for every player. Wipe #6 did show a Demonic Rune (894 self-damage). Greater Frost Protection Potions, Health Potions and Natural Flasks matter on a Frost healer check like Well of Sorrow.</div>
      </div>
      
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
