import os
import subprocess

# Roster summary table rows (Page 1) — Strictly Sun Dec 20, 2026 UBRS run (All Encounters, 3,742.0s)
# Columns: Name, Spec, Role, ilvl, Primary Output, Active, Taken, Int., Disp., Deaths
roster_rows = [
    ("1. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "57", "118.6 DTPS / 105.5 DPS", "43.5%", "443.7k", "1", "1", "2"),
    ("2. Aludra Vashai", "Fury Warrior (17/34/0)", "MELEE", "58–62", "183.5 DPS (686.7k)", "40.6%", "275.1k", "6", "0", "3"),
    ("3. Sorry Apslar", "Combat Rogue (17/34/0)", "MELEE", "56", "235.0 DPS (879.3k) #1", "38.4%", "108.6k", "12", "4", "2"),
    ("4. Kaze Moonstalker", "BM Hunter (31/20/0)", "RANGED", "63", "211.9 DPS (793.0k) #2", "37.5%", "37.5k", "0", "0", "1"),
    ("5. Sirena Celese", "Ret Paladin (12/8/31)", "MELEE", "55–56", "162.8 DPS (609.1k)", "40.6%", "81.7k", "0", "0", "3"),
    ("6. Shadory Santigold", "Ret Paladin (14/6/31)", "MELEE", "55", "162.3 DPS (607.3k)", "37.2%", "110.0k", "0", "0", "3"),
    ("7. Lumbro Jack", "Feral Druid (9/32/10)", "MELEE", "60", "135.6 DPS (507.6k)", "31.5%", "80.0k", "0", "0", "4"),
    ("8. Exige Grimshadow", "Affliction Warlock (35/11/5)", "RANGED", "52", "126.0 DPS (471.4k)", "33.9%", "120.2k", "0", "0", "4"),
    ("9. Sjock Sparkypants", "Resto Shaman (0/10/41)", "HEALER", "60", "164.4 HPS (33.4% OH) #1", "55.9%", "44.7k", "2", "0", "3"),
    ("10. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "61", "149.1 HPS (53.6% OH)", "61.0%", "38.4k", "0", "4", "2"),
]

ROLE_CLASS = {
    "TANK": "badge-tank",
    "TANK / MELEE": "badge-hybrid",
    "MELEE": "badge-melee",
    "RANGED": "badge-ranged",
    "HEALER": "badge-healer",
}

players = [
    {
        "num": 1,
        "name": "Nvek Josben",
        "spec": "Protection Warrior (8/9/34)",
        "ilvl": "ilvl 57",
        "role": "TANK",
        "kpis": [
            ("Damage Taken", "443.7k", "118.6 DTPS · 33.12% share"),
            ("Overall DPS", "105.5", "394.7k dmg · 43.49% active"),
            ("Mitigation", "55.09%", "14.2k self-heal · 5.28% OH"),
            ("Deaths / Utility", "2", "1 int. · 1 disp. · 79.3% surv."),
        ],
        "opener": "<strong>Nvek Josben</strong> (Protection Warrior 8/9/34, ilvl 57) anchored all four UBRS boss kills—soaking <strong>33.12% of group damage taken (443.7k)</strong> at <strong>55.09% overall mitigation</strong> with just <strong>2 deaths</strong> all night—with clear opportunities to lock down Drakkisath guard pulls, add more interrupts, and bring combat potions.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>443.7k taken</strong> (33.12% group share, <strong>118.6 DTPS</strong>, 55.09% mitigation), <strong>394.7k damage</strong> (7.95% share, 105.5 DPS, 43.49% active), 14.2k self-healing (5.28% OH), <strong>1 interrupt</strong>, <strong>1 dispel</strong> (Shield Slam), <strong>2 deaths</strong> (79.3% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>14.9k taken</strong> (820.6 DTPS, 5.80% mitigation vs heavy magic burst) and <strong>4.2k damage</strong> (228.9 DPS) across 18.2s of boss combat."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>12.8k taken</strong> (298.5 DTPS, <strong>55.54% mitigation</strong>) and <strong>7.0k damage</strong> (163.5 DPS) in a clean one-shot."),
            ("The Beast (0:48 kill):", "<strong>23.6k taken</strong> (489.8 DTPS, 46.44% mitigation) and <strong>10.7k damage</strong> (222.3 DPS) with steady physical control."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>57.3k taken</strong> (253.3 DTPS, 43.78% mitigation), <strong>24.7k damage</strong> (109.1 DPS), and 3.1k self-healing. Died at 56:36 (Melee) on the wipe; note Aludra took 61.6k on this encounter, suggesting split guard tanking or aggro pressure."),
        ],
        "well": [
            ("Durable 4/4 boss anchor:", "Maintained <strong>55.09% overall mitigation</strong> (55.54% on Rend, 46.44% on The Beast) and died only twice across 62 minutes—both during full-group wipes (10:41 Shadow Bolt trash wipe, 56:36 Melee Drakkisath wipe)."),
            ("Solid tank DPS & active uptime:", "Posted <strong>43.49% active time</strong>—highest among non-healers—and contributed 394.7k overall damage (228.9 DPS on Emberseer, 222.3 DPS on The Beast) to keep threat moving on fast boss burns."),
            ("Clean Shield Slam offensive dispel:", "Landed <strong>1 Shield Slam dispel</strong> (WoW Forever’s 50% magic dispel on a 6s CD) alongside 1 interrupt and efficient 5.28% OH self-healing."),
        ],
        "fixes": [
            ("Call & lock down multi-mob threat early (no Salvation in Forever):", "Melee accounted for <strong>16 of 27 group deaths</strong> and Aludra took 61.6k on Drakkisath (more than your 57.3k). Leverage WoW Forever’s <strong>+80% Defensive Stance threat</strong>, <strong>Thunder Clap in Defensive Stance</strong>, and baseline <strong>Tactical Mastery</strong> to snap aggro on trash packs and coordinate guard assignments on Drakkisath."),
            ("Use Shield Bash & Pummel more actively:", "Only <strong>1 interrupt</strong> was logged across the entire run while the group took <strong>42.2k Shadow Bolt</strong> and <strong>62.8k Fire Nova</strong> damage. Prioritizing caster interrupts cuts lethal spike damage on trash pulls."),
            ("Drink combat potions & Healthstones on heavy pulls:", "Logged <strong>0 combat potions and 0 Healthstones</strong>. WoW Forever allows unlimited potions per fight (2m CD) plus a separate 2m Healthstone CD—pop <strong>Greater Stoneshield Potion</strong> before heavy physical pulls like The Beast and Drakkisath, and remember <strong>Shield Wall is a 15-minute CD</strong> (decoupled from Recklessness/Retaliation)."),
            ("Keep scaling flat Hit, Expertise & Defense ratings:", "In WoW Forever, Classic weapon skill is gone—build toward flat <strong>Hit (54 dungeon / 80 raid)</strong>, <strong>Expertise (60 dungeon / 65 raid)</strong>, and <strong>440 Defense</strong> (for raid bosses) while keeping Shield Block rolling to push Crushing Blows off the table."),
        ],
    },
    {
        "num": 2,
        "name": "Aludra Vashai",
        "spec": "Fury Warrior (17/34/0)",
        "ilvl": "ilvl 58–62",
        "role": "MELEE",
        "kpis": [
            ("Damage Done", "686.7k", "183.5 DPS · #3 overall"),
            ("Damage Taken", "275.1k", "73.5 DTPS · #2 in group"),
            ("Interrupts", "6", "#2 in group · 40.63% active"),
            ("Deaths", "3", "79.2% surv. · 46.7k heal"),
        ],
        "opener": "<strong>Aludra Vashai</strong> (Fury Warrior 17/34/0, ilvl 58–62) finished <strong>#3 overall in damage (686.7k / 183.5 DPS)</strong> and <strong>#2 in interrupts (6)</strong>, while absorbing an eye-opening <strong>275.1k damage taken (#2 in group, 20.53% share)</strong>—including more damage than the main tank on General Drakkisath.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>686.7k damage</strong> (13.84% share, <strong>#3 overall</strong>, 183.5 DPS, 40.63% active), <strong>275.1k taken</strong> (20.53% share, <strong>#2 in group</strong>, 73.5 DTPS, 42.64% mitigation), 46.7k self-healing (38.42% OH), <strong>6 interrupts</strong> (#2 in group), <strong>3 deaths</strong> (79.2% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.5k damage</strong> (<strong>467.5 DPS</strong>, 15.69% share) with only 2.8k taken."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>18.5k damage</strong> (<strong>431.9 DPS</strong>, 13.41% share) with <strong>0 damage taken</strong>—cleanest boss execution of the night."),
            ("The Beast (0:48 kill):", "<strong>16.9k damage</strong> (350.4 DPS, 9.78% share) and 6.5k taken."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>29.8k damage</strong> (131.6 DPS, 7.93% share) alongside <strong>61.6k damage taken</strong> (272.1 DTPS, <strong>50.56% mitigation</strong>—exceeding tank Nvek’s 57.3k!). Died at 56:51 to Conflagration on the wipe."),
        ],
        "well": [
            ("Top-3 overall DPS & clean Rend/Emberseer burst:", "Delivered <strong>686.7k total damage</strong> (467.5 DPS on Emberseer, 431.9 DPS on Rend with 0 damage taken) and held 40.63% active time—2nd highest among DPS."),
            ("Strong interrupt support:", "Landed <strong>6 interrupts (#2 in group)</strong>, pairing with Sorry (12) to account for 18 of the group’s 21 total stops."),
            ("Stepped up under heavy physical load on Drakkisath:", "Maintained <strong>50.56% mitigation</strong> across 61.6k damage taken on Drakkisath (plus 46.7k overall self-healing), helping hold the encounter together if off-tanking one of the Chromatic Elite Guards."),
        ],
        "fixes": [
            ("Clarify off-tank vs. threat-rip role on Drakkisath & trash:", "Taking <strong>275.1k overall (20.53% of all group damage)</strong> and <strong>61.6k on Drakkisath</strong> puts massive strain on two healers. If intentionally off-tanking a Chromatic Elite Guard, swap cleanly to <strong>Defensive Stance (+80% threat)</strong> with a shield and <strong>Thunder Clap</strong>; if ripping threat on trash/bosses, give Nvek 2–3 seconds to establish threat since <strong>Blessing of Salvation does not exist in WoW Forever</strong>."),
            ("Tighten survival on trash & Conflagration:", "Died 3 times (10:30 Melee trash wipe, 45:51 Fire Blast trash, 56:51 Conflagration Drakkisath wipe). Watch Fire Blast casters with Pummel and keep a defensive/Healthstone ready when Conflagration lands."),
            ("Use combat potions & Healthstones (0 used):", "Bring <strong>Mighty Rage / offensive potions</strong> on DPS bosses and <strong>Greater Stoneshield / Healing Potions + Healthstones</strong> whenever off-tanking guards—WoW Forever gives unlimited potions per fight (2m CD) on a separate timer from Healthstones."),
            ("Optimize WoW Forever Fury fundamentals:", "Remember <strong>Heroic Strike queuing is removed</strong> in Forever (no off-hand hit bug) and Classic weapon skill is replaced by flat <strong>Hit (80 raid / 54 dungeon)</strong> and <strong>Expertise (65 raid / 60 dungeon)</strong> ratings; Sjock’s <strong>Windfury Totem</strong> is a group buff that stacks with your Sharpening/Weightstones."),
        ],
    },
    {
        "num": 3,
        "name": "Sorry Apslar",
        "spec": "Combat Rogue (17/34/0)",
        "ilvl": "ilvl 56",
        "role": "MELEE",
        "kpis": [
            ("Damage Done", "879.3k", "235.0 DPS · #1 overall"),
            ("Boss Dominance", "4 / 4 #1", "#1 DPS on every boss"),
            ("Interrupts", "12", "57% of group's 21 total"),
            ("Deaths / Surv.", "2", "91.1% surv. · 4 dispels"),
        ],
        "opener": "<strong>Sorry Apslar</strong> (Combat Rogue 17/34/0, ilvl 56) was the run’s clear MVP—finishing <strong>#1 in overall damage (879.3k / 235.0 DPS)</strong>, <strong>#1 on all four bosses</strong>, and logging <strong>12 interrupts</strong> (more than half the group’s 21) with <strong>91.1% wipe survival</strong> at below-average item level.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>879.3k damage</strong> (17.72% share, <strong>#1 overall</strong>, 235.0 DPS, 38.39% active), 108.6k taken (8.11%, 29.0 DTPS, 20.92% mitigation), 8.3k heal, <strong>12 interrupts (#1 in group)</strong>, <strong>4 self-cleanses/dispels</strong> (Backhand x2, Shield Slam x1, Knockdown x1), <strong>2 deaths</strong> (91.1% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.9k damage</strong> (<strong>488.9 DPS · #1</strong>) in an 18.2s burst window."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>28.8k damage</strong> (<strong>670.9 DPS · #1</strong>), leading the group by 90+ DPS."),
            ("The Beast (0:48 kill):", "<strong>34.5k damage</strong> (<strong>716.3 DPS · #1</strong>), sustaining peak Combat burst."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>80.8k damage</strong> (<strong>357.1 DPS · #1</strong>, 21.53% of group boss damage) with 24.0k taken. Died at 56:46 to Mortal Strike on the wipe."),
        ],
        "well": [
            ("Clean sweep of #1 DPS at ilvl 56:", "Out-damaged teammates up to 7 item levels higher across trash and all 4 bosses—culminating in a massive <strong>80.8k (357.1 DPS, 21.53% share)</strong> carry on General Drakkisath."),
            ("Carried the group’s interrupt workload:", "Landed <strong>12 of the group’s 21 interrupts (57.1%)</strong>, single-handedly shutting down dangerous trash and boss casts while keeping top DPS."),
            ("Elite survivability & self-clears:", "Posted <strong>91.1% wipe survival</strong> (2nd best in group) with only 2 deaths all night, plus <strong>4 self-clears</strong> against Backhand, Shield Slam, and Knockdown."),
        ],
        "fixes": [
            ("Add combat potions, Healthstones & Thistle Tea (0 used):", "Logged <strong>0 combat potions and 0 Healthstones</strong>. In WoW Forever, <strong>Thistle Tea shares a 2m CD with Healthstones and Runes</strong> (separate from the 2m combat potion CD), so you can pair an offensive/healing potion with Thistle Tea or a Healthstone on long bosses like Drakkisath."),
            ("Watch Mortal Strike & Fire Blast burst windows:", "Both deaths came from avoidable spike windows (45:33 Fire Blast trash, 56:46 Mortal Strike on the Drakkisath wipe). Stay strictly behind Drakkisath and use <strong>Vanish</strong> (threat drop) or <strong>Evasion</strong> when tanks lose control during guard swaps."),
            ("Stack Poisons + Sharpening/Weightstones + Windfury:", "In WoW Forever, <strong>Poisons stack with Sharpening Stones/Weightstones AND Sjock’s Windfury Totem</strong> (group buff). Running both boosts Deadly/Instant Poison and Blade Flurry/<strong>Shank</strong> (off-hand Energy generator) cleave output even higher."),
            ("Keep active time climbing on trash transitions:", "38.39% overall active time leaves room to push even higher between pulls while keeping <strong>Expose Armor</strong> (which no longer blocks Sunder Armor in Forever) ready for priority targets."),
        ],
    },
    {
        "num": 4,
        "name": "Kaze Moonstalker",
        "spec": "Beast Mastery Hunter (31/20/0)",
        "ilvl": "ilvl 63",
        "role": "RANGED",
        "kpis": [
            ("Damage Done", "793.0k", "211.9 DPS · #2 overall"),
            ("Damage Taken", "37.5k", "10.0 DTPS · least in group"),
            ("Wipe Survival", "98.9%", "#1 survival in group"),
            ("Deaths", "1", "Fewest in group · Drakk."),
        ],
        "opener": "<strong>Kaze Moonstalker</strong> (Beast Mastery Hunter 31/20/0, ilvl 63) finished <strong>#2 overall in damage (793.0k / 211.9 DPS)</strong> and <strong>#2 on Emberseer, Rend, and The Beast</strong> while taking the <strong>least damage (37.5k)</strong> and fewest deaths (<strong>1</strong>, 98.9% wipe survival) in the entire group.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>793.0k damage</strong> (15.98% share, <strong>#2 overall</strong>, 211.9 DPS, 37.50% active), <strong>37.5k taken</strong> (2.80% share, <strong>least in group</strong>, 10.0 DTPS, 24.36% mitigation), <strong>1 death</strong> (<strong>98.9% wipe survival, #1 in group</strong>)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.9k damage</strong> (<strong>486.6 DPS · #2</strong>, just 2.3 DPS behind #1)."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>24.9k damage</strong> (<strong>580.1 DPS · #2</strong>) with clean ranged positioning."),
            ("The Beast (0:48 kill):", "<strong>31.4k damage</strong> (<strong>651.1 DPS · #2</strong>), maintaining high ranged pressure."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>23.0k damage</strong> (101.7 DPS, 6.13% share) and 5.1k taken; died at 1:00:38 to Conflagration on the kill. <em>Note: In UBRS, Hunters routinely kite General Drakkisath away while the group kills the two Chromatic Elite Guards, which naturally lowers boss-phase Hunter DPS.</em>"),
        ],
        "well": [
            ("Relentless #2 damage across trash and 3 bosses:", "Sustained <strong>211.9 DPS overall</strong> and locked down #2 on Emberseer (486.6), Rend (580.1), and The Beast (651.1)—giving the group dependable ranged burst."),
            ("Best survivability in the entire run:", "Took just <strong>37.5k damage all night (2.80% share, 10.0 DTPS)</strong> and survived <strong>98.9%</strong> of wipes—zero trash deaths across 62 minutes."),
            ("Likely executed Drakkisath kite duty cleanly:", "Low damage taken (5.1k) and reduced boss-phase DPS on Drakkisath align with standard UBRS Hunter kiting of Drakkisath while melee/casters clear the Chromatic Elite Guards."),
        ],
        "fixes": [
            ("Survive the Drakkisath Conflagration window:", "Your sole death came at <strong>1:00:38 to Conflagration</strong> on the Drakkisath kill. Keep a <strong>Healthstone</strong>, <strong>Healing Potion</strong>, or <strong>Greater Fire Protection Potion</strong> (2m combat potion in Forever) ready—and time Feign Death / range carefully when handing Drakkisath back to Nvek."),
            ("Use combat potions & Mana consumables (0 used):", "Logged <strong>0 combat potions and 0 Healthstones</strong>. With unlimited potions per fight (2m CD) in WoW Forever, weaving mana or offensive potions keeps <strong>Summon Hawk</strong> and shot rotations rolling without downtime."),
            ("Leverage Forever in-combat traps & shot discipline:", "Remember <strong>traps work in combat</strong> (30s shared CD) for Frost/Explosive Trap control during kiting or messy trash pulls, <strong>Auto Shot requires 0.5s stationary</strong> before firing, and <strong>Aimed Shot shares a cooldown with Multi-Shot</strong> (pick Multi-Shot on cleave packs, Aimed Shot on single-target bosses)."),
            ("Close the small gap in overall active time:", "37.50% active time reflects clean pulls and kiting; keeping pet uptime (pets inherit Hunter stats and Ranged Hit in Forever) and fast target swaps on trash can push you toward #1 overall."),
        ],
    },
    {
        "num": 5,
        "name": "Sirena Celese",
        "spec": "Retribution Paladin (12/8/31)",
        "ilvl": "ilvl 55–56",
        "role": "MELEE",
        "kpis": [
            ("Damage Done", "609.1k", "162.8 DPS · #4 overall"),
            ("Damage Taken", "81.7k", "21.8 DTPS · 31.12% mit."),
            ("Off-Healing", "15.0k", "62.11% OH · 6.0k Drakk."),
            ("Deaths / Dispels", "3 / 0", "79.4% surv. · 0 dispels"),
        ],
        "opener": "<strong>Sirena Celese</strong> (Retribution Paladin 12/8/31, ilvl 55–56) delivered steady <strong>#4 overall damage (609.1k / 162.8 DPS)</strong> with high active uptime (40.56%) and clutch Drakkisath off-healing (6.0k), but died <strong>first on the Drakkisath wipe</strong> (Mortal Strike) and left Paladin dispels untouched.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>609.1k damage</strong> (12.27% share, <strong>#4 overall</strong>, 162.8 DPS, 40.56% active), 81.7k taken (6.09%, 21.8 DTPS, 31.12% mitigation), <strong>15.0k healing</strong> (62.11% OH), <strong>0 dispels</strong>, <strong>3 deaths</strong> (79.4% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>5.6k damage</strong> (306.0 DPS) during the short opener burn."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>9.5k damage</strong> (221.2 DPS) on the Rend kill."),
            ("The Beast (0:48 kill):", "<strong>19.3k damage</strong> (<strong>400.9 DPS</strong>), strong single-target ramp."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>52.9k damage</strong> (<strong>233.7 DPS</strong>, 14.09% share), <strong>6.0k healing</strong> (26.4 HPS), and 26.3k taken. Died <strong>first at 55:56 (Mortal Strike)</strong> and again at 57:07 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Consistent #4 overall output at ilvl 55–56:", "Finished 4th in total damage (609.1k) and 3rd in DPS active time (<strong>40.56%</strong>), maintaining steady pressure on The Beast (400.9 DPS) and Drakkisath (233.7 DPS)."),
            ("Controlled overall damage taken:", "Absorbed just <strong>81.7k total damage (6.09% share, 21.8 DTPS)</strong>—lowest among all melee DPS—with 31.12% plate mitigation."),
            ("Team-minded Drakkisath off-healing:", "Contributed <strong>15.0k healing overall</strong> including <strong>6.0k (26.4 HPS)</strong> during the intense General Drakkisath encounter."),
        ],
        "fixes": [
            ("Prevent first-death Mortal Strike on Drakkisath:", "Dying <strong>first at 55:56 to Mortal Strike</strong> on the Drakkisath wipe immediately put the group behind. Stay strictly behind Drakkisath and his guards, give Nvek an opener beat (<strong>Blessing of Salvation is removed in Forever</strong>), and keep Divine Shield ready if you pull aggro."),
            ("Use Paladin Cleanse & defensive blessings (0 dispels):", "Logged <strong>0 dispels</strong> all run. In WoW Forever, Paladins bring <strong>Cleanse</strong> (Magic, Poison, Disease), <strong>Blessing of Protection</strong> (saves clothies/healers from melee!), <strong>Blessing of Freedom</strong>, and a <strong>20-minute Lay on Hands</strong>—using these prevents cascading melee wipes."),
            ("Tighten off-healing efficiency & focus DPS on Rend/Emberseer:", "62.11% overhealing on 15.0k healed suggests heals landing on topped targets; save mana and GCDs for genuine emergencies (especially since <strong>Judgement does not consume your Seal</strong> in Forever, keeping DPS smoother)."),
            ("Bring combat potions & Healthstones (0 used):", "Use <strong>Healthstones</strong> and offensive/mana/healing potions (unlimited 2m CD in Forever) on boss pulls, and build toward flat <strong>Hit (50 raid)</strong> and <strong>Expertise (65 raid)</strong> ratings."),
        ],
    },
    {
        "num": 6,
        "name": "Shadory Santigold",
        "spec": "Retribution Paladin (14/6/31)",
        "ilvl": "ilvl 55",
        "role": "MELEE",
        "kpis": [
            ("Damage Done", "607.3k", "162.3 DPS · #5 overall"),
            ("Drakkisath DPS", "239.4", "54.2k · #3 on Drakkisath"),
            ("Damage Taken", "110.0k", "29.4 DTPS · 32.25% mit."),
            ("Deaths / Dispels", "3 / 0", "71.7% surv. · 0 dispels"),
        ],
        "opener": "<strong>Shadory Santigold</strong> (Retribution Paladin 14/6/31, ilvl 55) matched Sirena almost point-for-point overall (<strong>607.3k / 162.3 DPS</strong>) and stepped up to <strong>#3 DPS on General Drakkisath (239.4 DPS)</strong>, but suffered all three deaths to Melee—including <strong>first death on the 9:27 trash wipe</strong>—with 0 dispels.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>607.3k damage</strong> (12.24% share, <strong>#5 overall</strong>, 162.3 DPS, 37.23% active), 110.0k taken (8.21% share, 29.4 DTPS, 32.25% mitigation), 7.3k healing, <strong>0 dispels</strong>, <strong>3 deaths</strong> (71.7% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>7.9k damage</strong> (<strong>435.8 DPS</strong>), strong early burst."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>14.2k damage</strong> (332.0 DPS) in the Rend one-shot."),
            ("The Beast (0:48 kill):", "<strong>17.1k damage</strong> (355.5 DPS) with consistent uptime."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>54.2k damage</strong> (<strong>239.4 DPS · #3</strong>, 14.43% share), 3.7k healing, and 22.8k taken. Died at 56:56 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Clutch #3 boss DPS on General Drakkisath:", "Delivered <strong>54.2k (239.4 DPS, 14.43% share)</strong> on the hardest fight of the night—outpacing higher-ilvl teammates—plus a crisp 435.8 DPS burst on Emberseer."),
            ("Strong damage-per-ilvl output:", "At ilvl 55 (2nd lowest in the group), finished within 1.8k total damage of #4 overall while chipping in 7.3k emergency healing (3.7k on Drakkisath)."),
            ("Solid plate mitigation:", "Maintained <strong>32.25% mitigation</strong> across 110.0k damage taken, helping absorb stray melee hits when pulls got chaotic."),
        ],
        "fixes": [
            ("Eliminate early melee aggro deaths:", "All three deaths were to <strong>Melee</strong> (9:27 <strong>first death</strong> on trash wipe, 11:01 trash wipe, 56:56 Drakkisath wipe; 71.7% wipe survival). With <strong>no Blessing of Salvation in WoW Forever</strong>, wait for Nvek’s opener on multi-mob trash pulls and stay behind enemies to avoid frontals and parry-haste."),
            ("Bring Paladin utility—Cleanse, BoP & 20m Lay on Hands:", "Logged <strong>0 dispels</strong>. Pair with Sirena to cover <strong>Cleanse</strong> (Magic, Poison, Disease), drop <strong>Blessing of Protection</strong> on Exige or healers when loose mobs melee them, and use Forever’s shortened <strong>20-minute Lay on Hands</strong> to save tanks on spiky pulls."),
            ("Use combat potions & Healthstones (0 used):", "Carry <strong>Healthstones</strong> (from Exige) plus offensive/healing potions (unlimited 2m CD in Forever) to survive 110k-taken runs and sustain burst on long fights."),
            ("Keep Forever Ret rotation & stats dialed:", "Remember <strong>Judgement does not consume your Seal</strong> in Forever (keep Seals/<strong>Unsealed Wrath</strong> rolling without wasted GCDs) and aim for flat <strong>50 Hit / 65 Expertise</strong> ratings as you upgrade past ilvl 55."),
        ],
    },
    {
        "num": 7,
        "name": "Lumbro Jack",
        "spec": "Feral Druid (9/32/10)",
        "ilvl": "ilvl 60",
        "role": "MELEE",
        "kpis": [
            ("Damage Done", "507.6k", "135.6 DPS · #6 overall"),
            ("Drakkisath DPS", "271.5", "61.4k · #2 on Drakkisath"),
            ("Active Time", "31.54%", "Lowest DPS active %"),
            ("Deaths / Dispels", "4 / 0", "Tied most deaths · 0 disp."),
        ],
        "opener": "<strong>Lumbro Jack</strong> (Feral Druid 9/32/10, ilvl 60) flashed high single-target boss ceiling—finishing <strong>#2 on General Drakkisath (271.5 DPS)</strong> and <strong>#3 on Rend and The Beast</strong>—but <strong>4 deaths (tied most)</strong>, low overall active time (31.54%), and <strong>0 curse dispels</strong> held back his full-run impact.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>507.6k damage</strong> (10.23% share, #6 overall, 135.6 DPS, <strong>31.54% active</strong>), 80.0k taken (5.97%, 21.4 DTPS, 22.50% mitigation), 4.2k healing, <strong>0 dispels</strong>, <strong>4 deaths (tied most)</strong> (72.1% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>6.8k damage</strong> (374.8 DPS) on the quick opener."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>19.2k damage</strong> (<strong>446.5 DPS · #3</strong>), outpacing both Paladins and Aludra."),
            ("The Beast (0:48 kill):", "<strong>26.3k damage</strong> (<strong>544.8 DPS · #3</strong>), demonstrating strong Cat single-target throughput."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>61.4k damage</strong> (<strong>271.5 DPS · #2</strong>, 16.37% share) and 17.1k taken. Died at 56:21 to Conflagration on the wipe."),
        ],
        "well": [
            ("Top-3 boss damage on three of four bosses:", "Proved real single-target punch when alive—ranking <strong>#2 on General Drakkisath (61.4k / 271.5 DPS)</strong>, <strong>#3 on The Beast (544.8 DPS)</strong>, and <strong>#3 on Rend (446.5 DPS)</strong>."),
            ("Low overall damage taken despite melee role:", "Took just <strong>80.0k total damage (5.97% share, 21.4 DTPS)</strong> across the run, showing good general melee positioning outside of four lethal burst moments."),
            ("Hybrid flexibility on call:", "Chipped in 4.2k healing when needed while carrying Feral utility (Rebirth, OOC Revive, Mark of the Wild, Faerie Fire)."),
        ],
        "fixes": [
            ("Help Sylvie decurse Veil of Shadow (0 dispels):", "<strong>4 of 7 Veil of Shadow curses (-75% healing!)</strong> and 2 of 3 Curse of Thorns went undispelled while Sylvie decursed alone. As the only other Druid, weaving <strong>Remove Curse</strong> on tanks/melee immediately saves lives and takes massive pressure off healers."),
            ("Cut trash & Conflagration deaths (4 total, tied most):", "Died 4 times (10:09 Melee trash wipe, 43:22 Fire Nova trash, 49:58 Melee trash, 56:21 Conflagration Drakkisath wipe). Step out of Fire Nova casts, watch melee threat on trash pulls, and pop Barkskin/Bear Form during Conflagration."),
            ("Use in-form potions, Healthstones & weapon stones:", "Logged <strong>0 combat potions and 0 Healthstones</strong>. In WoW Forever, <strong>potions and consumables work WITHOUT leaving Cat/Bear form</strong>, and <strong>Sharpening Stones / Weightstones scale Feral attack damage</strong>—free survivability and DPS!"),
            ("Lift overall active time above 31.54%:", "Your boss DPS proves you can compete near the top; staying alive on trash and engaging packs faster (remember Feral Charge/Omen of Clarity baseline and Cat only needs <strong>40 Hit / 65 Expertise</strong> in raids) will jump your full-run output dramatically."),
        ],
    },
    {
        "num": 8,
        "name": "Exige Grimshadow",
        "spec": "Affliction Warlock (35/11/5)",
        "ilvl": "ilvl 52",
        "role": "RANGED",
        "kpis": [
            ("Damage Done", "471.4k", "126.0 DPS · ilvl 52"),
            ("Damage Taken", "120.2k", "32.1 DTPS · #3 highest"),
            ("Wipe Survival", "57.9%", "Lowest in group"),
            ("Deaths", "4", "Tied most · 3x Melee"),
        ],
        "opener": "<strong>Exige Grimshadow</strong> (Affliction Warlock 35/11/5, ilvl 52) punched above the group’s lowest item level on bosses—putting up <strong>210.7 DPS on Drakkisath</strong> and <strong>347.0 DPS on Rend</strong>—but absorbed the <strong>3rd highest damage taken (120.2k)</strong> with <strong>4 deaths</strong>, lowest wipe survival (57.9%), and <strong>0 Healthstones</strong> used raid-wide.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>471.4k damage</strong> (9.50% share, #7 overall, 126.0 DPS, 33.90% active), <strong>120.2k taken</strong> (8.97% share, <strong>#3 highest in group</strong>, 32.1 DTPS, 11.52% mitigation), 9.9k self-healing (41.20% OH), <strong>4 deaths (tied most)</strong>, <strong>57.9% wipe survival (lowest)</strong>."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>3.4k damage</strong> (184.9 DPS)—short 16s burn limits Affliction DoT ramp."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>14.9k damage</strong> (<strong>347.0 DPS</strong>), ahead of both Paladins on Rend."),
            ("The Beast (0:48 kill):", "<strong>16.5k damage</strong> (<strong>343.0 DPS</strong>) with steady multi-DoT uptime."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>47.7k damage</strong> (<strong>210.7 DPS</strong>, 12.71% share) with only <strong>6.2k taken</strong>—great sustained damage on the longest boss fight, though caught by Cleave at 56:50 on the wipe."),
        ],
        "well": [
            ("Strong sustained boss DPS at ilvl 52:", "Despite trailing the group average by 5.6 item levels, contributed <strong>12.71% of Drakkisath boss damage (47.7k / 210.7 DPS)</strong> and out-damaged both Ret Paladins on Rend (347.0 DPS)."),
            ("Clean damage taken on General Drakkisath:", "Kept damage taken to just <strong>6.2k</strong> across 226.2s of Drakkisath combat—proving you can stay safe when spacing is disciplined."),
            ("Active self-sustain:", "Generated <strong>9.9k self-healing</strong> (Siphon Life / Drain / Death Coil) to offset Life Tap and DoT pressure."),
        ],
        "fixes": [
            ("Supply Healthstones & Soulstones to the whole group:", "The entire 10-player group logged <strong>0 Healthstones</strong> across 27 deaths. Handing out Healthstones before pulls (separate 2m CD from combat potions in Forever) and keeping <strong>Soulstone</strong> on Sjock or Sylvie is the single highest-value Warlock upgrade."),
            ("Cut 120.2k damage taken & melee deaths (4 deaths, 57.9% surv.):", "Taking the <strong>3rd most damage in the group</strong> (more than Rogues, Paladins, and Feral) came from <strong>Hellfire (56.3k group total)</strong> / Life Tap self-damage plus trash aggro—3 of 4 deaths were trash Melee (9:50, 33:15, 53:19) and the 4th was Drakkisath Cleave (56:50). Wait for Nvek’s Thunder Clap before Hellfire/DoTs and never stand in Cleave arcs."),
            ("Maximize WoW Forever Affliction kit:", "Use <strong>Curse of the Elements</strong> (covers ALL magic schools in Forever; Curse of Shadows is gone) alongside a <strong>Bane</strong> (Agony/Doom no longer block Curses), channel <strong>Wrack</strong> so Corruption/Siphon Life/Bane of Agony tick 100% faster, and stack <strong>Spellstone + Wizard Oil</strong> (both stack in Forever!)."),
            ("Bring Mana/Healing Potions & push Spell Hit:", "With <strong>0 combat potions</strong> used, adding Healing/Mana potions eases Life Tap stress on healers; prioritize Spell Hit upgrades (toward 60 dungeon / 120 raid Hit rating) as you gear past ilvl 52."),
        ],
    },
    {
        "num": 9,
        "name": "Sjock Sparkypants",
        "spec": "Restoration Shaman (0/10/41)",
        "ilvl": "ilvl 60",
        "role": "HEALER",
        "kpis": [
            ("Effective Healing", "615.3k", "164.4 HPS · #1 healer"),
            ("Overhealing", "33.44%", "8.47% Ember · 13.90% Drakk"),
            ("Interrupts", "2", "Earth Shock utility"),
            ("Deaths / Active", "3", "55.91% active · 72.2% surv."),
        ],
        "opener": "<strong>Sjock Sparkypants</strong> (Restoration Shaman 0/10/41, ilvl 60) led all healers with <strong>615.3k effective healing (47.99% share, 164.4 HPS)</strong> at a razor-sharp <strong>33.44% overhealing</strong>—including sub-14% OH on Emberseer and Drakkisath—plus <strong>2 Earth Shock interrupts</strong>, with positioning and mana consumables as the main upgrades.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>615.3k effective healing</strong> (<strong>47.99% share, #1 healer</strong>, 164.4 HPS, <strong>33.44% OH</strong>, 55.91% active), 9.2k damage, 44.7k taken (3.33%, 11.9 DTPS), <strong>2 interrupts</strong>, <strong>3 deaths</strong> (72.2% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>13.7k healing</strong> (<strong>750.6 HPS · #1</strong>) at an exceptional <strong>8.47% overhealing</strong>."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>13.3k healing</strong> (<strong>308.8 HPS · #1</strong>, 49.37% OH), handling over two-thirds of boss healing."),
            ("The Beast (0:48 kill):", "<strong>25.0k healing</strong> (<strong>518.8 HPS · #1</strong>) with crisp <strong>20.82% overhealing</strong>."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>67.5k healing</strong> (298.6 HPS) at an outstanding <strong>13.90% overhealing</strong>; died at 56:22 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Elite healing efficiency on high-pressure bosses:", "Finished <strong>#1 healer overall (615.3k)</strong> and #1 on Emberseer, Rend, and The Beast—keeping overhealing down to <strong>8.47% on Emberseer</strong>, <strong>13.90% on Drakkisath</strong>, and <strong>20.82% on The Beast</strong>."),
            ("Proactive Earth Shock interrupt support:", "Landed <strong>2 interrupts</strong> while main-healing—the only healer or caster to register interrupts on the run."),
            ("Huge Forever Shaman group value:", "In WoW Forever, your <strong>Windfury/Flametongue Totems</strong> are 5-minute group buffs (1s totem GCD) that stack with melee poisons/stones/oils, supercharging Sorry, Aludra, and both Ret Paladins without costing them weapon buffs."),
        ],
        "fixes": [
            ("Avoid physical/melee positioning deaths (3 deaths):", "All three deaths were physical hits: 10:23 Melee trash wipe, <strong>12:26 Shield Charge trash</strong>, and 56:22 Melee on the Drakkisath wipe (72.2% wipe survival). Stay max range from charging mobs and loose guards, and call for Paladin <strong>Blessing of Protection</strong> immediately when mobs peel onto healers."),
            ("Carry Mana Potions, Runes & Healthstones (0 used):", "Logged <strong>0 combat potions and 0 Healthstones</strong>. Pairing <strong>Water Shield</strong> + <strong>Mana Tide Totem</strong> (+25% mana in Forever) with Mana Potions (unlimited 2m CD) and Healthstones/Runes (separate 2m CD) gives you a safety net for messy pulls and longer raid bosses."),
            ("Trim Rend overhealing (49.37% OH):", "While Emberseer (8.47%) and Drakkisath (13.90%) were textbook, Rend’s lighter damage saw nearly half your throughput overheal—lean on <strong>Riptide</strong> (8s CD, +50% Chain Heal bonus in Forever) and downranked heals during low-intake phases."),
            ("Keep Totemic Recall & Earthbind/Tremor/Purge on standby:", "With Forever’s 1-second totem GCD and 5-minute buff totems, dropping utility totems or tossing <strong>Purge</strong> / <strong>Reincarnation</strong> on wipe recoveries keeps momentum high across the dungeon."),
        ],
    },
    {
        "num": 10,
        "name": "Sylvie Stormrider",
        "spec": "Restoration Druid (5/0/46)",
        "ilvl": "ilvl 61",
        "role": "HEALER",
        "kpis": [
            ("Effective Healing", "557.8k", "149.1 HPS · 43.51% share"),
            ("Drakkisath HPS", "337.2", "76.3k · #1 on Drakkisath"),
            ("Dispels", "4", "Only decurser in group"),
            ("Deaths / OH", "2", "53.57% OH · 61.00% active"),
        ],
        "opener": "<strong>Sylvie Stormrider</strong> (Restoration Druid 5/0/46, ilvl 61) led the run in <strong>active time (61.00%)</strong>, carried healing on <strong>General Drakkisath (#1 at 76.3k / 337.2 HPS, 23.79% OH)</strong>, and handled <strong>100% of the group’s curse dispels (4)</strong> with only 2 deaths—with HoT overheal timing and decurse coordination as the top refinements.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>557.8k effective healing</strong> (43.51% share, 149.1 HPS, 53.57% OH, <strong>61.00% active — #1 in group</strong>), 4.3k damage, <strong>38.4k taken</strong> (2.86%, 10.3 DTPS — 2nd least), <strong>4 dispels</strong> (3 Veil of Shadow, 1 Curse of Thorns), <strong>2 deaths</strong> (72.6% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>13.3k healing</strong> (731.6 HPS, 30.72% OH), neck-and-neck with Sjock on the burst opener."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>6.0k healing</strong> (139.7 HPS, <strong>62.91% OH</strong>) as light boss damage let HoTs tick on topped targets."),
            ("The Beast (0:48 kill):", "<strong>24.7k healing</strong> (512.8 HPS, <strong>26.98% OH</strong>), matching Sjock nearly 1-for-1."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>76.3k healing</strong> (<strong>337.2 HPS · #1 healer</strong>) with a clean <strong>23.79% overhealing</strong>; died at 56:51 (Melee) on the wipe."),
        ],
        "well": [
            ("Anchor healer on General Drakkisath:", "Stepped up when damage peaked—leading all healers with <strong>76.3k effective healing (337.2 HPS)</strong> at a tight <strong>23.79% OH</strong> across the 226.2s encounter."),
            ("Sole decurser in the entire 10-man:", "Cleared <strong>3 Veil of Shadow</strong> (-75% healing taken!) and <strong>1 Curse of Thorns</strong> solo—saving tanks and melee from unhealable debuffs while maintaining 61.00% active time."),
            ("High uptime & low damage taken:", "Led the entire roster in active percentage (<strong>61.00%</strong>) while taking the <strong>2nd least damage (38.4k, 10.3 DTPS)</strong> and dying only twice—both during full wipes (10:59 trash wipe, 56:51 Drakkisath wipe)."),
        ],
        "fixes": [
            ("Coordinate decursing with Lumbro to catch all 7 Veil of Shadow:", "You caught 3 of 7 <strong>Veil of Shadow</strong> curses and 1 of 3 Curse of Thorns solo, leaving <strong>4 Veil of Shadow undispelled</strong>. Split curse duty with Lumbro (Feral Druid) so every tank/melee Veil of Shadow is cleared within 1–2 GCDs."),
            ("Trim HoT overhealing on light-damage pulls (53.57% overall / 62.91% Rend):", "Remember in WoW Forever, <strong>Bloom is a passive proc</strong> when Rejuvenation/Regrowth expires naturally—so high OH reflects pre-blanketing HoTs on topped players rather than misusing Bloom. Hold Rejuv/Regrowth for active damage targets and watch <strong>Wild Growth</strong> positioning (3s cast, cannot move unless paired with Nature’s Swiftness)."),
            ("Carry Mana Potions & Healthstones (0 used):", "Logged <strong>0 combat potions and 0 Healthstones</strong>. Combining <strong>Innervate</strong> with Mana Potions (unlimited 2m CD in Forever) and Healthstones/Runes (separate 2m CD) protects your mana bar when tank damage spikes."),
            ("Use OOC Revive & Rebirth cleanly between wipes:", "In WoW Forever, Druids have both <strong>Revive</strong> (OOC rez) and <strong>Rebirth</strong> (combat brez)—pair Rebirth on a downed tank/healer during Drakkisath pulls to turn close wipes into clean kills."),
        ],
    },
]

def render_roster_table():
    rows_html = []
    for name, spec, role, ilvl, output, active, taken, intr, disp, deaths in roster_rows:
        rc = ROLE_CLASS[role]
        rows_html.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><br><span class="sub-spec">{spec}</span></td>
          <td><span class="role-pill {rc}">{role}</span></td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{output}</td>
          <td class="num">{active}</td>
          <td class="num">{taken}</td>
          <td class="num">{intr}</td>
          <td class="num">{disp}</td>
          <td class="num">{deaths}</td>
        </tr>""")
    return "\n".join(rows_html)

def render_player_page(p, page_num):
    rc = ROLE_CLASS[p["role"]]
    kpis_html = "\n".join(
        f"""<div class="kpi-tile">
              <div class="kpi-label">{lbl}</div>
              <div class="kpi-val">{val}</div>
              <div class="kpi-sub">{sub}</div>
            </div>"""
        for lbl, val, sub in p["kpis"]
    )
    per_boss_html = "\n".join(
        f"""<li><span class="lead">{lead}</span> {body}</li>"""
        for lead, body in p["per_boss"]
    )
    well_html = "\n".join(
        f"""<li><span class="lead-well">{lead}</span> {body}</li>"""
        for lead, body in p["well"]
    )
    fixes_html = "\n".join(
        f"""<li><span class="fix-num">{i}</span><div class="fix-body"><span class="lead-fix">{lead}</span> {body}</div></li>"""
        for i, (lead, body) in enumerate(p["fixes"], 1)
    )
    last_cls = " last-page" if page_num == 11 else ""
    return f"""
    <section class="page{last_cls}">
      <div class="page-inner">
        <header class="player-header">
          <div class="ph-left">
            <div class="ph-eyebrow">THE VERDANT FLAME · INDIVIDUAL DUNGEON REPORT · #{p['num']} OF 10</div>
            <div class="ph-title-row">
              <h1>{p['name']}</h1>
              <span class="role-pill {rc}">{p['role']}</span>
            </div>
            <div class="ph-meta">{p['spec']} &nbsp;·&nbsp; <strong>{p['ilvl']}</strong> &nbsp;·&nbsp; Upper Blackrock Spire (Sun, Dec 20, 2026)</div>
          </div>
          <div class="kpi-strip">
            {kpis_html}
          </div>
        </header>

        <div class="opener-box">
          {p['opener']}
        </div>

        <div class="section">
          <h2 class="sec-title sec-boss"><span class="sec-bar bar-navy"></span>Per-Boss Numbers</h2>
          <ul class="boss-list">
            {per_boss_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title sec-well"><span class="sec-bar bar-emerald"></span>What They Did Really Well</h2>
          <ul class="well-list">
            {well_html}
          </ul>
        </div>

        <div class="section">
          <h2 class="sec-title sec-fix"><span class="sec-bar bar-amber"></span>Biggest Fixes for Next Raid</h2>
          <ol class="fix-list">
            {fixes_html}
          </ol>
        </div>

        <footer class="page-footer">
          <span>The Verdant Flame · Upper Blackrock Spire (WoW Forever 1.60.1) · Sunday, Dec 20, 2026 · WCL Report 6LyKMh4pxJ3vwB2t</span>
          <span>Page {page_num} of 11</span>
        </footer>
      </div>
    </section>
    """

player_pages_html = "\n".join(render_player_page(p, i + 2) for i, p in enumerate(players))

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Upper Blackrock Spire — Individual Player Reports · Sunday, Dec 20, 2026</title>
<style>
  @page {{
    size: letter;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    background: #ffffff;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
    font-size: 9.2pt;
    line-height: 1.4;
  }}

  .page {{
    width: 8.5in;
    height: 11in;
    padding: 0.42in 0.46in 0.36in 0.46in;
    page-break-after: always;
    break-after: page;
    position: relative;
    overflow: hidden;
    background: #ffffff;
  }}
  .page.last-page {{
    page-break-after: auto;
    break-after: auto;
  }}
  .page-inner {{
    height: 100%;
    display: flex;
    flex-direction: column;
    position: relative;
  }}

  /* Cover Page */
  .cover-banner {{
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
    color: #ffffff;
    border-radius: 8px;
    padding: 16px 20px 14px 20px;
    margin-bottom: 11px;
  }}
  .cover-eyebrow {{
    font-size: 7.4pt;
    letter-spacing: 1.3px;
    text-transform: uppercase;
    color: #93c5fd;
    font-weight: 600;
    margin-bottom: 3px;
  }}
  .cover-title {{
    font-size: 14.8pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    line-height: 1.18;
    margin-bottom: 4px;
  }}
  .cover-sub {{
    font-size: 8pt;
    color: #cbd5e1;
  }}

  .summary-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 10px;
  }}
  .stat-card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1e3a5f;
    border-radius: 6px;
    padding: 7px 9px;
  }}
  .stat-card.accent-green {{ border-top-color: #059669; }}
  .stat-card.accent-amber {{ border-top-color: #d97706; }}
  .stat-card.accent-red {{ border-top-color: #dc2626; }}
  .stat-label {{
    font-size: 6.8pt;
    text-transform: uppercase;
    letter-spacing: 0.55px;
    color: #64748b;
    font-weight: 700;
    margin-bottom: 2px;
  }}
  .stat-val {{
    font-size: 12.6pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .stat-sub {{
    font-size: 7.2pt;
    color: #475569;
    margin-top: 2px;
  }}

  .encounter-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 10px;
  }}
  .enc-box {{
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 7px 9px;
    background: #ffffff;
  }}
  .enc-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 4px;
    margin-bottom: 3px;
  }}
  .enc-name {{
    font-size: 8pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .enc-tag {{
    font-size: 6.2pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 10px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }}
  .tag-kill {{ background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }}
  .tag-mixed {{ background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }}
  .enc-desc {{
    font-size: 7.1pt;
    color: #475569;
    line-height: 1.3;
  }}

  .cover-sec-title {{
    font-size: 9.2pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 5px;
    display: flex;
    align-items: center;
    gap: 7px;
  }}

  table.roster-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.7pt;
    margin-bottom: 4px;
    border: 1px solid #cbd5e1;
  }}
  table.roster-table thead th {{
    background: #0f172a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 5px 5.5px;
    font-size: 6.9pt;
    text-transform: uppercase;
    letter-spacing: 0.35px;
  }}
  table.roster-table thead th.num {{ text-align: right; }}
  table.roster-table tbody td {{
    padding: 4.3px 5.5px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: middle;
  }}
  table.roster-table tbody tr:nth-child(even) {{
    background: #f8fafc;
  }}
  table.roster-table td.num {{
    text-align: right;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }}
  table.roster-table td.col-name {{ line-height: 1.16; }}
  .sub-spec {{
    font-size: 6.7pt;
    color: #64748b;
  }}
  .col-stat {{
    font-weight: 600;
    color: #1e293b;
    white-space: nowrap;
  }}
  .table-footnote {{
    font-size: 6.8pt;
    color: #64748b;
    margin-bottom: 10px;
    line-height: 1.3;
  }}

  .takeaways-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 9px;
  }}
  .takeaway-card {{
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3.5px solid #d97706;
    border-radius: 6px;
    padding: 8px 9.5px;
  }}
  .takeaway-card.tk-red {{
    background: #fef2f2;
    border-color: #fecaca;
    border-left-color: #dc2626;
  }}
  .takeaway-card.tk-navy {{
    background: #f1f5f9;
    border-color: #cbd5e1;
    border-left-color: #1e3a5f;
  }}
  .tk-num {{
    font-size: 6.7pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.55px;
    color: #92400e;
    margin-bottom: 2px;
  }}
  .tk-red .tk-num {{ color: #991b1b; }}
  .tk-navy .tk-num {{ color: #1e3a5f; }}
  .tk-title {{
    font-size: 8.3pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 3px;
    line-height: 1.2;
  }}
  .tk-body {{
    font-size: 7.4pt;
    color: #334155;
    line-height: 1.32;
  }}

  /* Role Pills */
  .role-pill {{
    display: inline-block;
    font-size: 6.5pt;
    font-weight: 800;
    letter-spacing: 0.45px;
    padding: 2px 6.5px;
    border-radius: 10px;
    text-transform: uppercase;
    white-space: nowrap;
  }}
  .badge-tank {{ background: #dbeafe; color: #1e3a8a; border: 1px solid #93c5fd; }}
  .badge-hybrid {{ background: #e0e7ff; color: #3730a3; border: 1px solid #a5b4fc; }}
  .badge-melee {{ background: #ffedd5; color: #9a3412; border: 1px solid #fdba74; }}
  .badge-ranged {{ background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }}
  .badge-healer {{ background: #ccfbf1; color: #115e59; border: 1px solid #5eead4; }}

  /* Individual Player Pages */
  .player-header {{
    border-bottom: 2px solid #0f172a;
    padding-bottom: 8px;
    margin-bottom: 10px;
  }}
  .ph-eyebrow {{
    font-size: 6.8pt;
    font-weight: 700;
    letter-spacing: 1px;
    color: #64748b;
    text-transform: uppercase;
    margin-bottom: 2px;
  }}
  .ph-title-row {{
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 2px;
  }}
  .ph-title-row h1 {{
    font-size: 17.5pt;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.4px;
    line-height: 1.1;
  }}
  .ph-meta {{
    font-size: 8.4pt;
    color: #475569;
    margin-bottom: 7px;
  }}

  .kpi-strip {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
  }}
  .kpi-tile {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 5px 8px;
  }}
  .kpi-label {{
    font-size: 6.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    color: #64748b;
  }}
  .kpi-val {{
    font-size: 11.6pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.16;
  }}
  .kpi-sub {{
    font-size: 6.9pt;
    color: #475569;
  }}

  .opener-box {{
    background: #f1f5f9;
    border-left: 4px solid #1e3a5f;
    border-radius: 0 6px 6px 0;
    padding: 8px 11px;
    font-size: 8.65pt;
    line-height: 1.38;
    color: #0f172a;
    margin-bottom: 10px;
  }}

  .section {{
    margin-bottom: 9.5px;
  }}
  .sec-title {{
    font-size: 9.3pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    display: flex;
    align-items: center;
    gap: 7px;
    margin-bottom: 5px;
    padding-bottom: 2.5px;
    border-bottom: 1px solid #e2e8f0;
  }}
  .sec-bar {{
    display: inline-block;
    width: 4px;
    height: 12.5px;
    border-radius: 2px;
  }}
  .bar-navy {{ background: #1e3a5f; }}
  .bar-emerald {{ background: #059669; }}
  .bar-amber {{ background: #d97706; }}

  ul.boss-list, ul.well-list {{
    list-style: none;
    padding-left: 0;
  }}
  ul.boss-list li {{
    position: relative;
    padding-left: 11px;
    margin-bottom: 4.5px;
    font-size: 8.2pt;
    line-height: 1.34;
    color: #1e293b;
  }}
  ul.boss-list li::before {{
    content: "▪";
    position: absolute;
    left: 0;
    top: 0;
    color: #1e3a5f;
    font-weight: 700;
  }}
  ul.well-list li {{
    position: relative;
    padding-left: 13px;
    margin-bottom: 4.5px;
    font-size: 8.2pt;
    line-height: 1.34;
    color: #1e293b;
  }}
  ul.well-list li::before {{
    content: "✓";
    position: absolute;
    left: 0;
    top: 0;
    color: #059669;
    font-weight: 800;
  }}
  .lead {{ font-weight: 700; color: #0f172a; }}
  .lead-well {{ font-weight: 700; color: #065f46; }}
  .lead-fix {{ font-weight: 700; color: #9a3412; }}

  ol.fix-list {{
    list-style: none;
    padding-left: 0;
  }}
  ol.fix-list li {{
    display: flex;
    align-items: flex-start;
    gap: 7.5px;
    margin-bottom: 5px;
    font-size: 8.2pt;
    line-height: 1.34;
    color: #1e293b;
  }}
  .fix-num {{
    flex-shrink: 0;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: #1e3a5f;
    color: #ffffff;
    font-size: 7.2pt;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 1px;
  }}
  .fix-body {{
    flex: 1;
  }}

  .page-footer {{
    margin-top: auto;
    padding-top: 5px;
    border-top: 1px solid #cbd5e1;
    display: flex;
    justify-content: space-between;
    font-size: 6.9pt;
    color: #64748b;
  }}
</style>
</head>
<body>

  <!-- PAGE 1: COVER / UBRS RUN SNAPSHOT -->
  <section class="page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-eyebrow">THE VERDANT FLAME · WOW FOREVER (1.60.1) · DUNGEON PERFORMANCE DOSSIER</div>
        <div class="cover-title">Upper Blackrock Spire — Individual Player Reports · Sunday, Dec 20, 2026</div>
        <div class="cover-sub">Strictly Tonight’s Run &nbsp;·&nbsp; 4/4 Bosses Killed (6 Pulls: 4 Kills, 2 Wipes) &nbsp;·&nbsp; 1h 02m 02s Logged &nbsp;·&nbsp; Avg ilvl 57.56 &nbsp;·&nbsp; WCL 6LyKMh4pxJ3vwB2t</div>
      </div>

      <div class="summary-grid">
        <div class="stat-card accent-green">
          <div class="stat-label">Boss Result</div>
          <div class="stat-val">4 / 4 Killed</div>
          <div class="stat-sub">6 pulls (4 kills, 2 wipes) · 1:02:02</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Total Damage</div>
          <div class="stat-val">4.96m</div>
          <div class="stat-sub">1,326.1 Group DPS · 21 interrupts</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Effective Healing</div>
          <div class="stat-val">1.28m</div>
          <div class="stat-sub">342.6 HPS · 44.43% OH · 9 dispels</div>
        </div>
        <div class="stat-card accent-red">
          <div class="stat-label">Deaths &amp; Consumables</div>
          <div class="stat-val">27 Deaths</div>
          <div class="stat-sub">0 combat pots · 0 healthstones</div>
        </div>
      </div>

      <div class="encounter-strip">
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Pyroguard Emberseer</span>
            <span class="enc-tag tag-mixed">1W · 0:16</span>
          </div>
          <div class="enc-desc">Pull 12 wipe (0:01, 100%), Pull 14 kill (0:16). <strong>54.2k dmg</strong> (2,979.7 DPS), 28.4k heal, 33.6k taken.</div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Warchief Rend</span>
            <span class="enc-tag tag-kill">KILL · 0:42</span>
          </div>
          <div class="enc-desc">Pull 40 clean one-shot (42.9s). <strong>138.2k dmg</strong> (3,220.4 DPS), 19.9k heal, 23.6k taken.</div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">The Beast</span>
            <span class="enc-tag tag-kill">KILL · 0:48</span>
          </div>
          <div class="enc-desc">Pull 51 one-shot (48.2s). <strong>172.8k dmg</strong> (3,584.3 DPS), 51.7k heal, 53.9k taken.</div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">General Drakkisath</span>
            <span class="enc-tag tag-mixed">1W · 2:22</span>
          </div>
          <div class="enc-desc">Pull 59 wipe (1:23, 92%), Pull 60 kill (2:22). <strong>375.2k dmg</strong> (1,658.7 DPS), 161.7k heal, 239.1k taken.</div>
        </div>
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>10-Player Performance Snapshot (All Encounters · 3,742.0s Logged)</div>
      <table class="roster-table">
        <thead>
          <tr>
            <th>Player &amp; Spec</th>
            <th>Role</th>
            <th class="num">ilvl</th>
            <th>Primary Output (All Encounters)</th>
            <th class="num">Active</th>
            <th class="num">Taken</th>
            <th class="num">Int.</th>
            <th class="num">Disp.</th>
            <th class="num">Deaths</th>
          </tr>
        </thead>
        <tbody>
          {render_roster_table()}
        </tbody>
      </table>
      <div class="table-footnote">
        Source: Warcraft Logs Forever report 6LyKMh4pxJ3vwB2t ("verdant UBRS", Sun Dec 20, 2026, 6:50 PM, uploaded by StoneMonkeyKing). Totals cover all logged encounters including trash (3,742.0s; 4.96m dmg, 1.28m heal, 1.34m taken, 70.02% mitigated). Lord Valthalak was not pulled. WCL does not report Parse % for UBRS dungeon logs.
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Three Run-Wide Headline Takeaways</div>
      <div class="takeaways-grid">
        <div class="takeaway-card tk-red">
          <div class="tk-num">Takeaway 1 · Consumables Gap</div>
          <div class="tk-title">0 Combat Potions &amp; 0 Healthstones Used</div>
          <div class="tk-body">Across 62 minutes and <strong>27 deaths</strong>, zero combat potions and zero Healthstones were used. WoW Forever allows <strong>unlimited potions per fight (2m CD)</strong> on a separate timer from <strong>Healthstones / Runes / Thistle Tea (2m CD)</strong>—plus Exige can supply Healthstones and Soulstones.</div>
        </div>
        <div class="takeaway-card">
          <div class="tk-num">Takeaway 2 · Utility &amp; Dispels</div>
          <div class="tk-title">4 of 7 Veil of Shadow Missed &amp; Uneven Stops</div>
          <div class="tk-body">Sylvie handled <strong>all 4 curse dispels</strong> solo (3/7 Veil of Shadow, 1/3 Curse of Thorns) while Lumbro and both Paladins logged <strong>0 dispels</strong>. Sorry (12) and Aludra (6) covered 18 of 21 interrupts, leaving casters and tanks room to pitch in.</div>
        </div>
        <div class="takeaway-card tk-navy">
          <div class="tk-num">Takeaway 3 · Melee &amp; Threat Control</div>
          <div class="tk-title">16 of 27 Deaths to Melee &amp; Guard Chaos</div>
          <div class="tk-body">Melee dealt <strong>663.9k (49.56% of damage taken)</strong> and claimed 16 killing blows. On Drakkisath, Aludra took <strong>61.6k</strong> (more than tank Nvek’s 57.3k). With <strong>no Salvation in Forever</strong>, crisp opener threat and guard assignments cut wipes fast.</div>
        </div>
      </div>

      <footer class="page-footer">
        <span>The Verdant Flame · Upper Blackrock Spire (WoW Forever 1.60.1) · Sunday, Dec 20, 2026 · WCL Report 6LyKMh4pxJ3vwB2t</span>
        <span>Page 1 of 11</span>
      </footer>
    </div>
  </section>

  {player_pages_html}

</body>
</html>
"""

html_path = "/workspace/ubrs-2026-12-20-player-reports.html"
pdf_path = "/workspace/ubrs-2026-12-20-player-reports.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(full_html)

cmd = [
    "google-chrome",
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--print-to-pdf-no-header",
    f"--print-to-pdf={pdf_path}",
    f"file://{html_path}",
]
res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome exit:", res.returncode)
if res.stderr:
    print("Chrome stderr:", res.stderr[:500])
print("PDF exists:", os.path.exists(pdf_path), "Size:", os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0)
