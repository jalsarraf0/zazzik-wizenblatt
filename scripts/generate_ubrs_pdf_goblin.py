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
        "opener": "Time is money, friend, and <strong>Nvek Josben</strong> (Protection Warrior 8/9/34, ilvl 57) kept the repair bill down—soaking <strong>33.12% of all group damage (443.7k)</strong> at <strong>55.09% mitigation</strong> with only <strong>2 deaths</strong>—though if we don’t tighten Drakkisath guard aggro, interrupts, and potions, the Booty Bay blacksmith is gonna buy a yacht off us.",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>443.7k taken</strong> (33.12% group share, <strong>118.6 DTPS</strong>, 55.09% mitigation), <strong>394.7k damage</strong> (7.95% share, 105.5 DPS, 43.49% active), 14.2k self-healing (5.28% OH), <strong>1 interrupt</strong>, <strong>1 dispel</strong> (Shield Slam), <strong>2 deaths</strong> (79.3% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>14.9k taken</strong> (820.6 DTPS, 5.80% mitigation vs heavy magic burst) and <strong>4.2k damage</strong> (228.9 DPS) across 18.2s of boss combat."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>12.8k taken</strong> (298.5 DTPS, <strong>55.54% mitigation</strong>) and <strong>7.0k damage</strong> (163.5 DPS) in a clean one-shot."),
            ("The Beast (0:48 kill):", "<strong>23.6k taken</strong> (489.8 DTPS, 46.44% mitigation) and <strong>10.7k damage</strong> (222.3 DPS) with steady physical control."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>57.3k taken</strong> (253.3 DTPS, 43.78% mitigation), <strong>24.7k damage</strong> (109.1 DPS), and 3.1k self-healing. Died at 56:36 (Melee) on the wipe; note Aludra took 61.6k on this encounter, suggesting split guard tanking or aggro pressure."),
        ],
        "well": [
            ("Kept the repair ledger in the black:", "Held <strong>55.09% overall mitigation</strong> (55.54% on Rend, 46.44% on The Beast) and only kissed the floor twice in 62 minutes—both during full wipes (10:41 Shadow Bolt trash wipe, 56:36 Melee Drakkisath wipe). That’s cheap, reliable plate!"),
            ("Paid his own freight on uptime & damage:", "Clocked <strong>43.49% active time</strong>—highest among non-healers—and chipped in 394.7k damage (228.9 DPS on Emberseer, 222.3 DPS on The Beast) so bosses died before the healers burned through expensive mana."),
            ("Squeezed value out of Shield Slam:", "Snagged <strong>1 Shield Slam offensive dispel</strong> (WoW Forever’s 50% magic dispel on a 6s CD), 1 interrupt, and ultra-lean 5.28% OH self-healing—zero wasted copper."),
        ],
        "fixes": [
            ("Lock down loose mobs—my repair budget is bleeding:", "Melee claimed <strong>16 of 27 group deaths</strong> and Aludra ate 61.6k on Drakkisath (more than your 57.3k!). Use WoW Forever’s <strong>+80% Defensive Stance threat</strong>, <strong>Thunder Clap in Defensive Stance</strong>, and baseline <strong>Tactical Mastery</strong> to glue trash packs to your shield and call guard assignments before pulling Drakkisath."),
            ("Bash more casters—interrupts are FREE:", "Only <strong>1 interrupt</strong> all night while the group ate <strong>42.2k Shadow Bolt</strong> and <strong>62.8k Fire Nova</strong> damage! Shield Bash and Pummel cost zero gold—slam those casters shut!"),
            ("Stop pinching coppers on potions & Healthstones:", "<strong>0 combat potions and 0 Healthstones</strong>! WoW Forever gives unlimited potions per fight (2m CD) plus a separate 2m Healthstone CD. Chug a <strong>Greater Stoneshield Potion</strong> before The Beast and Drakkisath, and remember <strong>Shield Wall is a 15-minute CD</strong> (decoupled from Recklessness/Retaliation)—use it!"),
            ("Invest in flat Hit, Expertise & Defense ratings:", "Classic weapon skill went bankrupt in Forever—stack flat <strong>Hit (54 dungeon / 80 raid)</strong>, <strong>Expertise (60 dungeon / 65 raid)</strong>, and <strong>440 Defense</strong> (for raid bosses), and keep Shield Block rolling to push Crushing Blows right off the ledger."),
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
        "opener": "<strong>Aludra Vashai</strong> (Fury Warrior 17/34/0, ilvl 58–62) brought big Steamwheedle muscle at <strong>#3 overall DPS (686.7k / 183.5 DPS)</strong> and <strong>#2 in interrupts (6)</strong>—but soaking <strong>275.1k damage (#2 in group, 20.53% share)</strong> and out-tanking the tank on Drakkisath nearly bankrupted our healers!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>686.7k damage</strong> (13.84% share, <strong>#3 overall</strong>, 183.5 DPS, 40.63% active), <strong>275.1k taken</strong> (20.53% share, <strong>#2 in group</strong>, 73.5 DTPS, 42.64% mitigation), 46.7k self-healing (38.42% OH), <strong>6 interrupts</strong> (#2 in group), <strong>3 deaths</strong> (79.2% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.5k damage</strong> (<strong>467.5 DPS</strong>, 15.69% share) with only 2.8k taken."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>18.5k damage</strong> (<strong>431.9 DPS</strong>, 13.41% share) with <strong>0 damage taken</strong>—cleanest boss execution of the night."),
            ("The Beast (0:48 kill):", "<strong>16.9k damage</strong> (350.4 DPS, 9.78% share) and 6.5k taken."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>29.8k damage</strong> (131.6 DPS, 7.93% share) alongside <strong>61.6k damage taken</strong> (272.1 DTPS, <strong>50.56% mitigation</strong>—exceeding tank Nvek’s 57.3k!). Died at 56:51 to Conflagration on the wipe."),
        ],
        "well": [
            ("Fat profit margins on Rend & Emberseer:", "Pumped <strong>686.7k overall</strong> (467.5 DPS on Emberseer, 431.9 DPS on Rend with <strong>0 damage taken</strong>!) and stayed busy at 40.63% active time—that’s how you earn your cut of the loot!"),
            ("Paid the interrupt tax:", "Landed <strong>6 interrupts (#2 in group)</strong>, teaming up with Sorry (12) to cover 18 of the group’s 21 stops. Every kicked spell is gold saved!"),
            ("Tough as Goblin plate on Drakkisath:", "Held <strong>50.56% mitigation</strong> across 61.6k taken on Drakkisath (plus 46.7k self-healing)—if you stepped up to off-tank a Chromatic Elite Guard, I’ll almost forgive the repair bill."),
        ],
        "fixes": [
            ("Pick one payroll—off-tank OR threat-disciplined DPS:", "Soaking <strong>275.1k overall (20.53% of group damage)</strong> and <strong>61.6k on Drakkisath</strong> bleeds healer mana dry. If off-tanking a guard, swap to <strong>Defensive Stance (+80% threat)</strong> with a shield and <strong>Thunder Clap</strong>; if you’re ripping aggro, hold your horses for 2 seconds because <strong>Blessing of Salvation is GONE in Forever</strong>!"),
            ("Quit eating Fire Blast & Conflagration:", "Three repair bills (10:30 Melee trash wipe, 45:51 Fire Blast trash, 56:51 Conflagration Drakkisath wipe). Pummel Fire Blast casters and keep a defensive or Healthstone ready when Conflagration hits."),
            ("Open your coin purse for potions & Healthstones:", "<strong>0 combat potions and 0 Healthstones</strong>! Pop <strong>Mighty Rage / offensive potions</strong> on pure DPS bosses and <strong>Greater Stoneshield / Healing Potions + Healthstones</strong> when off-tanking—unlimited 2m potions in Forever are cheaper than a wipe!"),
            ("Update your Fury ledger for WoW Forever:", "Forget Classic <strong>Heroic Strike queuing</strong> (removed in Forever) and Classic weapon skill—stack flat <strong>Hit (80 raid / 54 dungeon)</strong> and <strong>Expertise (65 raid / 60 dungeon)</strong>. Bonus deal: Sjock’s <strong>Windfury Totem</strong> is a group buff that stacks with your Sharpening/Weightstones!"),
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
        "opener": "Now THIS is a cartel-grade return on investment! <strong>Sorry Apslar</strong> (Combat Rogue 17/34/0, ilvl 56) swept <strong>#1 overall DPS (879.3k / 235.0 DPS)</strong>, <strong>#1 on all 4 bosses</strong>, and <strong>12 interrupts</strong> (57% of the group’s 21) at <strong>91.1% wipe survival</strong>—all on bargain-bin ilvl 56 gear!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>879.3k damage</strong> (17.72% share, <strong>#1 overall</strong>, 235.0 DPS, 38.39% active), 108.6k taken (8.11%, 29.0 DTPS, 20.92% mitigation), 8.3k heal, <strong>12 interrupts (#1 in group)</strong>, <strong>4 self-cleanses/dispels</strong> (Backhand x2, Shield Slam x1, Knockdown x1), <strong>2 deaths</strong> (91.1% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.9k damage</strong> (<strong>488.9 DPS · #1</strong>) in an 18.2s burst window."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>28.8k damage</strong> (<strong>670.9 DPS · #1</strong>), leading the group by 90+ DPS."),
            ("The Beast (0:48 kill):", "<strong>34.5k damage</strong> (<strong>716.3 DPS · #1</strong>), sustaining peak Combat burst."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>80.8k damage</strong> (<strong>357.1 DPS · #1</strong>, 21.53% of group boss damage) with 24.0k taken. Died at 56:46 to Mortal Strike on the wipe."),
        ],
        "well": [
            ("Best DPS-per-copper in the entire spire:", "Out-damaged folks wearing up to 7 higher item levels on every single boss—cashing in a monster <strong>80.8k (357.1 DPS, 21.53% share)</strong> carry on General Drakkisath. Give this rogue a Gadgetzan bonus!"),
            ("Carried the interrupt contract solo:", "Landed <strong>12 of the group’s 21 interrupts (57.1%)</strong> without dropping a single spot on the damage meter. That’s executive-level multitasking!"),
            ("Cheap to insure & self-reliant:", "Posted <strong>91.1% wipe survival</strong> (#2 in group) with only 2 deaths and <strong>4 self-clears</strong> against Backhand, Shield Slam, and Knockdown. Barely touched the repair fund!"),
        ],
        "fixes": [
            ("Don’t leave free Thistle Tea & potion value on the table:", "<strong>0 combat potions and 0 Healthstones</strong>! In WoW Forever, <strong>Thistle Tea shares a 2m CD with Healthstones and Runes</strong> (separate from the 2m combat potion CD)—double-dip with an offensive/healing potion plus Thistle Tea or a Healthstone on long bosses like Drakkisath!"),
            ("Dodge Mortal Strike & Fire Blast—repairs ain’t free:", "Your only two deaths (45:33 Fire Blast trash, 56:46 Mortal Strike on the Drakkisath wipe) were avoidable spikes. Stay glued to Drakkisath’s tail and hit <strong>Vanish</strong> or <strong>Evasion</strong> the instant guard aggro wobbles."),
            ("Double-stack Poisons + Stones + Windfury:", "In WoW Forever, <strong>Poisons stack with Sharpening/Weightstones AND Sjock’s Windfury Totem</strong> (group buff). Don’t leave cheap weapon stones in the bank—pair ’em with Deadly/Instant Poison and Blade Flurry/<strong>Shank</strong> (off-hand Energy generator) for obscene cleave profits!"),
            ("Squeeze a bit more uptime between trash pulls:", "38.39% active time still has room to climb—sprint into packs faster and keep <strong>Expose Armor</strong> (stacks cleanly with Sunder Armor in Forever!) handy on beefy targets."),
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
        "opener": "<strong>Kaze Moonstalker</strong> (BM Hunter 31/20/0, ilvl 63) is a Steamwheedle actuary’s dream—<strong>#2 overall DPS (793.0k / 211.9 DPS)</strong>, <strong>#2 on Emberseer, Rend, and The Beast</strong>, <strong>least damage taken (37.5k)</strong>, and a <strong>98.9% wipe survival</strong> rate with just <strong>1 death</strong>—just don’t let Conflagration ruin a spotless ledger!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>793.0k damage</strong> (15.98% share, <strong>#2 overall</strong>, 211.9 DPS, 37.50% active), <strong>37.5k taken</strong> (2.80% share, <strong>least in group</strong>, 10.0 DTPS, 24.36% mitigation), <strong>1 death</strong> (<strong>98.9% wipe survival, #1 in group</strong>)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>8.9k damage</strong> (<strong>486.6 DPS · #2</strong>, just 2.3 DPS behind #1)."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>24.9k damage</strong> (<strong>580.1 DPS · #2</strong>) with clean ranged positioning."),
            ("The Beast (0:48 kill):", "<strong>31.4k damage</strong> (<strong>651.1 DPS · #2</strong>), maintaining high ranged pressure."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>23.0k damage</strong> (101.7 DPS, 6.13% share) and 5.1k taken; died at 1:00:38 to Conflagration on the kill. <em>Note: In UBRS, Hunters routinely kite General Drakkisath away while the group kills the two Chromatic Elite Guards, which naturally lowers boss-phase Hunter DPS.</em>"),
        ],
        "well": [
            ("Rock-solid #2 output all evening:", "Cranked out <strong>211.9 DPS overall</strong> and locked #2 on Emberseer (486.6), Rend (580.1), and The Beast (651.1). Steady dividends, zero drama!"),
            ("Lowest repair bill in the whole 10-man:", "Took a measly <strong>37.5k damage (2.80% share, 10.0 DTPS)</strong> and posted <strong>98.9% wipe survival</strong> with ZERO trash deaths in 62 minutes. The blacksmith hates you—and I love you for it!"),
            ("Likely ran the Drakkisath kite route like a pro:", "Taking just 5.1k while posting lower boss-phase DPS (23.0k / 101.7 DPS) has classic UBRS Drakkisath kiting written all over it—keeping the big lizard busy while the crew melts the Chromatic Elite Guards is money well spent."),
        ],
        "fixes": [
            ("Don’t pay a Conflagration tax on the Drakkisath kill:", "Your one solitary death came at <strong>1:00:38 to Conflagration</strong> on the kill. Keep a <strong>Healthstone</strong>, <strong>Healing Potion</strong>, or <strong>Greater Fire Protection Potion</strong> (2m combat potion in Forever) on your bar and time Feign Death / range cleanly on the handoff to Nvek."),
            ("Spend a few silver on combat potions (0 used):", "<strong>0 combat potions and 0 Healthstones</strong>! WoW Forever gives unlimited potions per fight (2m CD)—a cheap mana or offensive potion keeps <strong>Summon Hawk</strong> and shots pumping without dry spells."),
            ("Use Forever’s in-combat traps & shot timing:", "Remember <strong>traps work in combat</strong> (30s shared CD) for Frost/Explosive control while kiting or on messy trash, <strong>Auto Shot needs 0.5s stationary</strong> before firing, and <strong>Aimed Shot shares a CD with Multi-Shot</strong> (Multi-Shot on cleave packs, Aimed Shot on bosses)."),
            ("Squeeze extra uptime out of ilvl 63 gear:", "37.50% active time is clean, but faster trash target swaps—plus keeping your pet glued to targets (pets inherit Hunter stats and Ranged Hit in Forever)—can challenge Sorry for #1 overall!"),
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
        "opener": "<strong>Sirena Celese</strong> (Retribution Paladin 12/8/31, ilvl 55–56) earned her keep with <strong>#4 overall DPS (609.1k / 162.8 DPS)</strong>, 40.56% active time, and 6.0k clutch Drakkisath off-healing—until dying <strong>first on the Drakkisath wipe</strong> (Mortal Strike) and logging <strong>0 dispels</strong> blew a hole in our profit margin!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>609.1k damage</strong> (12.27% share, <strong>#4 overall</strong>, 162.8 DPS, 40.56% active), 81.7k taken (6.09%, 21.8 DTPS, 31.12% mitigation), <strong>15.0k healing</strong> (62.11% OH), <strong>0 dispels</strong>, <strong>3 deaths</strong> (79.4% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>5.6k damage</strong> (306.0 DPS) during the short opener burn."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>9.5k damage</strong> (221.2 DPS) on the Rend kill."),
            ("The Beast (0:48 kill):", "<strong>19.3k damage</strong> (<strong>400.9 DPS</strong>), strong single-target ramp."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>52.9k damage</strong> (<strong>233.7 DPS</strong>, 14.09% share), <strong>6.0k healing</strong> (26.4 HPS), and 26.3k taken. Died <strong>first at 55:56 (Mortal Strike)</strong> and again at 57:07 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Dependable #4 DPS on modest ilvl 55–56 gear:", "Held <strong>40.56% active time</strong> (3rd highest DPS) and cranked out 609.1k total damage, peaking at 400.9 DPS on The Beast and 233.7 DPS on Drakkisath."),
            ("Leanest melee damage-taken bill:", "Only soaked <strong>81.7k total (6.09% share, 21.8 DTPS)</strong> with 31.12% mitigation—cheaper to keep upright than any other melee on the roster."),
            ("Pitched in on the Drakkisath healing ledger:", "Threw <strong>15.0k off-healing overall</strong>, including <strong>6.0k (26.4 HPS)</strong> when Drakkisath was hammering the crew."),
        ],
        "fixes": [
            ("Stop buying the first ticket to the graveyard on Drakkisath:", "Dying <strong>first at 55:56 to Mortal Strike</strong> on the Drakkisath wipe tanked our whole pull! Stay strictly behind Drakkisath and his guards, give Nvek an opener beat (<strong>Blessing of Salvation is GONE in Forever</strong>), and pop Divine Shield if you rip aggro."),
            ("You’re paying for Cleanse & Blessings—USE ’EM (0 dispels):", "<strong>0 dispels</strong> all night! Paladins bring <strong>Cleanse</strong> (Magic, Poison, Disease), <strong>Blessing of Protection</strong> (bails out clothies and healers from melee!), <strong>Blessing of Freedom</strong>, and a <strong>20-minute Lay on Hands</strong> in Forever. Save a teammate, save a repair bill!"),
            ("Stop over-tipping on off-heals (62.11% OH):", "Over half of your 15.0k off-healing splashed onto topped players—save those GCDs for real emergencies and push higher boss damage on Rend (221.2) and Emberseer (306.0), since <strong>Judgement doesn’t consume your Seal</strong> in Forever!"),
            ("Stock combat potions & Healthstones (0 used):", "Bring <strong>Healthstones</strong> and offensive/mana/healing potions (unlimited 2m CD in Forever) instead of running dry, and build toward flat <strong>50 Hit / 65 Expertise</strong> ratings for raids."),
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
        "opener": "<strong>Shadory Santigold</strong> (Retribution Paladin 14/6/31, ilvl 55) delivered bargain-hunter DPS at <strong>#3 on General Drakkisath (239.4 DPS)</strong> and <strong>607.3k overall</strong>—but eating <strong>3 Melee deaths</strong> (including <strong>first death on the 9:27 trash wipe</strong>) with <strong>0 dispels</strong> cost us precious minutes and silver!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>607.3k damage</strong> (12.24% share, <strong>#5 overall</strong>, 162.3 DPS, 37.23% active), 110.0k taken (8.21% share, 29.4 DTPS, 32.25% mitigation), 7.3k healing, <strong>0 dispels</strong>, <strong>3 deaths</strong> (71.7% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>7.9k damage</strong> (<strong>435.8 DPS</strong>), strong early burst."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>14.2k damage</strong> (332.0 DPS) in the Rend one-shot."),
            ("The Beast (0:48 kill):", "<strong>17.1k damage</strong> (355.5 DPS) with consistent uptime."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>54.2k damage</strong> (<strong>239.4 DPS · #3</strong>, 14.43% share), 3.7k healing, and 22.8k taken. Died at 56:56 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Showed up for the big payday on Drakkisath:", "Finished <strong>#3 DPS on General Drakkisath (54.2k / 239.4 DPS, 14.43% share)</strong> and popped 435.8 DPS on Emberseer—serious boss punch for ilvl 55!"),
            ("Strong output per item level:", "Wearing the 2nd lowest gear in the group (ilvl 55), finished within 1.8k of #4 overall while tossing in 7.3k emergency heals (3.7k on Drakkisath)."),
            ("Solid plate armor returns:", "Absorbed 110.0k taken at <strong>32.25% mitigation</strong>, shrugging off plenty of stray swings when trash pulls went sideways."),
        ],
        "fixes": [
            ("Quit starting trash wipes by face-tanking Melee:", "All 3 deaths were to <strong>Melee</strong> (9:27 <strong>first death</strong> on the trash wipe, 11:01 trash wipe, 56:56 Drakkisath wipe; 71.7% wipe survival). Remember <strong>Blessing of Salvation is REMOVED in Forever</strong>—give Nvek a beat to grab threat and stay behind mobs so you don’t eat frontals or parry-haste!"),
            ("Put Paladin utility on the clock (0 dispels):", "<strong>0 dispels</strong>! Team up with Sirena on <strong>Cleanse</strong> (Magic, Poison, Disease), slap <strong>Blessing of Protection</strong> on Exige or healers when loose mobs chew on ’em, and use Forever’s <strong>20-minute Lay on Hands</strong> to keep Nvek standing!"),
            ("Bring potions & Healthstones—they’re cheaper than wiping:", "<strong>0 combat potions and 0 Healthstones</strong> across 110k taken! Grab Healthstones from Exige and carry unlimited-per-fight (2m CD) healing/offensive potions."),
            ("Keep Forever Ret mechanics tight:", "Since <strong>Judgement does not consume your Seal</strong> in Forever, keep Seals and <strong>Unsealed Wrath</strong> rolling smoothly without wasted GCDs, and aim for flat <strong>50 Hit / 65 Expertise</strong> ratings as you upgrade past ilvl 55."),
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
        "opener": "<strong>Lumbro Jack</strong> (Feral Druid 9/32/10, ilvl 60) prints gold on single-target bosses—<strong>#2 on General Drakkisath (271.5 DPS)</strong> and <strong>#3 on Rend and The Beast</strong>—but <strong>4 deaths (tied most)</strong>, sluggish <strong>31.54% active time</strong>, and <strong>0 curse dispels</strong> while Veil of Shadow ran wild made this auditor’s ears steam!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>507.6k damage</strong> (10.23% share, #6 overall, 135.6 DPS, <strong>31.54% active</strong>), 80.0k taken (5.97%, 21.4 DTPS, 22.50% mitigation), 4.2k healing, <strong>0 dispels</strong>, <strong>4 deaths (tied most)</strong> (72.1% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>6.8k damage</strong> (374.8 DPS) on the quick opener."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>19.2k damage</strong> (<strong>446.5 DPS · #3</strong>), outpacing both Paladins and Aludra."),
            ("The Beast (0:48 kill):", "<strong>26.3k damage</strong> (<strong>544.8 DPS · #3</strong>), demonstrating strong Cat single-target throughput."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>61.4k damage</strong> (<strong>271.5 DPS · #2</strong>, 16.37% share) and 17.1k taken. Died at 56:21 to Conflagration on the wipe."),
        ],
        "well": [
            ("Top-3 boss shredder when upright:", "Ripped up three of four bosses—<strong>#2 on General Drakkisath (61.4k / 271.5 DPS)</strong>, <strong>#3 on The Beast (544.8 DPS)</strong>, and <strong>#3 on Rend (446.5 DPS)</strong>. High-margin claws right there!"),
            ("Kept overall damage taken modest:", "Only ate <strong>80.0k total (5.97% share, 21.4 DTPS)</strong> across the spire—outside of four lethal spikes, your positioning kept healer overhead low."),
            ("Handy hybrid toolkit in reserve:", "Tossed 4.2k healing and brings Rebirth, OOC Revive, Mark of the Wild, and Faerie Fire to the cartel."),
        ],
        "fixes": [
            ("DECURSE Veil of Shadow—Sylvie can’t work two shifts (0 dispels):", "<strong>4 of 7 Veil of Shadow curses (-75% healing!)</strong> and 2 of 3 Curse of Thorns went untouched while Sylvie decursed alone! You’ve got <strong>Remove Curse</strong>—clear tanks and melee so healers stop lighting mana on fire!"),
            ("Slash those 4 deaths (tied highest repair bill):", "Four dirt naps (10:09 Melee trash wipe, 43:22 Fire Nova trash, 49:58 Melee trash, 56:21 Conflagration Drakkisath wipe). Step out of Fire Nova, watch trash threat, and slap Barkskin/Bear Form when Conflagration hits."),
            ("Drink potions IN FORM & slap weapon stones on your claws:", "<strong>0 combat potions and 0 Healthstones</strong>! In WoW Forever, <strong>potions and Healthstones work WITHOUT shifting out of Cat/Bear</strong>, AND <strong>Sharpening/Weightstones scale Feral damage</strong>—that’s free gold sitting on the table!"),
            ("Clock in faster—31.54% active time is leaving coin behind:", "Your boss numbers prove you belong near the top! Stay alive on trash, engage faster (baseline Feral Charge & Omen of Clarity; Cat only needs <strong>40 Hit / 65 Expertise</strong> in raids), and watch your full-run DPS skyrocket."),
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
        "opener": "<strong>Exige Grimshadow</strong> (Affliction Warlock 35/11/5, ilvl 52) squeezed gutsy boss DPS out of the group’s cheapest gear—<strong>210.7 DPS on Drakkisath</strong> and <strong>347.0 DPS on Rend</strong>—but eating <strong>120.2k damage (#3 highest!)</strong>, <strong>4 deaths (57.9% survival)</strong>, and handing out <strong>0 Healthstones</strong> nearly gave this goblin an ulcer!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>471.4k damage</strong> (9.50% share, #7 overall, 126.0 DPS, 33.90% active), <strong>120.2k taken</strong> (8.97% share, <strong>#3 highest in group</strong>, 32.1 DTPS, 11.52% mitigation), 9.9k self-healing (41.20% OH), <strong>4 deaths (tied most)</strong>, <strong>57.9% wipe survival (lowest)</strong>."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>3.4k damage</strong> (184.9 DPS)—short 16s burn limits Affliction DoT ramp."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>14.9k damage</strong> (<strong>347.0 DPS</strong>), ahead of both Paladins on Rend."),
            ("The Beast (0:48 kill):", "<strong>16.5k damage</strong> (<strong>343.0 DPS</strong>) with steady multi-DoT uptime."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>47.7k damage</strong> (<strong>210.7 DPS</strong>, 12.71% share) with only <strong>6.2k taken</strong>—great sustained damage on the longest boss fight, though caught by Cleave at 56:50 on the wipe."),
        ],
        "well": [
            ("Punched way above ilvl 52 on boss fights:", "Trailing the group average by 5.6 ilvls, you still delivered <strong>12.71% of Drakkisath boss damage (47.7k / 210.7 DPS)</strong> and beat both Ret Paladins on Rend (347.0 DPS). High yield on budget cloth!"),
            ("Text-book damage control on Drakkisath:", "Only soaked <strong>6.2k across 226.2s</strong> of Drakkisath combat—proving you can keep your robes spotless when spacing is disciplined."),
            ("Offset your own tab with self-sustain:", "Generated <strong>9.9k self-healing</strong> to cushion Life Tap and keep casting."),
        ],
        "fixes": [
            ("HAND OUT HEALTHSTONES & SOULSTONES (0 used raid-wide!):", "Twenty-seven deaths and <strong>ZERO Healthstones</strong>?! They’re FREE—literally conjured out of thin air—and share a separate 2m CD from combat potions in Forever! Pass ’em to all 10 players and keep <strong>Soulstone</strong> parked on Sjock or Sylvie!"),
            ("Stop paying #3-highest damage taken in cloth (120.2k / 4 deaths):", "A Warlock eating more damage than Rogues, Paladins, and Feral (with <strong>56.3k group Hellfire</strong> self-burn + 3 trash Melee deaths at 9:50, 33:15, 53:19 and Drakkisath Cleave at 56:50; <strong>57.9% survival</strong>) is a repair catastrophe! Let Nvek Thunder Clap before Hellfire/DoTs and stay out of Cleave arcs!"),
            ("Milk every copper out of WoW Forever Affliction:", "Drop <strong>Curse of the Elements</strong> (covers ALL magic schools in Forever; Curse of Shadows is gone) alongside a <strong>Bane</strong> (Agony/Doom don’t block Curses), channel <strong>Wrack</strong> for +100% DoT tick speed, and stack <strong>Spellstone + Wizard Oil</strong> (both stack in Forever!)."),
            ("Carry Mana/Healing Potions & chase Spell Hit:", "<strong>0 combat potions</strong> used—a few cheap pots save healer mana after Life Taps. Prioritize Spell Hit upgrades (toward 60 dungeon / 120 raid Hit rating) as you replace ilvl 52 pieces."),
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
        "opener": "<strong>Sjock Sparkypants</strong> (Restoration Shaman 0/10/41, ilvl 60) ran the tightest healing ledger in Blackrock Spire—<strong>#1 healer (615.3k / 164.4 HPS, 47.99% share)</strong> at a stingy <strong>33.44% overhealing</strong> (8.47% on Emberseer, 13.90% on Drakkisath!) plus <strong>2 interrupts</strong>—just stop stepping into melee swings and bring mana pots!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>615.3k effective healing</strong> (<strong>47.99% share, #1 healer</strong>, 164.4 HPS, <strong>33.44% OH</strong>, 55.91% active), 9.2k damage, 44.7k taken (3.33%, 11.9 DTPS), <strong>2 interrupts</strong>, <strong>3 deaths</strong> (72.2% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>13.7k healing</strong> (<strong>750.6 HPS · #1</strong>) at an exceptional <strong>8.47% overhealing</strong>."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>13.3k healing</strong> (<strong>308.8 HPS · #1</strong>, 49.37% OH), handling over two-thirds of boss healing."),
            ("The Beast (0:48 kill):", "<strong>25.0k healing</strong> (<strong>518.8 HPS · #1</strong>) with crisp <strong>20.82% overhealing</strong>."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>67.5k healing</strong> (298.6 HPS) at an outstanding <strong>13.90% overhealing</strong>; died at 56:22 (Melee) on the Drakkisath wipe."),
        ],
        "well": [
            ("Zero-waste mana accounting on the hardest bosses:", "Took <strong>#1 healer overall (615.3k)</strong> and #1 on Emberseer, Rend, and The Beast—keeping overhealing razor-thin at <strong>8.47% on Emberseer</strong>, <strong>13.90% on Drakkisath</strong>, and <strong>20.82% on The Beast</strong>. Pure goblin thrift!"),
            ("Zapped casts while keeping everyone upright:", "Snuck in <strong>2 Earth Shock interrupts</strong> while main-healing—the ONLY healer or caster to kick a single spell all night!"),
            ("Huge Forever totem dividend for the melee crew:", "Your <strong>Windfury/Flametongue Totems</strong> are 5-minute group buffs (1s totem GCD) in Forever that stack with melee poisons/stones/oils—supercharging Sorry, Aludra, and both Paladins for pennies!"),
        ],
        "fixes": [
            ("Stay out of melee range—all 3 deaths were physical slaps:", "10:23 Melee trash wipe, <strong>12:26 Shield Charge trash</strong>, and 56:22 Melee Drakkisath wipe (72.2% survival). Park at max range from chargers and loose guards, and yell for a Paladin <strong>Blessing of Protection</strong> the instant a mob eyeballs you!"),
            ("Stock Mana Potions, Runes & Healthstones (0 used):", "<strong>0 combat potions and 0 Healthstones</strong>! Pairing <strong>Water Shield</strong> + <strong>Mana Tide Totem</strong> (+25% mana in Forever) with unlimited-per-fight Mana Potions (2m CD) and Healthstones/Runes (separate 2m CD) keeps the healing bank solvent on ugly pulls."),
            ("Trim the Rend overheal fat (49.37% OH):", "Emberseer (8.47%) and Drakkisath (13.90%) were chef’s-kiss lean, but Rend saw nearly half your healing spill on the floor—ride <strong>Riptide</strong> (8s CD, +50% Chain Heal bonus in Forever) and downranked casts when damage is light."),
            ("Squeeze extra utility from 1-second totems:", "With Forever’s 1s totem GCD and 5m buff totems, keep <strong>Totemic Recall</strong>, <strong>Purge</strong>, Tremor/Earthbind, and <strong>Reincarnation</strong> ready so wipe recoveries don’t burn raid clock!"),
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
        "opener": "<strong>Sylvie Stormrider</strong> (Restoration Druid 5/0/46, ilvl 61) out-worked everyone at <strong>61.00% active time (#1 in group)</strong>, carried <strong>General Drakkisath (#1 healer at 76.3k / 337.2 HPS, 23.79% OH)</strong>, and did <strong>100% of the group’s decursing (4)</strong> with only 2 deaths—now let’s trim HoT overheal waste and draft Lumbro onto curse duty!",
        "per_boss": [
            ("Overall (All Encounters · 1:02:02):", "<strong>557.8k effective healing</strong> (43.51% share, 149.1 HPS, 53.57% OH, <strong>61.00% active — #1 in group</strong>), 4.3k damage, <strong>38.4k taken</strong> (2.86%, 10.3 DTPS — 2nd least), <strong>4 dispels</strong> (3 Veil of Shadow, 1 Curse of Thorns), <strong>2 deaths</strong> (72.6% wipe survival)."),
            ("Pyroguard Emberseer (1 wipe · 0:16 kill):", "<strong>13.3k healing</strong> (731.6 HPS, 30.72% OH), neck-and-neck with Sjock on the burst opener."),
            ("Warchief Rend Blackhand (0:42 kill):", "<strong>6.0k healing</strong> (139.7 HPS, <strong>62.91% OH</strong>) as light boss damage let HoTs tick on topped targets."),
            ("The Beast (0:48 kill):", "<strong>24.7k healing</strong> (512.8 HPS, <strong>26.98% OH</strong>), matching Sjock nearly 1-for-1."),
            ("General Drakkisath (1 wipe · 2:22 kill):", "<strong>76.3k healing</strong> (<strong>337.2 HPS · #1 healer</strong>) with a clean <strong>23.79% overhealing</strong>; died at 56:51 (Melee) on the wipe."),
        ],
        "well": [
            ("Carried the high-stakes Drakkisath shift:", "When the boss was swinging hardest, you stepped up to <strong>#1 healer (76.3k / 337.2 HPS)</strong> at a tight <strong>23.79% overhealing</strong>. Worth every gold piece on the contract!"),
            ("Literally the ONLY decurser in a 10-player group:", "Cleared <strong>3 Veil of Shadow</strong> (-75% healing!) and <strong>1 Curse of Thorns</strong> all by yourself while staying #1 in active uptime. Somebody buy this druid a Gadgetzan espresso!"),
            ("Ironclad uptime & bargain-basement damage taken:", "Led the entire roster at <strong>61.00% active time</strong> while taking the <strong>2nd least damage (38.4k, 10.3 DTPS)</strong> and dying only twice—both on full wipes (10:59 trash wipe, 56:51 Drakkisath wipe)."),
        ],
        "fixes": [
            ("Split the Veil of Shadow workload with Lumbro:", "You caught 3 of 7 <strong>Veil of Shadow</strong> curses and 1 of 3 Curse of Thorns solo, leaving <strong>4 Veil of Shadow undispelled</strong>! Put Lumbro (Feral Druid) on decurse co-duty so -75% healing debuffs vanish before tanks fold."),
            ("Stop splashing HoTs onto full health bars (53.57% overall / 62.91% Rend OH):", "I know <strong>Bloom is a passive proc</strong> in Forever when Rejuv/Regrowth expires naturally—I’m not fining you for Bloom! Just quit pre-blanketing Rejuv/Regrowth on topped targets during light fights, and plant your feet for <strong>Wild Growth</strong> (3s cast, can’t move unless paired with Nature’s Swiftness)."),
            ("Pack Mana Potions & Healthstones (0 used):", "<strong>0 combat potions and 0 Healthstones</strong>! Pairing <strong>Innervate</strong> with unlimited-per-fight Mana Potions (2m CD) and Healthstones/Runes (separate 2m CD) keeps your mana vault full during ugly spikes."),
            ("Leverage OOC Revive & combat Rebirth to save clock:", "Time is money—use Forever’s baseline <strong>Revive</strong> (OOC rez) between wipes and drop <strong>Rebirth</strong> (combat brez) on a fallen tank or healer during Drakkisath to turn near-wipes into cheap kills!"),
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
            <div class="ph-eyebrow">STEAMWHEEDLE CARTEL AUDIT · THE VERDANT FLAME · #{p['num']} OF 10</div>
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
          <span>Steamwheedle Cartel Audit · The Verdant Flame · UBRS (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL 6LyKMh4pxJ3vwB2t</span>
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
<title>Upper Blackrock Spire — Goblin Audit Edition · Sunday, Dec 20, 2026</title>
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
        <div class="cover-eyebrow">STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER (1.60.1)</div>
        <div class="cover-title">Upper Blackrock Spire — Goblin Ledger &amp; Player Audit · Sun, Dec 20, 2026</div>
        <div class="cover-sub">“Time is money, friend!” &nbsp;·&nbsp; 4/4 Bosses Paid Out (6 Pulls: 4 Kills, 2 Wipes) &nbsp;·&nbsp; 1h 02m 02s on the Clock &nbsp;·&nbsp; Avg ilvl 57.56 &nbsp;·&nbsp; WCL 6LyKMh4pxJ3vwB2t</div>
      </div>

      <div class="summary-grid">
        <div class="stat-card accent-green">
          <div class="stat-label">Boss Payout</div>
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
          <div class="stat-label">Repair Bill &amp; Pots</div>
          <div class="stat-val">27 Deaths</div>
          <div class="stat-sub">0 combat pots · 0 healthstones!</div>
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
          <div class="enc-desc">Pull 40 cheap one-shot (42.9s). <strong>138.2k dmg</strong> (3,220.4 DPS), 19.9k heal, 23.6k taken.</div>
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

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>10-Player Cartel Payroll &amp; Performance Ledger (All Encounters · 3,742.0s Logged)</div>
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
        Audited Ledger: Warcraft Logs Forever report 6LyKMh4pxJ3vwB2t ("verdant UBRS", Sun Dec 20, 2026, 6:50 PM, uploaded by StoneMonkeyKing). Covers all logged encounters incl. trash (3,742.0s; 4.96m dmg, 1.28m heal, 1.34m taken, 70.02% mitigated). Lord Valthalak wasn’t pulled. WCL doesn’t print Parse % for UBRS—so no cooked books here!
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Three Cartel Auditor Takeaways (Fix These Before Next Raid!)</div>
      <div class="takeaways-grid">
        <div class="takeaway-card tk-red">
          <div class="tk-num">Audit Finding 1 · Copper-Pinching</div>
          <div class="tk-title">0 Combat Potions &amp; 0 Healthstones?!</div>
          <div class="tk-body">Sixty-two minutes, <strong>27 repair bills</strong>, and NOT ONE potion or Healthstone! WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for <strong>Healthstones / Runes / Thistle Tea</strong>. Even a Booty Bay miser drinks a pot to avoid a wipe!</div>
        </div>
        <div class="takeaway-card">
          <div class="tk-num">Audit Finding 2 · Unpaid Utility</div>
          <div class="tk-title">4 of 7 Veil of Shadow Missed &amp; Lopsided Kicks</div>
          <div class="tk-body">Sylvie worked overtime handling <strong>all 4 curse dispels</strong> solo (3/7 Veil of Shadow, 1/3 Curse of Thorns) while Lumbro and both Paladins logged <strong>0 dispels</strong>. Sorry (12) and Aludra (6) did 18 of 21 kicks—everybody else, earn your copper!</div>
        </div>
        <div class="takeaway-card tk-navy">
          <div class="tk-num">Audit Finding 3 · Repair-Bill Bleed</div>
          <div class="tk-title">16 of 27 Deaths to Melee &amp; Guard Chaos</div>
          <div class="tk-body">Melee dealt <strong>663.9k (49.56% of damage taken)</strong> and 16 killing blows. On Drakkisath, Aludra soaked <strong>61.6k</strong> (more than tank Nvek’s 57.3k!). With <strong>no Salvation in Forever</strong>, crisp opener threat and guard calls keep our gold in our pockets.</div>
        </div>
      </div>

      <footer class="page-footer">
        <span>Steamwheedle Cartel Audit · The Verdant Flame · UBRS (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL 6LyKMh4pxJ3vwB2t</span>
        <span>Page 1 of 11</span>
      </footer>
    </div>
  </section>

  {player_pages_html}

</body>
</html>
"""

html_path = "/workspace/ubrs-2026-12-20-player-reports-goblin.html"
pdf_path = "/workspace/ubrs-2026-12-20-player-reports-goblin.pdf"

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
