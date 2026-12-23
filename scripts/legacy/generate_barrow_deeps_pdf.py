import os
import subprocess

# Roster summary table rows (Page 1) — Strictly Elder Tangleclaw + Khalith & Arrax (10 pulls, 1,908.85s)
roster_rows = [
    ("1. Aludra Vashai", "Prot Warrior (11/8/32)", "TANK", "61", "185.1 DPS / 403.0 DTPS", "19", "83.7%", "769.3k", "0", "9"),
    ("2. Nvek Josben", "Prot / Fury Warrior", "TANK / MELEE", "57–58", "160.1 DPS / 99.0 DTPS", "6", "80.8%", "189.0k", "0", "9"),
    ("3. Gördan Cole", "Combat / Sub Rogue", "MELEE", "60", "303.4 DPS", "13", "67.1%", "109.7k", "0", "10"),
    ("4. Sorry Apslar", "Combat Rogue (17/34/0)", "MELEE", "55", "300.9 DPS", "8", "86.9%", "142.9k", "2", "10"),
    ("5. Kaze Moonstalker", "BM Hunter (31/20/0)", "RANGED", "63", "421.6 DPS (incl. pet)", "55", "88.9%", "166.1k", "0", "12"),
    ("6. Moorgun Freeman", "MM Hunter (7/39/5)", "RANGED", "61", "310.3 DPS (incl. pet)", "18", "87.5%", "144.1k", "0", "13"),
    ("7. Lumbro Jack", "Feral Druid (9/32/10)", "MELEE", "60", "290.6 DPS / 20.0 HPS", "29", "78.6%", "136.0k", "27", "9"),
    ("8. Daemon Grimveil", "Arcane / Frost Mage", "RANGED", "59–60", "283.5 DPS", "19", "73.9%", "117.0k", "4", "9"),
    ("9. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "59–60", "408.6 HPS (19.7% OH)", "27", "—", "158.1k", "64", "9"),
    ("10. Pill Papa", "Holy Priest (22/29/0)", "HEALER", "47–48", "367.1 HPS (9.8% OH)", "17", "—", "152.1k", "0*", "9"),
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
        "name": "Aludra Vashai",
        "spec": "Protection Warrior (11/8/32)",
        "ilvl": "ilvl 61",
        "role": "TANK",
        "kpis": [
            ("Damage Taken", "769.3k", "403.0 DTPS · 36.9% share"),
            ("Boss DPS", "185.1", "353.3k dmg · 19 WCL parse"),
            ("Active Time", "83.66%", "60.3% WCL mitigation"),
            ("Deaths", "9", "0 on Elder · 9 on Khalith"),
        ],
        "opener": "<strong>Aludra Vashai</strong> (Protection Warrior 11/8/32, ilvl 61) anchored the entire raid—absorbing <strong>36.9% of all raid damage taken</strong> across Elder and Khalith with 60.3% WCL mitigation and a spotless 0-death Elder Tangleclaw kill—with four clear tanking upgrades to carry the raid through Khalith’s final 25%.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>769,272 taken</strong> (36.91% raid share, <strong>403.0 DTPS</strong>; 60.32% WCL mitigation), <strong>353,338 damage</strong> (351,298 boss, 185.1 DPS; 19 WCL parse, 83.66% active), 12,775 self-healing, <strong>9 deaths</strong> (0 dispels)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>81,545 taken</strong> (Elder melee 73,889 / 85 hits, rumbler melee 4,233 / 44, Flame Nova 3,423 / 7), <strong>65,215 damage</strong> (63,175 boss / 96.9%, 251.2 DPS), <strong>0 deaths</strong>. Casts: Shield Block 42, Shield Slam 29, Thunder Clap 27, Sunder Armor 23, Last Stand 1, Shield Wall 1."),
            ("Khalith & Arrax (9 wipes):", "<strong>687,727 taken</strong> across 9 pulls (peaks: 119.0k on #6, 118.3k on #5, 114.7k on #7), <strong>288,123 boss damage</strong> (peaks 56.0k #5, 55.4k #6), 9 deaths (7 melee, 2 Dreadful Pierce). Pull #6 WCL: <strong>122.1k taken</strong> (475.6 DTPS, 59.47% mit.; Melee 71.0k, Pierce 28.9k / 10 hits, Blight 22.3k), Heroic Strike 81, Sunder 38 (<strong>95.95%</strong>), Shield Block 35 (<strong>55.97%</strong>), Revenge 35, Shield Slam 29, Thunder Clap 16 (<strong>93.18%</strong>), Demo Shout 4 (<strong>49.57%</strong>), Battle Shout 1 (<strong>46.41%</strong>), Healing Potion 2, Last Stand 1."),
        ],
        "well": [
            ("High-tempo tanking on Khalith’s deepest pulls:", "On Pull #6 WCL, maintained <strong>95.95% Sunder Armor</strong> (38 casts), <strong>93.18% Thunder Clap</strong> (16 casts), and <strong>55.97% Shield Block</strong> (35 casts), alongside <strong>81 Heroic Strikes</strong>, <strong>35 Revenges</strong>, and <strong>29 Shield Slams</strong>."),
            ("Text-book Elder Tangleclaw tanking (0 deaths):", "Took every single boss melee swing (85 hits, 73,889) while holding one clean spot (17.0s–252.2s), rolling <strong>42 Shield Blocks</strong>, <strong>27 Thunder Claps</strong>, <strong>Last Stand</strong>, and <strong>Shield Wall</strong> with full consumables."),
            ("Smart defensive & potion usage on progression:", "Popped <strong>Last Stand</strong> on Khalith #3–#9 (twice on #5), used <strong>Shield Wall</strong> on #5 and #7 (respecting its 15-minute WoW Forever cooldown—so it was legitimately on CD for #6 and #8), and drank <strong>2 Healing Potions</strong> on #5/#6."),
            ("Strong baseline consumable discipline:", "Kept <strong>Flask of the Titans</strong> active across every pull snapshot and entered Elder with a full tank buff suite (Phalanx, Brute Force, Mongoose, Gift of Arthas, Troll’s Blood, Thorium Shield Spike)."),
        ],
        "fixes": [
            ("Push Demoralizing Shout & Battle Shout toward 100%:", "On Khalith #6 WCL, <strong>Demo Shout was only 49.57% uptime</strong> (4 casts) and <strong>Battle Shout was 46.41%</strong> (1 cast). Arrax’s melee accounted for 71.0k on that pull alone—refreshing Demo Shout every 30s directly softens tank spike damage and eases healer mana."),
            ("Add Greater Stoneshield Potions & refresh Brute Force / Gift of Arthas:", "Both <strong>Gift of Arthas</strong> and <strong>Elixir of Brute Force</strong> dropped off by Khalith #5, and <strong>0 Stoneshield Potions</strong> were used all night. Because WoW Forever allows <strong>unlimited potions per fight (2m CD)</strong>, popping Greater Stoneshield on Arrax’s melee/Dreadful Pierce windows adds major armor mitigation."),
            ("Coordinate Khalith Fixate handoffs with Nvek & use Last Stand early:", "Last Stand went unused on #1; on #8 moving after a 106.1s Fixate led to a 150.8s death and Dreadful Pierce on Gördan 2.1s later (and Fixate hit you 3× on #9 before a 117.1s first death). Call Fixates immediately so Nvek can Defensive-Stance Taunt Arrax while you kite Khalith."),
            ("Maximize Shield Block on Pierce/melee spikes & upgrade sub-65 slots:", "11 of 16 inspected slots are under ilvl 65 (hands 55, neck 56; GearScore 738). Pressing Shield Block right on CD pushes Crushing Blows off the 102.4% table, and remember Pill’s <strong>Power Word: Shield is 100% Rage-safe</strong> in WoW Forever—call for shields before Dreadful Pierce."),
        ],
    },
    {
        "num": 2,
        "name": "Nvek Josben",
        "spec": "Warrior — Prot (8/9/34) / Fury (19/32/0)",
        "ilvl": "ilvl 57–58",
        "role": "TANK / MELEE",
        "kpis": [
            ("Boss DPS", "160.1", "305.5k dmg · 6 WCL parse"),
            ("Damage Taken", "189.0k", "99.0 DTPS · 18.1% WCL mit."),
            ("Self-Healing", "30.3k", "15.9 HPS · 3rd in raid"),
            ("Active / Deaths", "80.82%", "9 deaths · 0 dispels"),
        ],
        "opener": "<strong>Nvek Josben</strong> (Prot 8/9/34 ilvl 57 / Fury 19/32/0 ilvl 58) delivered a clutch off-tank performance on Elder Tangleclaw and contributed steady Khalith slows, but staying in Berserker Stance with zero emergency Arrax Taunts on Khalith wipes and low Hit/Expertise left major value on the table.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>305,518 damage</strong> (281,498 boss, 160.1 DPS; 6 WCL parse, 80.82% active), <strong>189,028 taken</strong> (99.0 DTPS; 18.07% WCL mitigation), <strong>30,317 self-healing</strong> (15.9 HPS — 3rd in raid), <strong>9 deaths</strong> (0 dispels)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>41,489 damage</strong> (20,079 boss, 21,410 adds, 159.8 DPS), <strong>12,936 taken</strong> (rumbler melee 10,518 / 111 hits, Flame Nova 2,418 / 6; 0 Elder melee), <strong>0 deaths</strong>. Defensive Stance: Shield Block 21, Taunt 1, Challenging Shout 1, Last Stand 1, Shield Wall 1, Greater Stoneshield 1."),
            ("Khalith & Arrax (9 wipes):", "<strong>261,419 boss damage</strong> across 9 pulls (peaks: 55.6k #5 [208.0 DPS], 46.5k #7, 45.3k #6), 9 deaths (7 melee, 1 Blight, 1 unknown). Pull #5: Berserker Stance, Bloodthirst 20, Whirlwind 19, Cleave 17, Death Wish 2, Hamstring 3; <strong>30,999 taken</strong> (30,005 Blight / 52 hits — highest in raid); <strong>59 MISS</strong> on #5, <strong>52 MISS</strong> on #7."),
        ],
        "well": [
            ("Locked down Elder Tangleclaw’s adds cleanly:", "Stayed in <strong>Defensive Stance</strong> on the Raging Rumblers, absorbing <strong>111 melee hits (10,518)</strong> while pressing <strong>Shield Block (21)</strong>, <strong>Challenging Shout</strong>, <strong>Last Stand</strong>, <strong>Shield Wall</strong>, and a <strong>Greater Stoneshield Potion</strong>."),
            ("Consistent Khalith slow support:", "Applied <strong>Hamstring</strong> across Khalith pulls—including <strong>23 casts on #3</strong>, 8 on #6, 5 on #7, and 4 on #2—helping keep untankable Khalith slowed during Fixate chases."),
            ("Strong Flask uptime & self-sustain:", "Maintained <strong>Flask of the Titans</strong> across Elder and Khalith snapshots and ranked <strong>3rd in raid healing</strong> (30.3k) via self-healing plus a Healing Potion on Khalith #5."),
            ("Steady Berserker ramp on Khalith’s deepest pulls:", "Ramped up cleanly on the 4-minute progression pulls—delivering <strong>55,557 on #5 (208.0 DPS)</strong>, <strong>45,294 on #6</strong>, and <strong>46,520 on #7</strong> with Bloodthirst, Whirlwind, and Death Wish."),
        ],
        "fixes": [
            ("Swap to Defensive Stance & Taunt Arrax when Aludra dies or gets Fixated:", "Cast <strong>0 Taunts</strong> and <strong>0 Shield Blocks</strong> across all 9 Khalith wipes. Because <strong>Tactical Mastery is baseline</strong> in WoW Forever (keep 10 Rage on stance swap), macroing Defensive Stance + Shield + Taunt lets you instantly cover Arrax when Aludra falls or has to kite a Fixate."),
            ("Target WoW Forever Hit Rating & Expertise Rating (6 parse, 59/52 misses):", "Logged <strong>59 misses on #5</strong> and <strong>52 misses on #7</strong> (160.1 DPS, 6 WCL parse). WoW Forever uses flat ratings (<strong>10 = 1%</strong>): prioritize <strong>80 Hit Rating (8% special)</strong> toward <strong>270 DW white cap</strong> and <strong>65 Expertise Rating (6.5% dodge cap behind)</strong> alongside tight Bloodthirst/Whirlwind uptime."),
            ("Coordinate Blight cleanses & carry Potent/Powerful Anti-Venom:", "Took the <strong>highest Ruinous Blight damage in the raid</strong> on #5 (30,005 / 52 hits) and #6 (28,289 / 54), and was never dispelled on #1, #8, or #9. Carry First Aid <strong>Potent/Powerful Anti-Venom</strong> or <strong>Potion of Poison Cleansing</strong> and call high stacks."),
            ("Tighten Elder rumbler pickup & burst Earth Totem / Crushing Waters:", "Raging Rumblers still hit Sylvie 17 times (4,643) and Pill 4 times (1,052). Snap loose rumblers off healers immediately—and remember all Rumblers despawn the instant the <strong>Earth Totem</strong> dies (priority: Fire → Wind → Water → Earth, with instant override for Crushing Waters bubbles on tanks/healers)."),
        ],
    },
    {
        "num": 3,
        "name": "Gördan Cole",
        "spec": "Rogue — Combat / Subtlety (Death Mark)",
        "ilvl": "ilvl 60",
        "role": "MELEE",
        "kpis": [
            ("Boss DPS", "303.4", "579.1k dmg · 13 WCL parse"),
            ("Active Time", "67.05%", "736 WCL casts · 22.1 CPM"),
            ("Damage Taken", "109.7k", "57.5 DTPS · lowest in raid"),
            ("Deaths", "10", "0 on Elder · 10 on Khalith"),
        ],
        "opener": "<strong>Gördan Cole</strong> (Rogue — Combat / Subtlety Death Mark, ilvl 60) led all non-pet players in total damage (579.1k across Elder + Khalith), took the least damage of any raider, and posted the single highest boss-damage pull of the night on Khalith #8—making uptime, Slice and Dice, and pre-pull prep massive, easy DPS wins.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>579,069 damage</strong> (515,665 boss, <strong>303.4 DPS</strong>; 13 WCL parse, <strong>67.05% active</strong>, 736 WCL casts / 22.1 CPM), 9,078 self-healing, <strong>109,744 taken</strong> (57.5 DTPS — lowest in raid; Ruinous Blight 104.6k / 75.5% WCL), <strong>10 deaths</strong> (0 dispels)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>120,006 damage</strong> (<strong>462.3 DPS</strong>, 12 WCL parse; 63,480 boss [52.9%], 56,526 totems/adds [47.1%]), <strong>4,554 taken</strong> (Flame Nova 3,420 / 7, rumbler 1,134 / 4), <strong>0 deaths</strong>. Sinister Strike 82, Eviscerate 14, Slice and Dice 11, Blade Flurry 2."),
            ("Khalith & Arrax (9 wipes):", "<strong>452,185 boss damage</strong> across 8 active pulls (<strong>0 dmg on #5</strong>—drinking elixirs away from raid, died at 76.4s). Monster finish: <strong>82,304 on #7</strong>, <strong>89,929 on #8</strong> (<strong>466.1 DPS</strong>, 20 WCL parse, 86.23% active — Death Mark 21.7k, Melee 19.3k, Rupture 12.0k, Garrote 9.7k, Sinister Strike 9.4k; 100% on Arrax, 0 on Khalith), and <strong>81,947 on #9</strong> (496.0 DPS)."),
        ],
        "well": [
            ("Top non-pet damage & explosive late-night ceiling:", "Led the entire raid on Elder Tangleclaw (<strong>120.0k / 462.3 DPS</strong>) and posted the two highest DPS pulls on Khalith—<strong>#8 (89.9k / 466.1 DPS)</strong> and <strong>#9 (81.9k / 496.0 DPS)</strong>—proving your Death Mark / bleed build slaps when active."),
            ("Elite consumable preparation (when pre-pulled):", "Maintained <strong>100% Flask of the Titans</strong>, <strong>87.17% Well Fed</strong>, <strong>70.49% Winterfall Firewater</strong>, <strong>66.04% Elixir of the Mongoose</strong>, and <strong>55.83% Juju Power</strong>, with double Crusader + Sharpened +8 weapons."),
            ("Best damage avoidance in the raid:", "Took the <strong>least total damage in the raid</strong> (109.7k / 57.5 DTPS) and actively used defensive utility: <strong>Evasion (8)</strong>, <strong>Sprint (9)</strong>, <strong>Feint (5)</strong>, <strong>Vanish (3)</strong>, <strong>Nature Protection (2)</strong>, and <strong>Healing Potions (2)</strong>."),
            ("Strong Elder target switching:", "Split damage cleanly on Elder (52.9% boss / 47.1% totems & adds) while taking zero Chain Lightning hits."),
        ],
        "fixes": [
            ("Never miss a pull buffing elixirs & boost active time (67.05%):", "On Khalith #5 (a 26.1% wipe), drinking Mongoose and Firewater after pull start caused <strong>0 damage</strong> and a 76.4s Blight death away from the raid—costing ~70k–80k damage that could have killed the boss. Pre-buff before countdown and stay on-target (67.05% active is lowest in the raid)."),
            ("Fix Slice and Dice uptime (33.02%) & roll CDs + Thistle Tea:", "<strong>Slice and Dice was only 33.02% uptime</strong> (35 casts), <strong>Blade Flurry 7</strong> (5.25% — cleaves <strong>Shank</strong> too in Forever!), <strong>Adrenaline Rush 4</strong> (3.00%), and <strong>0 Thistle Tea</strong> (shares a 2m CD with Runes/Healthstones, NOT potions!). Keep weaving Shank for Energy and roll SnD/AR/BF on CD."),
            ("Run Crippling Poison (stacks with Stones!) & respect the spider split:", "Logged <strong>0 Crippling Poison</strong> and <strong>0 armor enchants</strong>; on #8, 100% of damage hit Arrax (0 on Khalith), skewing the split to 49.1%/27.8%. In WoW Forever, <strong>Poisons stack with Sharpening Stones</strong>—keep +8 stones AND apply Crippling Poison to slow Khalith’s Fixates, enchant armor, and kill Arrax (463k) + Khalith (309k) together."),
            ("Carry Potent/Powerful Anti-Venom & stop mid-pull Blight deaths:", "Ruinous Blight caused <strong>75.53% (104.6k WCL) of your damage taken</strong> with <strong>0 self-dispels</strong>—killing you early at 135.5s on #6 (dead 121s) and twice on #7 (157.7s and 180.5s after a Rebirth). Pack First Aid <strong>Potent/Powerful Anti-Venom</strong> for every 25s Blight wave."),
        ],
    },
    {
        "num": 4,
        "name": "Sorry Apslar",
        "spec": "Combat Rogue (17/34/0)",
        "ilvl": "ilvl 55",
        "role": "MELEE",
        "kpis": [
            ("Boss DPS", "300.9", "574.4k dmg · 8 WCL parse"),
            ("Active Time", "86.86%", "#1 melee uptime in raid"),
            ("Damage Taken", "142.9k", "74.9 DTPS · 8.4k self-heal"),
            ("Dispels / Deaths", "2 / 10", "0 on Elder · 10 on Khalith"),
        ],
        "opener": "<strong>Sorry Apslar</strong> (Combat Rogue 17/34/0, ilvl 55) delivered rock-solid consistency—86.86% active time, #1 non-pet boss damage across Elder and Khalith (518.4k), and reliable 73k–80k Khalith pulls—while SnD uptime, Crippling Poison, and lvl 60 poison-cleanse consumables are clear upgrades.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>574,429 damage</strong> (<strong>518,380 boss — #1 in raid</strong>, <strong>300.9 DPS</strong>; 8 WCL parse, <strong>86.86% active</strong>), 8,426 self-healing, <strong>142,883 taken</strong> (74.9 DTPS), <strong>10 deaths</strong> (0 on Elder, 10 on Khalith — died twice on #6), 2 self-dispels."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>116,253 damage</strong> (<strong>64,148 boss — #1 in raid</strong>, 52,105 adds, <strong>447.8 DPS</strong>), 5,449 taken (Flame Nova 3,141 / 7, rumbler 2,308 / 8), <strong>0 deaths</strong>. Sinister Strike 70, Eviscerate 25, Shank 22, Slice and Dice 8, Blade Flurry 2, Dense Dynamite 2."),
            ("Khalith & Arrax (9 wipes):", "<strong>454,232 boss damage</strong> across 9 pulls—#1 consistent melee across the core progression pulls (<strong>77,224 on #5</strong> [289.1 DPS], <strong>73,930 on #6</strong> [287.9 DPS], <strong>80,227 on #7</strong> [315.9 DPS]). Pull #5: Melee 31.8k, Sinister Strike 20.5k, Eviscerate 11.1k, Deadly Poison IV 9.6k, Shank 18, SnD 10; 10 Khalith deaths (died twice on #6)."),
        ],
        "well": [
            ("Relentless uptime & #1 non-pet boss damage (86.86% active):", "Led the entire raid in direct boss damage across Elder + Khalith (<strong>518,380</strong>), including <strong>#1 boss damage on Elder (64,148)</strong> and rock-steady Khalith progression (#5: 77.2k, #6: 73.9k, #7: 80.2k)."),
            ("Good Forever utility & consumable habits:", "Popped a <strong>Healing Potion</strong> on Khalith #5, tossed <strong>2 Dense Dynamites</strong> on Elder, wove <strong>Shank</strong> (22 on Elder, 18 on #5) for off-hand Energy generation, and used <strong>2 Expose Armors</strong> on #8 (which <strong>stack cleanly with Sunder Armor</strong> in WoW Forever!)."),
            ("Clean Elder mechanics & zero Chain Lightning:", "Took <strong>0 Chain Lightning hits</strong> on Elder Tangleclaw while contributing 52.1k single-target totem/add damage."),
            ("Punched well above ilvl 55:", "Despite having the lowest DPS gear score in the raid (<strong>ilvl 55</strong> vs. raid avg 58.4), out-damaged higher-geared teammates in direct boss damage."),
        ],
        "fixes": [
            ("Keep Slice and Dice near 100% & hit Combat rating caps (8 parse):", "Cast only <strong>8 Slice and Dices on Elder</strong> (4:20 fight) and <strong>5 on Khalith #8</strong>, with 36 misses on #5. Target WoW Forever’s <strong>50 Hit Rating (5%)</strong> and <strong>45 Expertise Rating (4.5% Combat)</strong>, prioritize SnD uptime, and add <strong>Thistle Tea</strong> (2m CD separate from potions)."),
            ("Run Crippling Poison on Khalith (stacks with Weapon Stones!):", "Logged <strong>0 Crippling Poison</strong> across all 9 Khalith wipes and had no Instant Poison VI on #5. Because <strong>Poisons stack with Sharpening/Weightstones</strong> in WoW Forever, applying Crippling Poison keeps Khalith slowed during Fixates without giving up weapon stones."),
            ("Upgrade self-cleanses to Potent/Powerful Anti-Venom or Elixir of Poison Resistance:", "Your 2 self-dispels came from a ≤level 35 item that does not reliably clear level 60 Ruinous Blight (died early at 98.3s on #6 and died to Blight on #1, #5, #7, #9). Switch to First Aid <strong>Potent/Powerful Anti-Venom</strong>, <strong>Potion of Poison Cleansing</strong>, or <strong>Elixir of Poison Resistance</strong>."),
            ("Upgrade ilvl 55 slots & leverage unlimited 2m combat potions:", "Upgrading sub-55 slots and weaving <strong>Major Frenzy / Nature Protection / Healing Potions</strong> (unlimited on a 2m CD in WoW Forever) alongside Flask of Natural Precision will rapidly lift your parse."),
        ],
    },
    {
        "num": 5,
        "name": "Kaze Moonstalker",
        "spec": "Beast Mastery Hunter (31/20/0)",
        "ilvl": "ilvl 63",
        "role": "RANGED",
        "kpis": [
            ("Boss DPS", "421.6", "804.9k dmg · 18.7% share"),
            ("WCL Parse", "55", "Highest parse in raid"),
            ("Active Time", "88.92%", "#1 active time in raid"),
            ("Deaths", "12", "0 on Elder · 12 on Khalith"),
        ],
        "opener": "<strong>Kaze Moonstalker</strong> (Beast Mastery Hunter 31/20/0, ilvl 63) carried the raid’s overall DPS meter—leading with <strong>804.9k combined damage (421.6 DPS, 55 WCL parse, 88.92% active)</strong> and massive pet output—while early Arrax aggro, mid-pull deaths, and Elder spread positioning are your cleanest fixes.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>804,857 combined damage</strong> (496,121 player [469,558 boss] + <strong>308,736 pet</strong> = <strong>18.68% raid share</strong>, <strong>421.6 DPS</strong>; <strong>55 WCL parse</strong>, <strong>88.92% active</strong>), 4,298 self-healing, <strong>166,131 taken</strong> (2nd-highest behind Aludra), <strong>12 deaths</strong> (0 on Elder, 12 on Khalith), 0 dispels."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>80,111 player</strong> (55,307 boss, 24,804 adds, 308.6 DPS) + <strong>15,673 pet</strong> (229 hits) = 95,784 total, 10,244 taken (Chain Lightning 6,545 / 4, Flame Nova 3,699 / 7), <strong>0 deaths</strong>. Auto Shot 43.7k, Aimed Shot 16.4k (19), Summon Hawk 25."),
            ("Khalith & Arrax (9 wipes):", "<strong>414,251 player boss</strong> + <strong>293,063 pet</strong> = <strong>707,314 combined</strong> across 9 pulls! Monster peaks: #5 (71.1k + 48.1k pet), #6 (<strong>79.3k + 50.7k pet = 130.0k</strong>), #7 (<strong>70.1k + 52.6k pet = 122.6k</strong>). 12 deaths (6 Blight, 3 Pierce, 3 melee; twice on #4, #5, #8). In-combat Frost Trap on #5 (4), #6 (1), #7 (3), #9 (1)."),
        ],
        "well": [
            ("Undisputed raid DPS & uptime leader:", "Led the entire raid in total damage (<strong>804.9k / 18.68% share</strong>), DPS (<strong>421.6</strong>), WCL parse (<strong>55</strong>), and active time (<strong>88.92%</strong>)—nearly 36% ahead of the next closest DPS."),
            ("Huge BM pet throughput on Khalith:", "Your pet alone dealt <strong>308,736 damage</strong> across Elder + Khalith—peaking at <strong>52,567 on Khalith #7</strong> and <strong>50,736 on #6</strong>—paired with 25 Summon Hawks on Elder and 24 on #5."),
            ("Consistent in-combat Frost Trap & utility support:", "Leveraged WoW Forever’s <strong>in-combat traps (30s shared CD)</strong> across Khalith progression (#5: 4, #6: 1, #7: 3, #9: 1), used <strong>Healing Potions</strong> on #1 and #5 (+ Demonic Rune), and brought Trueshot Aura."),
            ("Strong Elder Tangleclaw execution:", "Contributed 24.8k single-target totem/add damage alongside 55.3k boss damage and survived the entire 4:20 kill cleanly with 0 deaths."),
        ],
        "fixes": [
            ("Give Aludra pull threat & use Feign Death for Arrax aggro (0 FD logged):", "On Khalith #4, you died at <strong>13.5s to a 5,064 Dreadful Pierce</strong> (single-target tank buster on Arrax’s threat target) after pulling early aggro, and took <strong>166.1k damage</strong> (highest non-tank) with <strong>0 Feign Deaths</strong>. Use Feign Death to drop Arrax threat (note: FD does <strong>not</strong> drop Khalith’s Fixate)."),
            ("Eliminate mid-pull double deaths & pre-buff Nature Protection (12 deaths):", "Died twice on Khalith #4, #5, and #8, and alone lacked <strong>Nature Protection</strong> at pull on #7 (dying to Dreadful Pierce at 232.9s after Aludra fell). Pre-buff Nature Prot before every pull and watch Arrax threat when MT drops."),
            ("Coordinate Aspect of the Wild vs. Aspect of the Hawk with Moorgun:", "Running <strong>Aspect of the Wild</strong> on Khalith is a valid survivability call against Ruinous Blight (60% Nature damage)—just avoid duplicating it in the same party so one Hunter stays in <strong>Aspect of the Hawk</strong> for full AP."),
            ("Spread 8–10 yd on Elder Chain Lightning & pack Anti-Venom for Blight:", "Took <strong>6,545 from 4 Chain Lightnings</strong> on Elder (uninterruptible—spreading 8–10 yd is the only counterplay) and <strong>24,706 Blight (59 hits) with 0 cleanses</strong> on #5 before dying at 260.9s. Pack First Aid <strong>Potent/Powerful Anti-Venom</strong>."),
        ],
    },
    {
        "num": 6,
        "name": "Moorgun Freeman",
        "spec": "Marksmanship Hunter (7/39/5)",
        "ilvl": "ilvl 61",
        "role": "RANGED",
        "kpis": [
            ("Boss DPS", "310.3", "592.3k dmg · 13.8% share"),
            ("WCL Parse", "18", "87.47% active (#2 in raid)"),
            ("Damage Taken", "144.1k", "75.5 DTPS · 0 self-heal"),
            ("Deaths", "13", "0 on Elder · 13 on Khalith"),
        ],
        "opener": "<strong>Moorgun Freeman</strong> (Marksmanship Hunter 7/39/5, ilvl 61) ranked #2 in raid damage (592.3k / 13.75% share) with 87.47% active time and strong early Khalith leadership, while cutting 13 Khalith deaths, dropping Aspect of the Pack on pull, and adding 2m defensive potions will sharpen your night.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>592,304 combined damage</strong> (481,749 player [457,317 boss] + <strong>110,555 pet</strong> = <strong>13.75% raid share</strong>, <strong>310.3 DPS</strong>; 18 WCL parse, <strong>87.47% active</strong>), 0 self-healing, <strong>144,101 taken</strong> (75.5 DTPS), <strong>13 deaths</strong> (0 on Elder, 13 on Khalith), 0 dispels."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>71,584 player</strong> (51,623 boss, 19,961 adds, 275.8 DPS; 0 pet dmg), 8,730 taken (Flame Nova 3,444 / 7, Chain Lightning 3,226 / 2, Crushing Waters 2,060 / 4), <strong>0 deaths</strong>. Auto Shot 35.1k, Arcane Shot 12.6k, Aimed Shot 11.4k, Sniper Shot 4.0k, Hunter’s Mark 6."),
            ("Khalith & Arrax (9 wipes):", "<strong>405,694 player boss</strong> + <strong>110,555 pet</strong> = <strong>516,249 combined</strong> across 9 pulls. Topped raid boss damage on #1 (24.9k) and #2 (38.5k), peaked at <strong>67.7k + 22.6k pet on #5</strong> (0 pet dmg on #7). 13 deaths (6 melee, 5 Blight, 1 Pierce, 1 unknown; twice on #2, #3, #8, #9)."),
        ],
        "well": [
            ("#2 overall raid damage & #2 active time:", "Finished second in raid damage (<strong>592.3k / 13.75%</strong>) with <strong>87.47% active time</strong>, carrying the opener on Khalith #1 (24.9k) and #2 (38.5k) and peaking at 90.3k combined on #5."),
            ("Strong in-combat trap & Khalith slow utility:", "Consistently supported Fixate kiting using WoW Forever’s <strong>in-combat traps (30s CD)</strong>—<strong>Frost Traps</strong> (#3: 3, #5: 3, #6: 2), <strong>Freezing Trap</strong> (#7), and <strong>Concussive Shot</strong> (#5: 1, #9: 4)—plus 6 Hunter’s Marks on Elder."),
            ("Cleanest Elder Chain Lightning positioning among ranged/healers:", "Took only <strong>2 Chain Lightning hits (3,226)</strong> on Elder Tangleclaw—the lowest Chain Lightning damage taken among all ranged DPS and healers."),
            ("Consistent Flask prep across Elder & Khalith:", "Maintained <strong>Flask of the Titans</strong> across Elder, Khalith #1, and Khalith #5 snapshots."),
        ],
        "fixes": [
            ("Align pet state cleanly with Lone Wolf (+15%) vs. full pet uptime:", "Had 0 pet damage on Elder and Khalith #7 while running a pet on the other 8 pulls (110.6k pet dmg). In WoW Forever, MM’s <strong>Lone Wolf</strong> (+15% dmg without a pet) makes no-pet play viable—just ensure your pet is dismissed only when actually talented into Lone Wolf (otherwise keep it alive for +15k–22k/pull)."),
            ("Drop Aspect of the Pack on pull & coordinate Wild vs. Hawk with Kaze:", "Entered Khalith #6 with <strong>Aspect of the Pack</strong> active from pull (daze hazard during kiting!). Running <strong>Aspect of the Wild</strong> against Ruinous Blight is a smart survival call—just don’t duplicate it in the same party. (Note: <strong>Aimed Shot & Multi-Shot share a CD</strong> in Forever—use Multi-Shot only when both spiders stack.)"),
            ("Cut 13 Khalith deaths with Feign Death (Arrax threat) & 2m potions:", "Died twice on four Khalith pulls (#2, #3, #8, #9) with <strong>0 Feign Deaths</strong> and <strong>0 self-healing</strong> across all 10 pulls. Use Feign Death to drop <strong>Arrax</strong> aggro (FD does not drop Khalith’s Fixate) and weave <strong>Healing / Nature Protection Potions</strong> (unlimited on 2m CD)."),
            ("Pack Potent/Powerful Anti-Venom for Blight & call Crushing Waters breaks:", "Took <strong>20,696 Blight (50 hits)</strong> on Khalith #5 with 0 self-cleanses, and took 4 ticks of <strong>Crushing Waters</strong> (2,060) on Elder—since Crushing Waters incapacitates you in a destructible bubble, call it out on voice so teammates burst it immediately."),
        ],
    },
    {
        "num": 7,
        "name": "Lumbro Jack",
        "spec": "Feral Druid (9/32/10)",
        "ilvl": "ilvl 60",
        "role": "MELEE",
        "kpis": [
            ("Boss DPS", "290.6", "554.7k dmg · 29 WCL parse"),
            ("Hybrid Healing", "38.2k", "20.0 HPS · 2.5% WCL OH"),
            ("Poison Dispels", "27", "2nd in raid (Cure Poison)"),
            ("Active / Deaths", "78.57%", "9 deaths · 0 gap deaths"),
        ],
        "opener": "<strong>Lumbro Jack</strong> (Feral Druid 9/32/10, ilvl 60) was the raid’s Swiss-army knife—finishing #2 in WCL parse (29), #1 in Khalith melee boss damage (456.6k), #3 in healing (38.2k), and #2 in poison dispels (27)—with huge upside from keeping Cure Poison rolling past 60s and leveraging WoW Forever’s Feral weapon stones & in-form potions.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>554,727 damage</strong> (513,170 boss, <strong>290.6 DPS</strong>; <strong>29 WCL parse</strong>, 78.57% active), <strong>38,226 healing</strong> (20.0 HPS; 2.53% WCL OH), <strong>27 Cure Poison dispels</strong>, 135,985 taken (71.2 DTPS), <strong>9 deaths</strong> (0 on Elder, 9 on Khalith; <strong>0 gap deaths</strong>)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>92,649 damage</strong> (56,610 boss, 36,039 adds, <strong>356.9 DPS</strong>), <strong>3,077 taken (lowest in raid</strong> — all Flame Nova / 6, 0 Chain Lightning, 0 rumblers), <strong>0 deaths</strong>. Melee 32.2k, Claw 29.6k (66/68), Rip 14.1k, Rake 8.8k, Shifting Power 15, Faerie Fire 6, Innervate 1."),
            ("Khalith & Arrax (9 wipes):", "<strong>456,560 boss damage</strong> across 9 pulls—#1 melee across the 9-pull Khalith set (<strong>79,875 on #5</strong> [299.0 DPS], 67,185 on #6, 69,991 on #7 [275.6 DPS], 64,723 on #8). Clutch off-healing (#5: 6.0k, #7: <strong>11.7k</strong> via 4 Healing Touches) + Rebirth (#6). Cure Poison: 6 (#2), 6 (#3), 7 (#4), 5 (#5), <strong>0 (#6)</strong>, <strong>1 (#7)</strong>."),
        ],
        "well": [
            ("Elite hybrid value (29 parse + 38.2k healing + 27 dispels):", "Ranked <strong>#2 in raid parse (29)</strong> among all players while simultaneously supplying <strong>27 Cure Poison dispels</strong> (28% of the raid’s total) and <strong>38.2k off-healing</strong> at just 2.53% WCL overheal."),
            ("Cleanest Elder Tangleclaw survival in the raid:", "Took the <strong>lowest damage on Elder (3,077)</strong>—dodging every single Chain Lightning and rumbler hit—while putting up 356.9 DPS, 15 Shifting Powers, 6 Faerie Fires, and an Innervate."),
            ("Clutch emergency healing & Rebirth on Khalith:", "Stepped up with <strong>11,660 healing on Khalith #7</strong> (8,086 from 4 Healing Touches), 6,006 on #5, and a battle <strong>Rebirth on #6</strong>—plus <strong>0 out-of-encounter deaths</strong> all night."),
            ("Top melee boss damage across the 9 Khalith wipes:", "Totaled <strong>456,560 boss damage on Khalith</strong>—out-damaging both rogues over the 9-pull set with zero missed pulls."),
        ],
        "fixes": [
            ("Keep Cure Poison rolling past the 60s mark on Khalith:", "Landed 19 dispels across #2–#4 and 5 on #5 (stopping at 61.6s), then dropped to <strong>0 on #6</strong> and <strong>1 on #7</strong>—dying first in the #5 collapse to Blight (235.3s). Stay on a 25s Cure Poison cadence starting with yourself and Aludra."),
            ("Use Feral weapon stones, in-form potions & a physical Flask:", "You ran <strong>Flask of Distilled Wisdom</strong> (a valid real Flask for mana-shifting), but <strong>Flask of the Titans</strong> or <strong>Flask of Natural Precision</strong> (Expertise) fits Feral progression better—and in WoW Forever, <strong>Sharpening/Weightstones scale Feral damage</strong> and you can drink <strong>Potions & Anti-Venom without shifting out of form</strong>!"),
            ("Shift more Shreds into your Cat rotation (Claw 66 vs. Shred 2 on Elder):", "On Elder you cast <strong>68 Claws vs. only 2 Shreds</strong> (and 42 Claws vs. 1 Shred on Khalith #5). Behind the boss (targeting 40 Hit Rating / 65 Expertise Rating), Shred deals significantly more damage per Energy than Claw."),
            ("React to Aludra’s death spot on Khalith & roll Innervate on long pulls:", "Died at 224.5s on #7 standing on Aludra’s death coordinates (step back or shift Bear + Growl—Bear threat is +115% in Forever!), and had <strong>0 Innervates</strong> logged on Khalith’s 4-minute #5–#7 wipes to fuel Pill/Sylvie."),
        ],
    },
    {
        "num": 8,
        "name": "Daemon Grimveil",
        "spec": "Arcane / Frost Mage",
        "ilvl": "ilvl 59–60",
        "role": "RANGED",
        "kpis": [
            ("Boss DPS", "283.5", "541.1k dmg · 19 WCL parse"),
            ("Active Time", "73.90%", "34.2k WCL absorb/heal"),
            ("Self-Dispels", "4", "4 Powerful Anti-Venoms"),
            ("Taken / Deaths", "117.0k", "9 deaths · 0 on Elder"),
        ],
        "opener": "<strong>Daemon Grimveil</strong> (Arcane / Frost Mage, ilvl 59–60) brought smart spec adaptability—blasting Elder as Arcane, leading Khalith #4 and #5 boss damage with Frostbolt slows, breaking Coiled Gallows webs, and self-cleansing with 4 Anti-Venoms—while boosting 73.90% active time and Elder spread positioning will unlock much higher DPS.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>541,110 damage</strong> (481,391 boss, <strong>283.5 DPS</strong>; 19 WCL parse, <strong>73.90% active</strong>), 34.2k WCL absorbs/healing (17.1 HPS, 2.95% OH), <strong>4 self-dispels</strong> (Powerful Anti-Venom), <strong>117,008 taken</strong> (61.3 DTPS — 2nd-lowest in raid), <strong>9 deaths</strong> (0 on Elder, 9 on Khalith)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>107,116 damage</strong> (62,098 boss, 45,018 adds, <strong>412.6 DPS</strong> — #3 overall), 12,935 taken (<strong>Chain Lightning 7,047 / 4</strong>, Flame Nova 3,313 / 7, Crushing Waters 2,575 / 5), <strong>0 deaths</strong>. Arcane Missiles 58, Arcane Blast 28, Fire Blast 22, Arcane Wrath 16, Pyroblast 9, PoM, Arcane Power, Evocation."),
            ("Khalith & Arrax (9 wipes):", "<strong>419,293 boss damage</strong> across 9 pulls—<strong>#1 boss damage on #4 (44,638) and #5 (80,936 / 303.0 DPS)</strong>, plus 62.9k (#6), 60.6k (#7), and <strong>11,056 Coiled Gallows web damage on #2</strong>. Pull #5: Frostbolt 67 (73.6k), Ice Lance 4 (7.3k), Ice Barrier 6; Cone of Cold on #8 (4) & #9 (2). Self-cleansed Blight on #3, #6, #7, #9."),
        ],
        "well": [
            ("Topped raid boss damage on Khalith #4 & #5 with Frost slows:", "Pivoted cleanly to Frost on Khalith, leading the raid on <strong>#4 (44,638)</strong> and <strong>#5 (80,936 / 303.0 DPS)</strong> while supplying 67 Frostbolts (#5), 41 Frostbolts (#8), and Cone of Cold (#8: 4, #9: 2) to keep Khalith slowed 100%."),
            ("Best self-dispel discipline among all non-druids:", "Used <strong>4 Powerful Anti-Venoms</strong> (#3, #6, #7, #9) to remove Ruinous Blight—literally providing half of all raid dispels on Pulls #6 and #7 when druid cleansing stalled."),
            ("Clutch Coiled Gallows web-breaking on Khalith #2:", "Hard-swapped to deal <strong>11,056 damage to Coiled Gallows webs</strong> on Pull #2 (webs have ~8–10k HP and completely incapacitate trapped players until destroyed)."),
            ("Strong Arcane burst & defensive execution:", "Took the <strong>2nd-lowest damage in the raid</strong> (117.0k) via Ice Barrier (34.2k WCL absorbs) and delivered 412.6 DPS on Elder using Presence of Mind, Arcane Power, and Evocation."),
        ],
        "fixes": [
            ("Raise active casting time from 73.90% toward 85%+:", "At <strong>73.90% active</strong> (2nd-lowest among DPS), roughly a quarter of boss time had no cast landing. Pre-positioning for Fixates, minimizing movement loss, and targeting WoW Forever’s <strong>110 Spell Hit Rating (11%)</strong> cap is the fastest path from a 19 parse to 50+."),
            ("Spread 8–10 yd on Elder Chain Lightning & call Crushing Waters breaks:", "Took <strong>7,047 from 4 Chain Lightnings</strong> (2nd-highest—Chain Lightning is uninterruptible, so spreading 8–10 yd from healers is the only counterplay) and was trapped in <strong>Crushing Waters</strong> (2,575 / 5 ticks—call for instant single-target DPS swaps to break the bubble!)."),
            ("Weave both Mana Potions AND Mana Gems (separate 2m CDs!):", "<strong>0 combat/mana potions</strong> were logged raid-wide. In WoW Forever, <strong>Potions (unlimited on 2m CD)</strong> and <strong>Mana Gems / Runes (separate 2m CD)</strong> do NOT share a cooldown—using both sustains full Arcane Blast / Frostbolt output on 4-minute pulls."),
            ("Use Anti-Venom on every long Khalith pull (missed on #5):", "You self-cleansed on #3, #6, #7, and #9, but took <strong>18,451 Blight (44 hits) with 0 cleanses on #5</strong> before dying to Blight at 264.9s. Keep Potent/Powerful Anti-Venom on a keybind for every 25s Blight wave."),
        ],
    },
    {
        "num": 9,
        "name": "Sylvie Stormrider",
        "spec": "Restoration Druid (5/0/46)",
        "ilvl": "ilvl 59–60",
        "role": "HEALER",
        "kpis": [
            ("Effective HPS", "408.6", "780.0k heal · 49.3% share"),
            ("WCL Parse", "27", "19.74% overheal"),
            ("Poison Dispels", "64", "#1 in raid (66% of total)"),
            ("Taken / Deaths", "158.1k", "9 deaths · 0 gap deaths"),
        ],
        "opener": "<strong>Sylvie Stormrider</strong> (Restoration Druid 5/0/46, ilvl 59–60) carried nearly half of the raid’s healing and two-thirds of its cleansing—delivering <strong>780.0k healing (49.25% share, 408.6 HPS, 27 WCL parse)</strong> and <strong>64 Abolish Poison dispels</strong>—while keeping Abolish Poison rolling past 60s and fixing conflicting Mana Regen elixirs will unlock kills.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>780,043 effective healing</strong> (<strong>49.25% raid share</strong>, <strong>408.6 HPS</strong>, 19.74% OH; <strong>27 WCL parse</strong>), <strong>64 Abolish Poison dispels</strong> (#1 in raid), <strong>158,132 taken</strong> (82.8 DTPS), <strong>9 deaths</strong> (0 on Elder, 9 on Khalith; <strong>0 gap deaths</strong>)."),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>98,015 healing</strong>, 69,722 overheal (<strong>41.6% OH</strong>), 377.6 HPS, <strong>0 deaths</strong>. Rejuv 41.0k/29.4k OH (51), Regrowth 38.4k/15.4k (24), Wild Growth 10.8k (3), passive Bloom 7.5k/19.3k OH (64 procs), Innervate 1, Barkskin 1, Faerie Fire 2. Taken 16,274 (<strong>Chain Lightning 9,132 / 5 — highest</strong>, rumbler 4,643 / 17)."),
            ("Khalith & Arrax (9 wipes):", "<strong>682,028 healing</strong> across 9 pulls—massive peaks on #5 (<strong>134,122 / 502.1 HPS</strong>, 15.6% OH), #6 (<strong>144,718</strong>, 13.4% OH), and #7 (101,635, 12.7% OH), plus Rebirth (#7). Abolish Poison: 9 (#1), 17 (#2), 13 (#3), 1 (#4), 3 (#5), <strong>0 (#6)</strong>, <strong>0 (#7)</strong>, 9 (#8), 12 (#9). Died on all 9 (7 melee, 2 Blight)."),
        ],
        "well": [
            ("Heavyweight raid healing throughput (49.25% share):", "Led the raid with <strong>780.0k effective healing (408.6 HPS)</strong> and surged to <strong>144.7k on Khalith #6</strong> and <strong>134.1k (502.1 HPS) on #5</strong> while keeping wipe overheal lean (12.7%–15.6%)."),
            ("Carried two-thirds of the raid’s poison cleansing:", "Landed <strong>64 Abolish Poison dispels</strong> (66% of the raid’s 97 total), including <strong>17 on #2</strong>, <strong>13 on #3</strong>, and <strong>12 on #9</strong>."),
            ("Strong mana & cooldown management on Elder & #5:", "Used <strong>Innervate</strong>, <strong>Second Wind</strong>, <strong>Restore Mana</strong>, and <strong>Serenity</strong> on #5, plus <strong>Rebirth</strong> on #7, with <strong>0 out-of-pull deaths</strong> all night."),
            ("Higher survivability floor than Pill:", "Entered fights with <strong>5,013–5,383 max HP</strong> (vs. Pill’s 4,147) and kept steady buff prep across Elder and early Khalith."),
        ],
        "fixes": [
            ("Never stop casting Abolish Poison on Khalith’s deepest pulls:", "On our three closest wipes, Abolish Poison fell to <strong>3 casts on #5</strong> (stopped at 87.4s), <strong>0 on #6</strong>, and <strong>0 on #7</strong>—and on #5 you died to Blight (23,871 / 54 hits) without self-cleansing, while Nvek was never cleansed on #8/#9. Prioritize Abolish Poison on yourself, Aludra, Pill, and Nvek every 25s wave."),
            ("Fix conflicting Mana Regen elixirs & pre-buff before pull:", "You stacked <strong>Elixir of Wicked Regeneration + Greater Mageblood Elixir</strong>, which <strong>conflict</strong> in WoW Forever’s Mana Regen elixir group (only the stronger one counts, wasting the other!), and drank elixirs mid-pull on #9. Pick ONE Mana Regen elixir and finish buffing before countdown."),
            ("Spread 8–10 yd from Pill on Elder & trim blanketing HoTs:", "Standing near Pill caused <strong>9,132 Chain Lightning damage (5 hits — highest in raid)</strong>, and blanket Rejuv/Regrowth on topped targets drove 41.6% Elder OH (note: <strong>Bloom is a passive proc</strong> on HoT expiry, so trimming unnecessary Rejuvs automatically lowers passive Bloom OH)."),
            ("Use Barkskin on Khalith & hold max range from Arrax melee:", "<strong>Barkskin was absent on Khalith #5</strong>, and 7 of your 9 Khalith deaths came from melee (often right after Aludra fell). Hold max healing range, kite Fixates smoothly, and press Barkskin whenever melee/Fixate pressure spikes."),
        ],
    },
    {
        "num": 10,
        "name": "Pill Papa",
        "spec": "Holy Priest (22/29/0)",
        "ilvl": "ilvl 47–48",
        "role": "HEALER",
        "kpis": [
            ("Effective HPS", "367.1", "700.7k heal · 17 WCL parse"),
            ("Overheal", "9.76%", "Ultra-efficient healing"),
            ("Max HP / Flask", "4,147", "No Flask · ilvl 47–48"),
            ("Deaths", "9", "0 on Elder · 9 on Khalith"),
        ],
        "opener": "<strong>Pill Papa</strong> (Holy Priest 22/29/0, ilvl 47–48) punched massively above his gear level—delivering <strong>700.7k effective healing (367.1 HPS) at a razor-sharp 9.76% overheal</strong>—while closing the 4,147 max HP gap and using Rage-safe Power Word: Shield on Khalith wipes will transform your survivability.",
        "per_boss": [
            ("Overall (10 pulls — Elder + Khalith):", "<strong>700,682 effective healing</strong> (44.24% raid share, <strong>367.1 HPS</strong>, <strong>9.76% OH</strong>; 17 WCL parse — 89.8% of Sylvie’s total despite 12 ilvls lower gear), <strong>152,114 taken</strong> (79.7 DTPS), <strong>9 deaths</strong> (0 on Elder, 9 on Khalith). *(0 dispels — Priests cannot dispel Poison.)*"),
            ("Elder Tangleclaw (kill, 4:20):", "<strong>67,089 healing</strong>, 19,908 overheal (22.9% OH), 258.4 HPS, <strong>0 deaths</strong>. Renew 24.2k/14.8k OH (27), Greater Heal 17.7k (7), Heal 15.5k (17), Prayer of Healing 5.6k/3.1k OH (2), Penance 2.5k (3), <strong>PW: Shield 2</strong>, Restore Mana 1. Taken 10,701 (Chain Lightning 6,889 / 4, Flame Nova 2,760 / 5)."),
            ("Khalith & Arrax (9 wipes):", "<strong>633,593 healing</strong> across 9 pulls—topped Sylvie on #2 (46.6k), #3 (73.8k, 3.0% OH), #7 (<strong>112,409, 3.9% OH</strong>), #8 (76.3k), and #9 (66.0k), plus 100.9k (#5) and 104.7k (#6). Pull #5: Greater Heal 48.6k (21), Renew 35.6k (27), Penance 13.8k (18), Demonic Rune; <strong>0 PW: Shield, 0 Flash Heal</strong>. Died first on #1 at 21.1s (Blight 1,576, 338 heal)."),
        ],
        "well": [
            ("Incredible healing efficiency (9.76% overall OH):", "Kept overheal under <strong>10% across Elder and Khalith</strong>—including <strong>3.0% on Khalith #3</strong> and <strong>3.9% on #7 (112.4k)</strong>—making every point of mana count."),
            ("Outhealed a 12-ilvl higher partner on 5 of 9 Khalith pulls:", "Despite wearing <strong>ilvl 47–48</strong> gear, outhealed Sylvie on Khalith #2, #3, #7, #8, and #9, carrying nearly 90% of her Elder + Khalith total."),
            ("Clean single-target toolkit on heavy tank damage:", "Leaned effectively on <strong>Greater Heal</strong> (48.6k on #5) and WoW Forever’s buffed <strong>Penance</strong> (13.8k with 0 overheal on #5) to stabilize Aludra through Dreadful Pierce."),
            ("Active mana recovery with Demonic Runes:", "Used <strong>Demonic Runes</strong> on Khalith #5 and #6 and Restore Mana on Elder to sustain 4+ minute healing marathons."),
        ],
        "fixes": [
            ("Bring Flask of the Titans & close the 4,147 HP gap (Stamina = 15 HP/pt!):", "With <strong>no Flask</strong> and ilvl 47–48 gear, your max HP at death was only <strong>4,147</strong> (vs. Sylvie’s 5,013–5,383)—leaving you in two-shot range for Blight and Pierce. In WoW Forever, <strong>every point of Stamina gives 15 HP</strong>, so Flask of the Titans, +Stamina food, and upgrading sub-50 slots add massive survivability fast."),
            ("Use Power Word: Shield & Flash Heal on Khalith (PW:S is 100% Rage-safe!):", "Cast <strong>PW: Shield twice on Elder</strong>, then <strong>0 times on Khalith #5 and #9</strong> (and 0 Flash Heals on #5). In WoW Forever, <strong>Warrior Rage from damage taken ignores absorbs</strong>—so shielding Aludra before Dreadful Pierce, shielding Nvek to Taunt, and shielding yourself during Fixates is pure upside (and Soul Warding cuts PW:S cost by 60%)."),
            ("Pack First Aid Potent/Powerful Anti-Venom or Elixir of Poison Resistance:", "Priests <strong>cannot dispel Poison</strong> (only Magic/Disease), so 0 Ruinous Blight dispels is class-locked—not a player failure. Packing <strong>Potent/Powerful Anti-Venom</strong> lets you self-clear Blight (22,321 / 54 hits on #5) while Sylvie/Lumbro cover the raid."),
            ("Survive the Khalith opener & spread 8–10 yd from Sylvie on Elder:", "On Khalith #1, Fixate targeted you at 1.0s and you died first at 21.1s after only 338 healing; on Elder, standing near Sylvie caused 6,889 Chain Lightning damage (4 hits) and blanket Renew/PoH drove 22.9% OH. Pre-shield on pull, react immediately to Fixate, and spread on Elder."),
        ],
    },
]

def render_roster_table():
    rows_html = []
    for name, spec, role, ilvl, main_stat, parse, active, taken, dispels, deaths in roster_rows:
        rc = ROLE_CLASS[role]
        rows_html.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><div class="sub-spec">{spec}</div></td>
          <td><span class="role-pill {rc}">{role}</span></td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{main_stat}</td>
          <td class="num"><strong>{parse}</strong></td>
          <td class="num">{active}</td>
          <td class="num">{taken}</td>
          <td class="num">{dispels}</td>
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
            <div class="ph-eyebrow">THE VERDANT FLAME · INDIVIDUAL RAID REPORT · #{p['num']} OF 10</div>
            <div class="ph-title-row">
              <h1>{p['name']}</h1>
              <span class="role-pill {rc}">{p['role']}</span>
            </div>
            <div class="ph-meta">{p['spec']} &nbsp;·&nbsp; <strong>{p['ilvl']}</strong> &nbsp;·&nbsp; The Barrow Deeps (Sat, Dec 19, 2026)</div>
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
          <span>The Verdant Flame · The Barrow Deeps (WoW Forever 1.60.1) · Saturday, Dec 19, 2026 · WCL Report tpVyBHYbRcwXrW4C</span>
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
<title>The Barrow Deeps — Individual Player Reports · Saturday, Dec 19, 2026</title>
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
    padding: 0.44in 0.48in 0.38in 0.48in;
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
    padding: 18px 22px 16px 22px;
    margin-bottom: 13px;
  }}
  .cover-eyebrow {{
    font-size: 7.5pt;
    letter-spacing: 1.3px;
    text-transform: uppercase;
    color: #93c5fd;
    font-weight: 600;
    margin-bottom: 4px;
  }}
  .cover-title {{
    font-size: 15.2pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    line-height: 1.18;
    margin-bottom: 5px;
  }}
  .cover-sub {{
    font-size: 8.1pt;
    color: #cbd5e1;
  }}

  .summary-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 9px;
    margin-bottom: 12px;
  }}
  .stat-card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1e3a5f;
    border-radius: 6px;
    padding: 8px 10px;
  }}
  .stat-card.accent-green {{ border-top-color: #059669; }}
  .stat-card.accent-amber {{ border-top-color: #d97706; }}
  .stat-card.accent-red {{ border-top-color: #dc2626; }}
  .stat-label {{
    font-size: 7pt;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #64748b;
    font-weight: 700;
    margin-bottom: 2px;
  }}
  .stat-val {{
    font-size: 13pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .stat-sub {{
    font-size: 7.4pt;
    color: #475569;
    margin-top: 2px;
  }}

  .encounter-strip {{
    display: grid;
    grid-template-columns: 1fr 1.25fr;
    gap: 10px;
    margin-bottom: 12px;
  }}
  .enc-box {{
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 8px 12px;
    background: #ffffff;
  }}
  .enc-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 3px;
  }}
  .enc-name {{
    font-size: 9pt;
    font-weight: 700;
    color: #0f172a;
  }}
  .enc-tag {{
    font-size: 6.8pt;
    font-weight: 700;
    padding: 1.5px 7px;
    border-radius: 10px;
    text-transform: uppercase;
    letter-spacing: 0.4px;
  }}
  .tag-kill {{ background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }}
  .tag-wipe {{ background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }}
  .enc-desc {{
    font-size: 7.8pt;
    color: #475569;
    line-height: 1.34;
  }}

  .cover-sec-title {{
    font-size: 9.5pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 7px;
  }}

  table.roster-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.9pt;
    margin-bottom: 5px;
    border: 1px solid #cbd5e1;
  }}
  table.roster-table thead th {{
    background: #0f172a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 5.5px 6px;
    font-size: 7.1pt;
    text-transform: uppercase;
    letter-spacing: 0.4px;
  }}
  table.roster-table thead th.num {{ text-align: right; }}
  table.roster-table tbody td {{
    padding: 4.8px 6px;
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
  table.roster-table td.col-name {{ line-height: 1.18; }}
  .sub-spec {{
    font-size: 6.9pt;
    color: #64748b;
  }}
  .col-stat {{
    font-weight: 600;
    color: #1e293b;
    white-space: nowrap;
  }}
  .table-footnote {{
    font-size: 7pt;
    color: #64748b;
    margin-bottom: 12px;
  }}

  .takeaways-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }}
  .takeaway-card {{
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3.5px solid #d97706;
    border-radius: 6px;
    padding: 8.5px 10px;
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
    font-size: 6.9pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #92400e;
    margin-bottom: 2px;
  }}
  .tk-red .tk-num {{ color: #991b1b; }}
  .tk-navy .tk-num {{ color: #1e3a5f; }}
  .tk-title {{
    font-size: 8.5pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 3px;
    line-height: 1.22;
  }}
  .tk-body {{
    font-size: 7.6pt;
    color: #334155;
    line-height: 1.34;
  }}

  /* Role Pills */
  .role-pill {{
    display: inline-block;
    font-size: 6.6pt;
    font-weight: 800;
    letter-spacing: 0.5px;
    padding: 2px 7px;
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
    padding-bottom: 9px;
    margin-bottom: 11px;
  }}
  .ph-eyebrow {{
    font-size: 6.9pt;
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
    font-size: 18pt;
    font-weight: 800;
    color: #0f172a;
    letter-spacing: -0.4px;
    line-height: 1.1;
  }}
  .ph-meta {{
    font-size: 8.6pt;
    color: #475569;
    margin-bottom: 8px;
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
    padding: 5.5px 8.5px;
  }}
  .kpi-label {{
    font-size: 6.6pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #64748b;
  }}
  .kpi-val {{
    font-size: 12pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.18;
  }}
  .kpi-sub {{
    font-size: 7pt;
    color: #475569;
  }}

  .opener-box {{
    background: #f1f5f9;
    border-left: 4px solid #1e3a5f;
    border-radius: 0 6px 6px 0;
    padding: 9px 12px;
    font-size: 8.95pt;
    line-height: 1.4;
    color: #0f172a;
    margin-bottom: 12px;
  }}

  .section {{
    margin-bottom: 11px;
  }}
  .sec-title {{
    font-size: 9.7pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    display: flex;
    align-items: center;
    gap: 7px;
    margin-bottom: 6px;
    padding-bottom: 3px;
    border-bottom: 1px solid #e2e8f0;
  }}
  .sec-bar {{
    display: inline-block;
    width: 4px;
    height: 13px;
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
    padding-left: 12px;
    margin-bottom: 5.5px;
    font-size: 8.55pt;
    line-height: 1.37;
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
    padding-left: 14px;
    margin-bottom: 5.2px;
    font-size: 8.55pt;
    line-height: 1.37;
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
    gap: 8px;
    margin-bottom: 6px;
    font-size: 8.55pt;
    line-height: 1.37;
    color: #1e293b;
  }}
  .fix-num {{
    flex-shrink: 0;
    width: 17px;
    height: 17px;
    border-radius: 50%;
    background: #1e3a5f;
    color: #ffffff;
    font-size: 7.5pt;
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
    padding-top: 6px;
    border-top: 1px solid #cbd5e1;
    display: flex;
    justify-content: space-between;
    font-size: 7pt;
    color: #64748b;
  }}
</style>
</head>
<body>

  <!-- PAGE 1: COVER / RAID SNAPSHOT -->
  <section class="page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-eyebrow">THE VERDANT FLAME · WOW FOREVER (1.60.1) · RAID PERFORMANCE DOSSIER</div>
        <div class="cover-title">The Barrow Deeps — Individual Player Reports · Saturday, Dec 19, 2026</div>
        <div class="cover-sub">Strictly Tonight’s Run &nbsp;·&nbsp; 10 Boss Pulls (1 Kill, 9 Wipes) &nbsp;·&nbsp; 31m 48.9s Boss Combat &nbsp;·&nbsp; Avg ilvl 58.40 &nbsp;·&nbsp; Warcraft Logs tpVyBHYbRcwXrW4C</div>
      </div>

      <div class="summary-grid">
        <div class="stat-card accent-green">
          <div class="stat-label">Raid Result</div>
          <div class="stat-val">1 / 10 Kills</div>
          <div class="stat-sub">Elder Tangleclaw (0 deaths)</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Total Damage (incl. pets)</div>
          <div class="stat-val">4.31m</div>
          <div class="stat-sub">2,256.9 Raid DPS (10 pulls)</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Effective Healing</div>
          <div class="stat-val">1.58m</div>
          <div class="stat-sub">829.7 HPS · 97 dispels</div>
        </div>
        <div class="stat-card accent-red">
          <div class="stat-label">Ruinous Blight</div>
          <div class="stat-val">1.32m</div>
          <div class="stat-sub">18.6% dispelled · 81.4% missed</div>
        </div>
      </div>

      <div class="encounter-strip">
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Elder Tangleclaw</span>
            <span class="enc-tag tag-kill">KILL · 4:20</span>
          </div>
          <div class="enc-desc">Clean <strong>0-death</strong> kill. All 12 totems destroyed (priority: <strong>Fire → Wind → Water → Earth</strong>, breaking Crushing Waters bubbles immediately on tanks/healers; hold 30% Totemic Resurgence). Spread 8–10 yd for Chain Lightning.</div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Khalith &amp; Broodweaver Arrax</span>
            <span class="enc-tag tag-wipe">9 WIPES</span>
          </div>
          <div class="enc-desc">Best pull: <strong>#7 at 24.3% / 24.4%</strong> (#5: 26.1%/28.2%, #6: 25.6%/25.8%). Separate HP pools (Arrax 463k / Khalith 309k — must die together or Khalith enrages ~10s later); untankable Fixate kiting + Blight cleansing are the kill gate.</div>
        </div>
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>10-Player Performance Snapshot (Elder Tangleclaw + Khalith &amp; Arrax · 10 Pulls)</div>
      <table class="roster-table">
        <thead>
          <tr>
            <th>Player &amp; Spec</th>
            <th>Role</th>
            <th class="num">ilvl</th>
            <th>Primary Output (10 Pulls)</th>
            <th class="num">Parse</th>
            <th class="num">Active</th>
            <th class="num">Taken</th>
            <th class="num">Disp.</th>
            <th class="num">Deaths</th>
          </tr>
        </thead>
        <tbody>
          {render_roster_table()}
        </tbody>
      </table>
      <div class="table-footnote">
        Sources: Exact 10-pull totals (Elder Tangleclaw + 9 Khalith wipes, 1,908.9s, 99 deaths) from local combat log (WoWCombatLog-121926_201635.txt), paired with WCL Parse and Active % from Warcraft Logs report tpVyBHYbRcwXrW4C. Hunter DPS includes pet damage. *Priests cannot dispel Poison in WoW Forever.
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Three Raid-Wide Headline Takeaways</div>
      <div class="takeaways-grid">
        <div class="takeaway-card tk-red">
          <div class="tk-num">Takeaway 1 · Khalith Blocker</div>
          <div class="tk-title">81.4% of Ruinous Blight Dispels Missed</div>
          <div class="tk-body">Ruinous Blight dealt <strong>1.32m Nature/Poison damage</strong>. Only <strong>97 dispels (18.6%)</strong> landed vs. <strong>425 missed (81.4%)</strong>. On our three closest Khalith pulls (#5–#7, down to 24.3%), druid cleansing stopped around 60–87s (only 8, 2, and 2 dispels total).</div>
        </div>
        <div class="takeaway-card">
          <div class="tk-num">Takeaway 2 · Forever Consumables</div>
          <div class="tk-title">0 Combat Potions &amp; 0 Healthstones Raid-Wide</div>
          <div class="tk-body">WoW Forever allows <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Gems/Thistle Tea/Healthstones. Adding <strong>Greater Stoneshield</strong>, offensive/mana pots, and First Aid <strong>Potent/Powerful Anti-Venom</strong> turns 25% wipes into kills.</div>
        </div>
        <div class="takeaway-card tk-navy">
          <div class="tk-num">Takeaway 3 · Khalith Control &amp; Handoffs</div>
          <div class="tk-title">0 Crippling Poison &amp; 0 Emergency Arrax Taunts</div>
          <div class="tk-body">Neither rogue applied <strong>Crippling Poison</strong> (which <strong>stacks with Sharpening Stones</strong> in Forever!) to slow Khalith’s untankable Fixates, and <strong>0 Taunts</strong> went out from Nvek after Aludra died—letting Arrax melee claim <strong>49 of 99 Khalith deaths</strong>.</div>
        </div>
      </div>

      <footer class="page-footer">
        <span>The Verdant Flame · The Barrow Deeps (WoW Forever 1.60.1) · Saturday, Dec 19, 2026 · WCL Report tpVyBHYbRcwXrW4C</span>
        <span>Page 1 of 11</span>
      </footer>
    </div>
  </section>

  {player_pages_html}

</body>
</html>
"""

html_path = "/workspace/barrow-deeps-2026-12-19-player-reports.html"
pdf_path = "/workspace/barrow-deeps-2026-12-19-player-reports.pdf"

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
print("PDF exists:", os.path.exists(pdf_path), "Size:", os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0)
