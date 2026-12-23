import os
import subprocess

# Roster summary table rows (Page 1) — Strictly Sun Dec 20, 2026 Strat + UBRS report (WCL b4NjtX6WRhDmQZAY)
# Columns: Name, Spec, Role, Runs, ilvl, Primary Output (Attended Runs), Int., Disp., Deaths
roster_rows = [
    ("1. Sorry Apslar", "Combat Rogue", "MELEE", "3/3", "56", "2.40m (232.4 / 213.4 / 257.1 DPS) #1", "68", "8", "2"),
    ("2. Aludra Vashai", "Fury / Prot War (11/8/32)", "TANK / MELEE", "2/3 (U+S2)", "61–62", "1.21m (182.5 UBRS · 198.4 Strat 2 Tank)", "22", "2", "3"),
    ("3. Nvek Josben", "Prot Warrior (8/9/34)", "TANK", "2/3 (U+S1)", "57", "822.4k taken (54.6% mit) · 917.4k dmg", "10", "29", "2"),
    ("4. Sylvie Stormrider", "Resto Druid (5/0/46)", "HEALER", "3/3", "57–61", "1.60m heal (149.2 / 172.8 / 133.3 HPS)", "0", "102", "3"),
    ("5. Sjock Sparkypants", "Resto Shaman (0/10/41)", "HEALER", "1/3 (UBRS)", "60", "614.4k heal (165.1 HPS #1 UBRS · 33.4% OH)", "2", "0", "3"),
    ("6. Los Pants", "Shadow Priest", "RANGED", "2/3 (S1+S2)", "54–55", "1.11m (139.5 S1 · 206.4 S2) · 85.7k heal", "4", "23", "1"),
    ("7. Pill Papa", "Shadow Priest", "RANGED", "1/3 (S2)", "53", "481.3k (180.3 DPS Strat 2) · 37.7k heal", "0", "4", "0"),
    ("8. Exige Grimshadow", "Affliction Warlock", "RANGED", "2/3 (U+S1)", "52–53", "1.15m (126.1 UBRS · 170.6 Strat 1)", "0", "1", "4"),
    ("9. Kaze Moonstalker", "BM Hunter", "RANGED", "1/3 (UBRS)", "63", "786.5k (211.3 DPS #2 UBRS · 37.3% act.)", "0", "0", "1"),
    ("10. Sirena Celese", "Ret Paladin", "MELEE", "1/3 (UBRS)", "55", "604.2k (162.3 DPS UBRS)", "0", "0", "3"),
    ("11. Shadory Santigold", "Ret Paladin", "MELEE", "1/3 (UBRS)", "55", "603.9k (162.3 DPS UBRS)", "0", "0", "3"),
    ("12. Lumbro Jack", "Feral Druid", "MELEE", "1/3 (UBRS)", "60", "499.2k (134.1 DPS · 31.3% act. — lowest)", "0", "0", "4"),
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
        "name": "Sorry Apslar",
        "spec": "Combat Rogue",
        "ilvl": "ilvl 56",
        "role": "MELEE",
        "runs_label": "All 3 Runs (UBRS + Strat 1 + Strat 2)",
        "kpis": [
            ("Total Damage", "2.40m", "231.4 DPS · 45.44% active"),
            ("Run DPS Split", "257.1", "Strat 2 peak · #1 all 3 runs"),
            ("Interrupts", "68", "64% of the whole group!"),
            ("Deaths / Dispels", "2 / 8", "0 Strat deaths · 4 pots in casts"),
        ],
        "opener": "Time is money, friend, and <strong>Sorry Apslar</strong> (Combat Rogue, ilvl 56) is the only contractor on this invoice actually earning his Booty Bay retainer! Across all 3 clears he pumped <strong>2.40m total damage</strong>, topped DPS in every single dungeon (peaking at <strong>257.1 DPS in Strat 2</strong>), landed a staggering <strong>68 interrupts</strong>, and actually popped consumables in UBRS—though two late UBRS repair bills and a 38.21% UBRS active rate keep the Cartel from handing him a gold watch just yet.",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · 10-man):", "<strong>865.1k damage</strong> (<strong>232.4 DPS</strong>, #1 overall, 38.21% active), <strong>2 deaths</strong> (45:33 Fire Blast, 56:46 Mortal Strike). Cast log confirms <strong>Healing Potion ×4</strong>, <strong>Restore Energy ×5</strong>, and <strong>Blackhand’s Breadth ×10</strong>."),
            ("Run 2 — Stratholme Clear 1 (1:06:29 · 5-man):", "<strong>851.2k damage</strong> (<strong>213.4 DPS</strong>, #1 in run), <strong>0 deaths</strong> across a sluggish 66-minute slog."),
            ("Run 3 — Stratholme Clear 2 (44:29 · 5-man):", "<strong>686.3k damage</strong> (<strong>257.1 DPS</strong>, #1 in run—43.7 DPS faster than Clear 1!), <strong>0 deaths</strong> in a crisp 44-minute blitz."),
            ("Combined 3-Run Ledger (2h 53m 01s):", "<strong>2.40m total damage</strong> (231.4 DPS, 45.44% active), <strong>246.4k damage taken</strong>, <strong>68 interrupts</strong>, <strong>8 dispels</strong>, <strong>2 deaths</strong> (both in UBRS; deathless across both Stratholmes)."),
        ],
        "well": [
            ("Single-handedly ran the Interrupt Department (68 kicks):", "While half the roster stood around watching enemy casters free-cast Fireballs and Shadow Bolts like it was a Gadgetzan fireworks show, Sorry landed <strong>68 of the entire report’s 106 interrupts (64.2%)</strong>—saving the healers piles of mana and saving the guild piles of repair gold."),
            ("Uncontested #1 DPS at ilvl 56 across all 3 runs:", "Out-damaged ilvl 62–63 teammates in UBRS (<strong>232.4 DPS</strong>) and surged to <strong>257.1 DPS</strong> when Aludra sped up Strat 2. That’s lean, high-margin goblin efficiency."),
            ("Actually spent copper on consumables:", "WCL’s summary Potions column printed 0 across the board, but Sorry’s UBRS cast log proves he drank <strong>4 Healing Potions</strong>, popped <strong>5 Restore Energy</strong>, and pressed <strong>Blackhand’s Breadth 10 times</strong>. Plus <strong>8 dispels</strong> and <strong>0 deaths</strong> in both Stratholmes!"),
        ],
        "fixes": [
            ("Stop eating late-UBRS burst (45:33 Fire Blast & 56:46 Mortal Strike):", "Two deaths in the last 17 minutes of UBRS put unnecessary copper into the blacksmith’s pocket. With <strong>Evasion</strong>, <strong>Vanish</strong>, and WoW Forever’s 2m-CD potions, neither Mortal Strike nor a stray Fire Blast should send a Rogue to the spirit healer."),
            ("Tighten UBRS downtime (38.21% active) & stack Forever double-imbues:", "38.21% active in UBRS means plenty of standing around between packs. In WoW Forever (1.60.1), <strong>Poisons STACK with Sharpening/Weightstones and Windfury Totem</strong>, and <strong>Expose Armor coexists with Sunder Armor</strong>—stack every copper of damage so clears finish faster."),
            ("Keep pressing cooldowns on trash & separate your 2m CDs:", "In Forever, <strong>Potions (2m CD)</strong> and <strong>Thistle Tea / Healthstones / Runes (separate 2m CD)</strong> don’t block each other, and <strong>Shank</strong> feeds free Energy into Blade Flurry cleaves. Keep that 257 DPS Strat 2 tempo rolling from pull 1!"),
        ],
    },
    {
        "num": 2,
        "name": "Aludra Vashai",
        "spec": "Fury Warrior (UBRS) / Prot Warrior 11/8/32 (Strat 2)",
        "ilvl": "ilvl 61–62",
        "role": "TANK / MELEE",
        "runs_label": "2 of 3 Runs (UBRS DPS + Strat 2 Tank)",
        "kpis": [
            ("Strat 2 Tank Pace", "44:29", "22m faster than Strat 1 · 0 deaths!"),
            ("Strat 2 Active / DPS", "76.78%", "198.4 DPS (529.7k) while tanking"),
            ("UBRS Fury Output", "182.5", "679.2k dmg · 40.41% active · 3 deaths"),
            ("Mitigation / Utility", "53.97%", "566.5k taken · 22 int. · 2 disp."),
        ],
        "opener": "Now THAT’S a Tale of Two Invoices! As a <strong>Prot Warrior (11/8/32, ilvl 61)</strong> in Strat 2, <strong>Aludra Vashai</strong> shaved a full <strong>22 minutes off the clock</strong> (44:29 vs Strat 1’s 1:06:29) at <strong>76.78% active</strong>, <strong>198.4 DPS</strong>, and <strong>0 deaths</strong>—pure Cartel gold! As an ilvl 62 <strong>Fury Warrior</strong> in UBRS, though, Aludra died <strong>3 times</strong> (Melee, Fire Blast, Conflagration) and got out-pumped by an ilvl 56 Rogue. Keep the shield on if Fury keeps billing us for repairs!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Fury DPS, ilvl 62):", "<strong>679.2k damage</strong> (<strong>182.5 DPS</strong>, 40.41% active), <strong>3 deaths</strong> (10:30 Melee, 45:51 Fire Blast, 56:51 Conflagration)."),
            ("Run 3 — Stratholme Clear 2 (44:29 · Prot Tank 11/8/32, ilvl 61):", "<strong>529.7k damage</strong> (<strong>198.4 DPS</strong>—higher DPS tanking than Fury in UBRS!, <strong>76.78% active</strong>), <strong>0 deaths</strong>, steering the whole 5-man to a 44:29 speed clear."),
            ("Combined 2-Run Ledger (Attended UBRS + Strat 2):", "<strong>1.21m total damage</strong>, <strong>566.5k damage taken</strong> (<strong>53.97% mitigated</strong>), <strong>47.9k self-healing</strong> (37.91% OH), <strong>22 interrupts</strong> (#2 in log), <strong>2 dispels</strong>, <strong>3 deaths</strong> (all in UBRS)."),
        ],
        "well": [
            ("Delivered a 22-minute overtime rebate in Strat 2 (44:29, 0 deaths):", "Cutting Stratholme from 1:06:29 down to 44:29 while posting <strong>76.78% active</strong> and <strong>198.4 DPS</strong> as the tank is the single biggest time-is-money win of the entire night."),
            ("Pulled real interrupt weight (22 kicks):", "Second only to Sorry Apslar (68), Aludra logged <strong>22 interrupts</strong> across his two runs—proving Warriors actually do have Pummel and Shield Bash bound on their bars."),
            ("Rock-solid mitigation & self-sustain:", "Soaked <strong>566.5k damage</strong> at <strong>53.97% mitigation</strong> with <strong>47.9k self-healing</strong> and zero Strat 2 deaths, showing strong Prot fundamentals in WoW Forever (+80% Defensive Stance threat, Thunder Clap in Defensive)."),
        ],
        "fixes": [
            ("Stop donating Fury repair gold in UBRS (3 deaths at ilvl 62):", "Dying to <strong>10:30 Melee</strong> (ripping aggro with <strong>no Blessing of Salvation in Forever</strong>!), <strong>45:51 Fire Blast</strong>, and <strong>56:51 Conflagration</strong> burned copper and dropped UBRS DPS to 182.5. Watch threat on pulls and step out of Drakkisath’s Conflagration!"),
            ("More Shield Slam dispels when tanking (only 2 total):", "In WoW Forever, <strong>Shield Slam carries a 50% offensive magic dispel on a 6s CD</strong>. Nvek squeezed 29 dispels out of his shield; Aludra only logged 2. Free offensive dispels save healer mana—use ’em!"),
            ("0 WCL Potions on the ledger—spend a silver to save a gold:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> and decoupled <strong>15-min Shield Wall / Recklessness</strong>. Also remember: <strong>Heroic Strike queuing no longer boosts off-hand hit</strong> in Forever, so spend Fury Rage cleanly on Bloodthirst/Whirlwind instead of stale Classic tricks."),
        ],
    },
    {
        "num": 3,
        "name": "Nvek Josben",
        "spec": "Protection Warrior (8/9/34)",
        "ilvl": "ilvl 57",
        "role": "TANK",
        "runs_label": "2 of 3 Runs (UBRS Tank + Strat 1 Tank)",
        "kpis": [
            ("Damage Taken", "822.4k", "54.59% mitigated · #1 tanked"),
            ("Utility Ledger", "29 / 10", "29 dispels (#2) · 10 interrupts"),
            ("Strat 1 Pace / Active", "1:06:29", "53.98% active · 132.8 DPS · 0 deaths"),
            ("Deaths (UBRS Only)", "2", "10:41 Shadow Bolt · 56:36 Melee"),
        ],
        "opener": "<strong>Nvek Josben</strong> (Prot Warrior 8/9/34, ilvl 57) soaked a mountain of punishment—<strong>822.4k damage taken at 54.59% mitigation</strong>—and quietly ranked <strong>#2 in the entire log with 29 dispels</strong> off his Shield Slam! Still, the goblin stopwatch doesn’t lie: Nvek’s Strat 1 tanking took <strong>1:06:29</strong> (22 full minutes slower than Aludra’s 44:29 Strat 2) at only <strong>53.98% active</strong>. Time is money, pal—pick up the pull tempo!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Main Tank):", "<strong>387.5k damage</strong> (<strong>104.1 DPS</strong>), <strong>2 deaths</strong> (10:41 Shadow Bolt while slammed by Blackhand Veterans/Elite/Dreadweaver + undispelled Curse of Thorns; 56:36 Melee)."),
            ("Run 2 — Stratholme Clear 1 (1:06:29 · Main Tank):", "<strong>529.9k damage</strong> (<strong>132.8 DPS</strong>, <strong>53.98% active</strong>), <strong>0 deaths</strong>—safe and steady, but 22 minutes slower than Strat 2."),
            ("Combined 2-Run Ledger (Attended UBRS + Strat 1):", "<strong>917.4k total damage</strong>, <strong>822.4k damage taken</strong> (<strong>54.59% mitigated</strong>), <strong>10 interrupts</strong>, <strong>29 dispels</strong> (Shield Slam value!), <strong>2 deaths</strong> (both in UBRS; deathless in Strat 1)."),
        ],
        "well": [
            ("Clinic on Shield Slam offensive dispels (29 dispels!):", "In WoW Forever, <strong>Shield Slam has a 50% magic dispel on a 6s CD</strong>, and Nvek milked it for <strong>29 dispels</strong>—#2 on the entire 12-player roster behind Resto Druid Sylvie. That’s squeezing every copper out of your kit!"),
            ("Durable mitigation (54.59%) & deathless Strat 1:", "Absorbed <strong>822.4k damage</strong> across two full dungeons with zero deaths in Stratholme and solid physical control on bosses."),
            ("Not entirely to blame for the 10:41 UBRS death:", "Yes, Nvek died to a 10:41 Shadow Bolt—but he was getting hammered by Blackhand Veterans, an Elite, and a Dreadweaver while sitting under an <strong>undispelled Curse of Thorns</strong> because Lumbro logged 0 dispels and casters went un-kicked."),
        ],
        "fixes": [
            ("Cut the 22-minute Stratholme overtime (53.98% vs Aludra’s 76.78% active):", "Strat 1 crawled to <strong>1:06:29</strong> while Strat 2 cleared in <strong>44:29</strong>. Almost 23 percentage points of active-time gap means too much standing between packs. Chain-pull while Sylvie’s mana holds—time is gold!"),
            ("Press Shield Bash more often (10 interrupts across 2h 08m):", "Ten interrupts across two full dungeons won’t stop <strong>50/76 un-interrupted Shadow Bolts</strong> or <strong>15/31 Fireballs</strong>. Line-of-sight caster packs or bash the Dreadweavers before they delete you at 10:41."),
            ("Zero WCL potions & passive Defensive DPS (104–133 DPS):", "Pop a cheap <strong>Healing Potion</strong> or <strong>Stoneshield</strong> when trash spikes hit (unlimited 2m CD in Forever!), and remember <strong>Power Word: Shield does NOT starve Warrior Rage</strong> in Forever—let Priests shield your openers while you pump Revenge/Shield Slam threat."),
        ],
    },
    {
        "num": 4,
        "name": "Sylvie Stormrider",
        "spec": "Restoration Druid (5/0/46)",
        "ilvl": "ilvl 57–61",
        "role": "HEALER",
        "runs_label": "All 3 Runs (UBRS + Strat 1 + Strat 2)",
        "kpis": [
            ("Total Healing", "1.60m", "154.2 HPS · 67.56% active"),
            ("Dispels Carried", "102", "60% of the entire log’s dispels!"),
            ("Overhealing", "51.25%", "48.2%–53.5% across 3 runs"),
            ("Deaths / Damage", "3 / 77.2k", "2 UBRS Melee · 1 Strat 2 Mind Flay"),
        ],
        "opener": "Somebody get <strong>Sylvie Stormrider</strong> (Resto Druid 5/0/46, ilvl 57–61) a Steamwheedle overtime bonus—and then dock her 5% for watering the pavement! Sylvie healed <strong>all three runs</strong> for a massive <strong>1.60m effective healing</strong> at <strong>67.56% active</strong> and carried the entire raid’s laundry with <strong>102 dispels</strong>. Still, <strong>51.25% overheal</strong> and 3 deaths (including the ONLY death in Strat 2, to Mind Flay!) mean there’s still copper leaking through the floorboards.",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Co-Healer):", "<strong>555.5k healing</strong> (<strong>149.2 HPS</strong>, <strong>53.50% OH</strong>, 61.05% active), <strong>2 deaths</strong> (10:59 Melee, 56:51 Melee)."),
            ("Run 2 — Stratholme Clear 1 (1:06:29 · Solo Healer):", "<strong>689.3k healing</strong> (<strong>172.8 HPS</strong>, <strong>48.23% OH</strong>), <strong>0 deaths</strong> carrying a 66-minute clear solo."),
            ("Run 3 — Stratholme Clear 2 (44:29 · Solo Healer):", "<strong>355.8k healing</strong> (<strong>133.3 HPS</strong>, <strong>53.00% OH</strong>), <strong>1 death</strong> (21:10 Mind Flay—the run’s sole casualty)."),
            ("Combined 3-Run Ledger (2h 53m 01s):", "<strong>1.60m total healing</strong> (154.2 HPS, <strong>51.25% OH</strong>, <strong>67.56% active</strong>), <strong>77.2k damage</strong>, <strong>102 dispels (#1 by a mile)</strong>, <strong>3 deaths</strong>."),
        ],
        "well": [
            ("Dispel Department CEO (102 dispels — 60.4% of the whole log!):", "While Sjock, Sirena, Shadory, and Lumbro combined for a big fat ZERO dispels, Sylvie scrubbed <strong>102 curses and poisons</strong> across 3 dungeons. Without her, half this roster would still be rotting in Stratholme."),
            ("Iron-lung endurance across 2h 53m (1.60m healing, 67.56% active):", "Solo-healed BOTH Stratholmes back-to-back after a chaotic 27-death UBRS, peaking at <strong>172.8 HPS</strong> in Strat 1 with zero personal deaths there."),
            ("Chipped in 77.2k damage on top of healing:", "Even contributed meaningful damage during lulls—a rare healer who understands that dead mobs deal 0 damage and save Cartel repair bills."),
        ],
        "fixes": [
            ("Trim the 51.25% overheal (especially 53.50% in UBRS vs Sjock’s 33.42%):", "Yes, in WoW Forever Resto Druid’s passive <strong>Bloom</strong> naturally bumps overheal when HoTs expire on topped players—we won’t cook the books on that—but <strong>53.5% OH</strong> still means heavy HoT/Wild Growth spam on full-HP bars. Downrank or cancel-cast when Sjock already topped them!"),
            ("Avoid the 21:10 Mind Flay & UBRS Melee ambushes (3 deaths):", "Dying twice to Melee in UBRS (10:59, 56:51) and once to Mind Flay in Strat 2 (21:10) was avoidable with tighter positioning, Barkskin, and calling for kicks/LoS."),
            ("0 WCL Potions on the ledger—drink mana/health pots on long nights:", "WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Keeping mana topped without long drink breaks is how you turn 66-minute Strats into 44-minute payday runs!"),
        ],
    },
    {
        "num": 5,
        "name": "Sjock Sparkypants",
        "spec": "Restoration Shaman (0/10/41)",
        "ilvl": "ilvl 60",
        "role": "HEALER",
        "runs_label": "1 of 3 Runs (UBRS Only)",
        "kpis": [
            ("UBRS Healing", "614.4k", "165.1 HPS (#1 in UBRS!)"),
            ("Overheal / Active", "33.42%", "Ultra-clean OH · 55.89% active"),
            ("Dispels (Purge/Cure)", "0", "0 Purge on 9/9 Demon Armor!"),
            ("UBRS Deaths / Int.", "3 / 2", "2 Earth Shocks · 3 UBRS deaths"),
        ],
        "opener": "First, fair accounting: <strong>Sjock Sparkypants</strong> (Resto Shaman 0/10/41, ilvl 60) ONLY attended Run 1 (UBRS), where he beat Sylvie on raw throughput (<strong>165.1 HPS</strong>, <strong>614.4k</strong>) with razor-sharp <strong>33.42% overheal</strong> and <strong>55.89% active</strong>! Now for the audit smackdown: <strong>ZERO dispels</strong> on a Shaman with Purge and Cure Poison/Disease, plus <strong>3 UBRS deaths</strong> (including a 12:26 Shield Charge!)—that’s leaving half your toolkit in the Booty Bay bank!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Only Run Attended):", "<strong>614.4k effective healing</strong> (<strong>165.1 HPS — #1 healer in UBRS</strong>), <strong>33.42% overheal</strong> (20 points cleaner than Sylvie’s 53.50%!), <strong>55.89% active</strong>, <strong>8.8k damage</strong>, <strong>2 interrupts</strong> (Earth Shock), <strong>0 dispels</strong>, <strong>3 deaths</strong> (10:23 Melee, 12:26 Shield Charge, 56:22 Melee)."),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend Strat 1 or Strat 2. Combined 3-run <code>boss=-2</code> averages do not apply—Sjock is audited strictly on his 1-hour UBRS shift."),
        ],
        "well": [
            ("#1 Healer in UBRS with textbook mana efficiency (33.42% OH):", "Pumped <strong>614.4k healing (165.1 HPS)</strong> while wasting only <strong>33.42%</strong> to overheal—using WoW Forever’s buffed <strong>Riptide → Chain Heal (+50% bonus)</strong> and Water Shield like a seasoned Cartel bookkeeper."),
            ("Actually pressed Earth Shock twice (2 interrupts):", "While five DPS players logged 0 interrupts, Sjock snuck in <strong>2 Earth Shock kicks</strong> from the healer slot. Respect!"),
            ("Solid 55.89% active time despite 3 deaths:", "Kept heals rolling through UBRS’s 27-death meat grinder and kept the group moving to a 0-wipe full clear."),
        ],
        "fixes": [
            ("Bind Purge, Cure Poison & Cure Disease (0 dispels is robbery!):", "A Shaman logging <strong>0 dispels</strong> while enemies kept <strong>9/9 Demon Armor</strong> buffs up is criminal negligence! In WoW Forever, <strong>Purge</strong> strips 2 magic buffs at R2, and <strong>Poison/Disease Cleansing Totems</strong> are 1s-GCD fire-and-forget insurance."),
            ("Stop eating Melee & Shield Charge (3 deaths: 10:23, 12:26, 56:22):", "Three deaths in 62 minutes—including getting trucked by a <strong>12:26 Shield Charge</strong>—means you’re standing too close to loose mobs or healing too early on sloppy pulls. Stay at max range and drop Stoneclaw/Earthbind if aggro breaks."),
            ("Zero potions on the ledger & free Forever Totem QoL:", "WoW Forever gives <strong>5-minute buff totems</strong>, <strong>1s totem GCD</strong>, <strong>Windfury Totem as a group buff</strong> (stacks with poisons/stones!), and <strong>unlimited 2m-CD potions</strong>. Drink a Mana/Healing Potion to avoid the next repair bill!"),
        ],
    },
    {
        "num": 6,
        "name": "Los Pants",
        "spec": "Shadow Priest",
        "ilvl": "ilvl 54–55",
        "role": "RANGED",
        "runs_label": "2 of 3 Runs (Strat 1 + Strat 2)",
        "kpis": [
            ("Total Damage", "1.11m", "139.5 S1 → 206.4 S2 (+48%!)"),
            ("Dispels", "23", "#3 in entire log (Dispel/Disease)"),
            ("VE Healing / Int.", "85.7k / 4", "61.47% OH (VE passive) · 4 int."),
            ("Deaths", "1", "Strat 1 24:22 Melee · 0 in S2"),
        ],
        "opener": "Look at that glow-up, friend! <strong>Los Pants</strong> (Shadow Priest, ilvl 54–55) skipped UBRS and clocked in for both Stratholmes, posting <strong>1.11m damage</strong>, <strong>23 clutch dispels</strong> (#3 in the whole log!), <strong>4 interrupts</strong>, and <strong>85.7k Vampiric Embrace healing</strong>—and jumped a massive <strong>+48% in DPS</strong> from Strat 1 (139.5) to Strat 2 (206.4)! Only one sloppy 24:22 Melee death in Strat 1 and a 0-potion column stop this from being a spotless Cartel contract.",
        "per_run": [
            ("Run 2 — Stratholme Clear 1 (1:06:29 · 5-man):", "<strong>556.4k damage</strong> (<strong>139.5 DPS</strong>), <strong>1 death</strong> (24:22 Melee—the ONLY death in Strat 1!)."),
            ("Run 3 — Stratholme Clear 2 (44:29 · 5-man):", "<strong>551.1k damage</strong> (<strong>206.4 DPS — #2 DPS in run</strong>, up +66.9 DPS over Strat 1!), <strong>0 deaths</strong>."),
            ("Combined 2-Run Ledger (Attended Strat 1 + Strat 2):", "<strong>1.11m total damage</strong>, <strong>85.7k healing</strong> (61.47% OH from Vampiric Embrace passive), <strong>23 dispels</strong>, <strong>4 interrupts</strong>, <strong>1 death</strong>."),
        ],
        "well": [
            ("Massive Strat 2 surge (+48% DPS, 206.4 DPS at ilvl 55):", "When Aludra picked up the pace in Strat 2, Los Pants matched it stride for stride—pumping <strong>206.4 DPS</strong> with zero deaths and carrying Shadow Weaving / Improved Mind Flay value."),
            ("Actually pressed Dispel Magic & Cure Disease (23 dispels!):", "Ranked <strong>#3 across all 12 players</strong> in dispels. In Stratholme, a Shadow Priest who strips Magic buffs/debuffs and Diseases (plus <strong>4 interrupts</strong>!) saves the healer tons of mana and time."),
            ("Passive party sustain (85.7k healing):", "In WoW Forever, <strong>Vampiric Embrace</strong> heals the party for 10% of Shadow damage (+100% self)—giving Sylvie 85.7k of free cushion (and yes, 61.47% OH is totally normal for VE, not a mana crime!)."),
        ],
        "fixes": [
            ("Don’t be the lone repair bill in Strat 1 (24:22 Melee death):", "Four teammates finished Strat 1 without a scratch, and Los Pants ate a <strong>24:22 Melee</strong> killing blow. Press <strong>Fade</strong> before Mind Blast rips aggro, and keep <strong>Power Word: Shield</strong> ready—remember, PW:S does <strong>NOT starve Warrior tanks of Rage</strong> in WoW Forever!"),
            ("Close the 66.9 DPS gap between slow runs and fast runs:", "139.5 DPS in Strat 1 vs 206.4 DPS in Strat 2 shows you have top-tier gear output when you stay locked in. Keep dots rolling, weave <strong>Shadow Word: Death</strong> on execute thresholds (watch the 30% backlash!), and minimize drink downtime."),
            ("0 WCL Potions—carry Mana Pots & Dark/Demonic Runes:", "WoW Forever separates <strong>Mana Potions (2m CD)</strong> from <strong>Runes/Healthstones (2m CD)</strong>. Drinking a cheap Mana Potion instead of sitting to drink after every third pack pays for itself in saved dungeon minutes!"),
        ],
    },
    {
        "num": 7,
        "name": "Pill Papa",
        "spec": "Shadow Priest",
        "ilvl": "ilvl 53",
        "role": "RANGED",
        "runs_label": "1 of 3 Runs (Strat 2 Only)",
        "kpis": [
            ("Strat 2 Damage", "481.3k", "180.3 DPS at ilvl 53!"),
            ("Deaths", "0", "ONLY deathless player in log!"),
            ("Dispels / Int.", "4 / 0", "4 dispels · 0 interrupts"),
            ("VE Healing", "37.7k", "58.85% OH (VE passive)"),
        ],
        "opener": "Hold the presses in Gadgetzan—we actually found ONE adventurer who didn’t hand the blacksmith a single copper! <strong>Pill Papa</strong> (Shadow Priest, ilvl 53) subbed in for Run 3 (Strat 2), posted a clean <strong>180.3 DPS (481.3k)</strong> despite being the second-lowest ilvl in the report, pitched in <strong>4 dispels</strong> and <strong>37.7k VE healing</strong>, and finished as the <strong>ONLY 0-death player in the entire 12-person log</strong>. Only 0 interrupts, 0 potions, and trailing co-Shadow Los Pants by 26 DPS give the auditor anything to grumble about!",
        "per_run": [
            ("Run 3 — Stratholme Clear 2 (44:29 · Only Run Attended):", "<strong>481.3k damage</strong> (<strong>180.3 DPS</strong>, ilvl 53), <strong>37.7k healing</strong> (58.85% OH via Vampiric Embrace), <strong>4 dispels</strong>, <strong>0 interrupts</strong>, <strong>0 deaths</strong>—the cleanest repair invoice of the entire night!"),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend UBRS or Strat 1. Evaluated strictly on his brisk 44:29 Strat 2 run—never dinged for missing the first two clears."),
        ],
        "well": [
            ("Zero repair bills — ONLY deathless player in the whole report (0 deaths!):", "While 11 other players racked up 29 combined deaths, Pill Papa kept his health bar above zero for all 44 minutes and 29 seconds of Strat 2. That’s Steamwheedle-grade fiscal responsibility!"),
            ("Punched above his ilvl 53 gear (180.3 DPS):", "Delivered <strong>481.3k damage</strong> in a sub-45-minute clear, helping Aludra’s Strat 2 squad finish 22 minutes faster than Strat 1."),
            ("Helped on dispels (4) & passive VE healing (37.7k):", "Didn’t tunnel-vision meters—helped scrub Stratholme Magic/Disease debuffs (note: Priests can’t dispel Poison in Forever) and fed 37.7k passive Vampiric Embrace healing into the party."),
        ],
        "fixes": [
            ("Step up on Interrupts & Dispels (0 kicks, 4 dispels vs Los Pants’s 23):", "Los Pants logged 23 dispels and 4 interrupts across his Strats; Pill Papa logged <strong>0 interrupts</strong> and 4 dispels. Grab <strong>Silence</strong> if Shadow-talented and help strip enemy Magic buffs/Diseases so Sylvie stays off the floor!"),
            ("Close the 26.1 DPS gap behind twin Shadow Priest Los Pants (180.3 vs 206.4):", "Note a sneaky WoW Forever mechanic: <strong>Shadow Weaving benefits ONLY the casting Priest</strong> (3%/stack) and <strong>Dark Inspiration doesn’t stack</strong> across two Shadow Priests—so keep your own Weaving stacked early and watch <strong>Shadow Word: Death</strong> executes."),
            ("0 WCL Potions—spend a few silver on Mana Pots:", "Even a deathless run gets faster with <strong>unlimited 2m-CD Mana Potions</strong> and <strong>Fear Ward</strong> (universal for all Priests in Forever, doesn’t break Shadowform!)."),
        ],
    },
    {
        "num": 8,
        "name": "Exige Grimshadow",
        "spec": "Affliction Warlock",
        "ilvl": "ilvl 52–53",
        "role": "RANGED",
        "runs_label": "2 of 3 Runs (UBRS + Strat 1)",
        "kpis": [
            ("Total Damage", "1.15m", "126.1 UBRS → 170.6 Strat 1"),
            ("Deaths (UBRS)", "4", "Tied #1 worst repair bill!"),
            ("Damage Taken", "266.8k", "More than Rogue Sorry (246.4k)!"),
            ("Interrupts / Dispels", "0 / 1", "0 kicks · 1 dispel · 0 WCL pots"),
        ],
        "opener": "Oy, get the goblin medic—and a bill collector! <strong>Exige Grimshadow</strong> (Affliction Warlock, ilvl 52–53) tied for the <strong>worst repair bill in the entire log with 4 deaths</strong>—ALL FOUR in UBRS, and ALL FOUR to Melee/Cleave—while soaking <strong>266.8k damage taken</strong> (more than Combat Rogue Sorry Apslar across 3 runs!). Give him credit for bouncing back in Strat 1 (<strong>170.6 DPS</strong>, <strong>0 deaths</strong>), but 0 interrupts, 1 dispel, and 0 Healthstones/potions on the ledger won’t fly with the Cartel!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · 10-man):", "<strong>469.2k damage</strong> (<strong>126.1 DPS</strong> — lowest DPS in UBRS), <strong>4 deaths</strong> (9:50 Melee, 33:15 Melee, 53:19 Melee, 56:50 Cleave)."),
            ("Run 2 — Stratholme Clear 1 (1:06:29 · 5-man):", "<strong>680.4k damage</strong> (<strong>170.6 DPS</strong> — #2 DPS in Strat 1, +44.5 DPS jump!), <strong>0 deaths</strong>."),
            ("Combined 2-Run Ledger (Attended UBRS + Strat 1):", "<strong>1.15m total damage</strong> (110.7 combined DPS, 27.62% combined active), <strong>266.8k damage taken</strong>, <strong>0 interrupts</strong>, <strong>1 dispel</strong>, <strong>4 deaths</strong> (all in UBRS)."),
        ],
        "well": [
            ("Clean Stratholme redemption arc (170.6 DPS, 0 deaths):", "Shook off the UBRS disaster completely in Strat 1—jumping <strong>+44.5 DPS</strong> to <strong>680.4k damage</strong> (#2 in the run) without dying a single time across 66 minutes."),
            ("Solid sustained output at lowest ilvl (52–53):", "At ilvl 52–53 (lowest in the report), pumping 680.4k in Strat 1 shows Affliction’s WoW Forever toolkit—<strong>Wrack</strong> accelerating Corruption/Siphon Life/Bane of Agony by 100%—works great once you stay alive!"),
            ("Actually found the Dispel button once (1 dispel):", "Hey, 1 Felhunter Devour Magic beats the five players who logged 0—baby steps, friend!"),
        ],
        "fixes": [
            ("Stop face-tanking UBRS trash (4 Melee/Cleave deaths & 266.8k taken!):", "You’re a cloth caster, not a Prot Warrior! Dying at <strong>9:50 Melee</strong>, <strong>33:15 Melee</strong>, <strong>53:19 Melee</strong>, and <strong>56:50 Cleave</strong> (with <strong>no Blessing of Salvation in Forever</strong>) means you’re dotting before the tank locks threat or standing in melee cleave arcs. Give Nvek 2 globals!"),
            ("0 Interrupts & only 1 Dispel—put your Felhunter to work:", "With <strong>50/76 Shadow Bolts</strong> and <strong>15/31 Fireballs</strong> going un-kicked and <strong>9/9 Demon Armors</strong> left up, a Felhunter brings <strong>Spell Lock</strong> AND <strong>Devour Magic (8s CD)</strong>—both friendly and offensive magic dispels!"),
            ("Zero Healthstones/Potions on the ledger & Forever Spellstone stacking:", "A Warlock in a 0-potion, 0-Healthstone summary log is like a goblin who forgot to charge interest! Pass out <strong>Healthstones</strong> (separate 2m CD from Potions in Forever), use <strong>Curse of the Elements</strong> (Curse of Shadows is gone!), and stack <strong>Spellstone + Wizard Oil</strong>!"),
        ],
    },
    {
        "num": 9,
        "name": "Kaze Moonstalker",
        "spec": "Beast Mastery Hunter",
        "ilvl": "ilvl 63",
        "role": "RANGED",
        "runs_label": "1 of 3 Runs (UBRS Only)",
        "kpis": [
            ("UBRS Damage", "786.5k", "211.3 DPS (#2 in UBRS!)"),
            ("UBRS Active Time", "37.31%", "Room to tighten uptime"),
            ("Gear Level", "ilvl 63", "#1 highest ilvl in entire log"),
            ("Deaths", "1", "1:00:38 Conflagration (Drakk)"),
        ],
        "opener": "Well, well—<strong>Kaze Moonstalker</strong> (BM Hunter, ilvl 63) rolled into UBRS wearing the <strong>highest ilvl gear in the entire 12-person report</strong>, cruised to <strong>#2 DPS in UBRS (211.3 DPS, 786.5k)</strong>, and kept his repair bill down to just <strong>1 death</strong>! Still, the Steamwheedle bean-counters have sharp eyes: getting out-damaged by an ilvl 56 Rogue (Sorry’s 232.4 DPS) while sitting at <strong>37.31% active</strong> and eating a late 1:00:38 Conflagration means you left gold on the table!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Only Run Attended):", "<strong>786.5k damage</strong> (<strong>211.3 DPS — #2 DPS in UBRS</strong>), <strong>37.31% active</strong>, <strong>0 interrupts</strong>, <strong>0 dispels</strong> (normal for BM Hunter in UBRS), <strong>1 death</strong> (1:00:38 Conflagration near the end of the run)."),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend Strat 1 or Strat 2. Audited strictly on UBRS—and we won’t falsely roast a BM Hunter for 0 kicks/dispels (no kick in kit; Tranq Shot is Frenzy-only)."),
        ],
        "well": [
            ("#2 DPS in UBRS (786.5k / 211.3 DPS):", "Anchored the ranged damage profile across the full 62-minute clear, putting 182k+ distance ahead of both Ret Paladins and 287k ahead of Lumbro Jack."),
            ("Lowest death count in the 27-death UBRS bloodbath (1 death):", "While the UBRS squad averaged 2.7 deaths per player, Kaze survived over an hour of Blackrock Spire chaos before finally getting clipped at <strong>1:00:38</strong>. That’s smart Feign Death and range discipline!"),
            ("Consistent BM pet + ranged pressure:", "In WoW Forever, BM pets inherit Hunter stats/hit and <strong>Summon Hawk</strong> adds extra punch—keeping Kaze reliably near the top of the meters without stressing the healers."),
        ],
        "fixes": [
            ("Earn that ilvl 63 paycheck (37.31% active & behind ilvl 56 Sorry):", "You out-geared Sorry Apslar by <strong>7 item levels</strong> and still trailed him by <strong>21.1 DPS</strong> (211.3 vs 232.4). At <strong>37.31% active</strong>, tightening pull-to-pull Auto Shot uptime (remember Forever’s <strong>0.5s stand-still rule for Auto Shot</strong>!) and weaving <strong>in-combat Explosive/Frost Traps (30s CD)</strong> will easily push you past 240+ DPS."),
            ("Don’t eat a 1:00:38 Conflagration right at the finish line:", "Making it 60 full minutes deathless only to fry in Conflagration at 1:00:38 is like dropping your coin purse at the Booty Bay dock! Keep max range on Drakkisath and pre-position away from melee Conflag targets."),
            ("0 WCL Potions—fuel your mana & burst:", "WoW Forever allows <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for Runes/Healthstones. Remember <strong>Aimed Shot and Multi-Shot share a cooldown</strong> in Forever—pick Multi-Shot on 3+ UBRS trash packs for huge cleave ROI!"),
        ],
    },
    {
        "num": 10,
        "name": "Sirena Celese",
        "spec": "Retribution Paladin",
        "ilvl": "ilvl 55",
        "role": "MELEE",
        "runs_label": "1 of 3 Runs (UBRS Only)",
        "kpis": [
            ("UBRS Damage", "604.2k", "162.3 DPS (tied twin Shadory!)"),
            ("Cleanse / Dispels", "0", "0 Cleanse across 62 minutes!"),
            ("UBRS Deaths", "3", "10:58 · 55:56 MS · 57:07 Melee"),
            ("Potions / Int.", "0 / 0", "0 WCL pots · 0 interrupts"),
        ],
        "opener": "Wait a second—did somebody photocopy the invoice?! <strong>Sirena Celese</strong> (Ret Paladin, ilvl 55) logged <strong>604.2k damage (162.3 DPS)</strong>, <strong>0 dispels</strong>, and <strong>3 deaths</strong>—virtually identical down to the decimal with twin Ret Paladin Shadory Santigold (603.9k)! Solid mid-pack melee output for ilvl 55, sure, but logging <strong>ZERO Cleanse dispels</strong> on a Paladin while eating <strong>3 melee deaths</strong> (including TWO deaths 71 seconds apart at 55:56 and 57:07!) is bleeding Cartel copper!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Only Run Attended):", "<strong>604.2k damage</strong> (<strong>162.3 DPS</strong>, edged out Shadory by literally 300 damage!), <strong>0 interrupts</strong>, <strong>0 dispels</strong>, <strong>3 deaths</strong> (10:58 Melee, 55:56 Mortal Strike, 57:07 Melee)."),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend Strat 1 or Strat 2. Audited strictly on UBRS—and we won’t ding a Ret Paladin for lacking Kick, since Paladins don’t have a short-CD melee interrupt."),
        ],
        "well": [
            ("Steady mid-pack DPS for ilvl 55 (604.2k / 162.3 DPS):", "Out-damaged both ilvl 60 Feral Druid Lumbro Jack (+105k!) and Warlock Exige (+135k) in UBRS, delivering dependable 2H Ret cleave with baseline <strong>Consecration</strong> and <strong>Unsealed Wrath</strong>."),
            ("No Salvation, no problem—kept swinging through 62 minutes:", "In WoW Forever, <strong>Blessing of Salvation is GONE</strong>, so melee have to manage natural threat while keeping Seals active (Judgement no longer consumes Seals in Forever!)."),
            ("Won the Twin Ret Paladin tiebreaker by 300 damage:", "604.2k vs Shadory’s 603.9k—that’s a 0.05% margin, which in goblin accounting still counts as winning the bet!"),
        ],
        "fixes": [
            ("Press Cleanse! (0 dispels on a Paladin is theft of wages):", "Paladins carry <strong>Cleanse (Magic, Poison, Disease)</strong>—one of the strongest dispel buttons in WoW Forever! Logging <strong>0 dispels</strong> across 62 minutes while Sylvie worked overtime is inexcusable. One GCD of Cleanse saves a death!"),
            ("Stop dying twice in 71 seconds (55:56 Mortal Strike & 57:07 Melee + 10:58 Melee):", "Three melee deaths in UBRS—two back-to-back near the end—mean you’re standing in front of Mortal Strike mobs (parry-hasting them!) or sitting on your defensives. You have <strong>Divine Shield</strong>, <strong>Blessing of Protection</strong>, and a <strong>20-minute Lay on Hands</strong> in Forever—use them!"),
            ("0 WCL Potions—drink a pot before you hit the floor:", "In WoW Forever, <strong>Healing/Mana/Frenzy Potions are unlimited per fight (2m CD)</strong>. Spending 20 silver on a Healing Potion beats paying 4 gold to the Blackrock repair anvil!"),
        ],
    },
    {
        "num": 11,
        "name": "Shadory Santigold",
        "spec": "Retribution Paladin",
        "ilvl": "ilvl 55",
        "role": "MELEE",
        "runs_label": "1 of 3 Runs (UBRS Only)",
        "kpis": [
            ("UBRS Damage", "603.9k", "162.3 DPS (300 behind Sirena!)"),
            ("Cleanse / Dispels", "0", "0 Cleanse across 62 minutes!"),
            ("UBRS Deaths", "3", "9:27 · 11:01 · 56:56 (all Melee)"),
            ("Potions / Int.", "0 / 0", "0 WCL pots · 0 interrupts"),
        ],
        "opener": "Double vision in Booty Bay! <strong>Shadory Santigold</strong> (Ret Paladin, ilvl 55) turned in the exact twin carbon-copy of Sirena’s ledger: <strong>603.9k damage (162.3 DPS)</strong>, <strong>0 dispels</strong>, and <strong>3 Melee deaths</strong>—including dying TWICE inside the first 11 minutes (9:27 and 11:01)! Respectable ilvl-55 damage once upright, but a Paladin with <strong>0 Cleanse casts</strong> and a hat-trick of pure Melee deaths is subsidizing the blacksmith’s retirement fund!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Only Run Attended):", "<strong>603.9k damage</strong> (<strong>162.3 DPS</strong>, trailing twin Ret Sirena by 300 dmg), <strong>0 interrupts</strong>, <strong>0 dispels</strong>, <strong>3 deaths</strong> (9:27 Melee, 11:01 Melee, 56:56 Melee — 100% Melee killing blows!)."),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend Strat 1 or Strat 2. Audited strictly on UBRS; like Sirena, judged on Cleanse/survival/DPS rather than melee kicks."),
        ],
        "well": [
            ("Solid ilvl 55 damage output (603.9k / 162.3 DPS):", "Matched Sirena hit-for-hit and easily out-damaged ilvl 60 Feral Druid Lumbro (+104.7k) and Affliction Warlock Exige (+134.7k) while bringing Paladin Blessings/Auras."),
            ("Long clean stretch between 11:01 and 56:56:", "After a rough opening 11 minutes, Shadory went <strong>45 straight minutes without dying</strong> through Rend and The Beast—showing you CAN play clean melee when you respect tank threat."),
            ("Strong baseline Forever Ret value:", "Kept steady Holy + physical pressure rolling with Forever’s reworked Seals (Judgement no longer consumes Seals) and baseline Consecration."),
        ],
        "fixes": [
            ("Two Melee deaths by 11:01 (9:27, 11:01, plus 56:56 Melee):", "All three deaths were pure <strong>Melee</strong>! With <strong>no Blessing of Salvation in WoW Forever</strong>, opening with heavy Holy burst before Nvek establishes threat gets you flattened. Wait 2 seconds, stand BEHIND mobs (no parry-haste!), and bubble/BoP before you kiss the stone!"),
            ("Bind Cleanse! (0 dispels across 62 minutes):", "Between Sirena and Shadory, two Paladins logged <strong>ZERO Cleanse casts</strong> in a 62-minute dungeon full of Magic/Poison/Disease debuffs. Cleanse costs pennies in mana and saves gold in repairs!"),
            ("0 WCL Potions & unused 20m Lay on Hands:", "In WoW Forever, <strong>Lay on Hands is a 20-minute cooldown</strong> (not 1 hour!), and <strong>Potions have an unlimited 2m CD</strong>. You could have popped Lay on Hands three times in UBRS alone—stop hoarding cooldowns like a miser!"),
        ],
    },
    {
        "num": 12,
        "name": "Lumbro Jack",
        "spec": "Feral Druid",
        "ilvl": "ilvl 60",
        "role": "MELEE",
        "runs_label": "1 of 3 Runs (UBRS Only)",
        "kpis": [
            ("UBRS Active Time", "31.29%", "LOWEST DPS active % in UBRS!"),
            ("UBRS Damage", "499.2k", "134.1 DPS at ilvl 60!"),
            ("UBRS Deaths", "4", "Tied #1 worst repair bill!"),
            ("Dispels / Int.", "0 / 0", "0 Remove Curse · 0 pots"),
        ],
        "opener": "HOO BOY—pull up a chair, because the Steamwheedle Cartel is launching a full tax investigation into <strong>Lumbro Jack</strong> (Feral Druid, ilvl 60)! Showing up in <strong>ilvl 60 gear</strong> (4–5 ilvls above Sorry, Sirena, and Shadory) only to post the <strong>LOWEST DPS active time in UBRS (31.29%)</strong>, <strong>134.1 DPS (499.2k)</strong>, <strong>0 dispels</strong> (leaving Nvek to die under Curse of Thorns!), and <strong>4 deaths</strong>—including avoidable Fire Nova AND Conflagration—is a masterclass in burning Cartel time and gold!",
        "per_run": [
            ("Run 1 — Upper Blackrock Spire (1:02:02 · Only Run Attended):", "<strong>499.2k damage</strong> (<strong>134.1 DPS</strong> — beat only ilvl 52 Exige and Tank Nvek), <strong>31.29% active (lowest DPS uptime in UBRS!)</strong>, <strong>0 interrupts</strong>, <strong>0 dispels</strong>, <strong>4 deaths</strong> (10:09 Melee, 43:22 Fire Nova, 49:58 Melee, 56:21 Conflagration)."),
            ("Attendance Note (Fair Goblin Ledger):", "Did NOT attend Strat 1 or Strat 2. Every single number above is strictly from his 62-minute UBRS shift—no multi-run math distortion here!"),
        ],
        "well": [
            ("Still brought Feral group value & crossed ~500k:", "Even on a rough night, Feral Druids bring <strong>Leader of the Pack / Mark of the Wild / Faerie Fire</strong> utility and hit <strong>499.2k</strong> to help secure a 0-wipe UBRS clear."),
            ("Huge upside already sitting in your bags (ilvl 60):", "You already have the <strong>ilvl 60 gear</strong>—you don’t need a single loot drop to jump from 134 DPS to 210+ DPS. Just staying alive and raising active time from 31% to 50%+ fixes almost the whole invoice!"),
            ("Zero Strat repair bills (by skipping Strat):", "Look, the goblin auditor had to dig for a third silver lining—and staying out of Stratholme technically saved you from death #5!"),
        ],
        "fixes": [
            ("Get off the floor & wake up! (31.29% active & 4 avoidable deaths):", "Dying to <strong>10:09 Melee</strong>, <strong>43:22 Fire Nova</strong>, <strong>49:58 Melee</strong>, and <strong>56:21 Conflagration</strong> means you spent half the run inspecting the ceiling! Watch aggro (no Salvation in Forever), step out of Fire Nova/Conflagration, and stay swinging on pull!"),
            ("ZERO Dispels while tank Nvek died under Curse of Thorns (10:41):", "Druids have <strong>Remove Curse</strong> and <strong>Abolish/Cure Poison</strong>—and Sylvie had to solo-carry curses while you logged <strong>0 dispels</strong>! Shift out for 1 second to decurse your tank so you don’t wipe the run."),
            ("Use Forever’s Feral QoL (in-form potions & Weapon Stones!):", "No Classic excuses here! In WoW Forever (1.60.1), <strong>Feral Druids CAN drink potions/runes WITHOUT leaving Cat/Bear form</strong> (unlimited 2m CD!), and <strong>Sharpening Stones / Weightstones scale Feral damage</strong>. Slap a stone on your weapon, pop a potion to live, and earn that ilvl 60 paycheck!"),
        ],
    },
]

def render_roster_table():
    rows_html = []
    for name, spec, role, runs, ilvl, output, intr, disp, deaths in roster_rows:
        rc = ROLE_CLASS[role]
        rows_html.append(f"""
        <tr>
          <td class="col-name"><strong>{name}</strong><br><span class="sub-spec">{spec}</span></td>
          <td><span class="role-pill {rc}">{role}</span></td>
          <td class="col-runs">{runs}</td>
          <td class="num">{ilvl}</td>
          <td class="col-stat">{output}</td>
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
    per_run_html = "\n".join(
        f"""<li><span class="lead">{lead}</span> {body}</li>"""
        for lead, body in p["per_run"]
    )
    well_html = "\n".join(
        f"""<li><span class="lead-well">{lead}</span> {body}</li>"""
        for lead, body in p["well"]
    )
    fixes_html = "\n".join(
        f"""<li><span class="fix-num">{i}</span><div class="fix-body"><span class="lead-fix">{lead}</span> {body}</div></li>"""
        for i, (lead, body) in enumerate(p["fixes"], 1)
    )
    last_cls = " last-page" if page_num == 13 else ""
    return f"""
    <section class="page{last_cls}">
      <div class="page-inner">
        <header class="player-header">
          <div class="ph-left">
            <div class="ph-eyebrow">STEAMWHEEDLE CARTEL AUDIT · UBRS &amp; STRATHOLME (×2) · #{p['num']} OF 12</div>
            <div class="ph-title-row">
              <h1>{p['name']}</h1>
              <span class="role-pill {rc}">{p['role']}</span>
            </div>
            <div class="ph-meta">{p['spec']} &nbsp;·&nbsp; <strong>{p['ilvl']}</strong> &nbsp;·&nbsp; {p['runs_label']} &nbsp;·&nbsp; Sun, Dec 20, 2026</div>
          </div>
          <div class="kpi-strip">
            {kpis_html}
          </div>
        </header>

        <div class="opener-box">
          {p['opener']}
        </div>

        <div class="section">
          <h2 class="sec-title sec-boss"><span class="sec-bar bar-navy"></span>Per-Run Numbers</h2>
          <ul class="boss-list">
            {per_run_html}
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
          <span>Steamwheedle Cartel Audit · UBRS &amp; Stratholme ×2 (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL b4NjtX6WRhDmQZAY</span>
          <span>Page {page_num} of 13</span>
        </footer>
      </div>
    </section>
    """

player_pages_html = "\n".join(render_player_page(p, i + 2) for i, p in enumerate(players))

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>UBRS &amp; Stratholme (×2) — Goblin Roast &amp; Cartel Audit · Sunday, Dec 20, 2026</title>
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
    padding: 0.38in 0.44in 0.32in 0.44in;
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
    padding: 13px 18px 12px 18px;
    margin-bottom: 9px;
  }}
  .cover-eyebrow {{
    font-size: 7.2pt;
    letter-spacing: 1.25px;
    text-transform: uppercase;
    color: #93c5fd;
    font-weight: 600;
    margin-bottom: 2px;
  }}
  .cover-title {{
    font-size: 14.2pt;
    font-weight: 800;
    letter-spacing: -0.3px;
    line-height: 1.16;
    margin-bottom: 3px;
  }}
  .cover-sub {{
    font-size: 7.8pt;
    color: #cbd5e1;
  }}

  .summary-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 7px;
    margin-bottom: 8px;
  }}
  .stat-card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1e3a5f;
    border-radius: 6px;
    padding: 6px 8px;
  }}
  .stat-card.accent-green {{ border-top-color: #059669; }}
  .stat-card.accent-amber {{ border-top-color: #d97706; }}
  .stat-card.accent-red {{ border-top-color: #dc2626; }}
  .stat-label {{
    font-size: 6.6pt;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #64748b;
    font-weight: 700;
    margin-bottom: 1.5px;
  }}
  .stat-val {{
    font-size: 12pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .stat-sub {{
    font-size: 6.9pt;
    color: #475569;
    margin-top: 1.5px;
  }}

  .encounter-strip {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 7px;
    margin-bottom: 8px;
  }}
  .enc-box {{
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 6px 8px;
    background: #ffffff;
  }}
  .enc-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 4px;
    margin-bottom: 2.5px;
  }}
  .enc-name {{
    font-size: 7.9pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.15;
  }}
  .enc-tag {{
    font-size: 6.1pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 10px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    white-space: nowrap;
  }}
  .tag-kill {{ background: #d1fae5; color: #065f46; border: 1px solid #6ee7b7; }}
  .tag-mixed {{ background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }}
  .tag-red {{ background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }}
  .enc-desc {{
    font-size: 6.9pt;
    color: #475569;
    line-height: 1.28;
  }}

  .cover-sec-title {{
    font-size: 8.8pt;
    font-weight: 800;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  table.roster-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.2pt;
    margin-bottom: 3.5px;
    border: 1px solid #cbd5e1;
  }}
  table.roster-table thead th {{
    background: #0f172a;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
    padding: 4px 5px;
    font-size: 6.5pt;
    text-transform: uppercase;
    letter-spacing: 0.35px;
  }}
  table.roster-table thead th.num {{ text-align: right; }}
  table.roster-table tbody td {{
    padding: 2.9px 5px;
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
  table.roster-table td.col-name {{ line-height: 1.13; }}
  table.roster-table td.col-runs {{
    font-size: 6.6pt;
    color: #334155;
    font-weight: 600;
    white-space: nowrap;
  }}
  .sub-spec {{
    font-size: 6.3pt;
    color: #64748b;
  }}
  .col-stat {{
    font-weight: 600;
    color: #1e293b;
    white-space: nowrap;
  }}
  .table-footnote {{
    font-size: 6.5pt;
    color: #64748b;
    margin-bottom: 8px;
    line-height: 1.26;
  }}

  .takeaways-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
  }}
  .takeaway-card {{
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-left: 3.5px solid #d97706;
    border-radius: 6px;
    padding: 6.5px 8.5px;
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
    font-size: 6.4pt;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #92400e;
    margin-bottom: 1.5px;
  }}
  .tk-red .tk-num {{ color: #991b1b; }}
  .tk-navy .tk-num {{ color: #1e3a5f; }}
  .tk-title {{
    font-size: 7.9pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 2.5px;
    line-height: 1.18;
  }}
  .tk-body {{
    font-size: 7.0pt;
    color: #334155;
    line-height: 1.28;
  }}

  /* Role Pills */
  .role-pill {{
    display: inline-block;
    font-size: 6.1pt;
    font-weight: 800;
    letter-spacing: 0.4px;
    padding: 1.5px 5.5px;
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
    font-size: 8.3pt;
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
    padding: 5.5px 8px;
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
    font-size: 6.85pt;
    color: #475569;
  }}

  .opener-box {{
    background: #f1f5f9;
    border-left: 4px solid #1e3a5f;
    border-radius: 0 6px 6px 0;
    padding: 8.5px 11px;
    font-size: 8.65pt;
    line-height: 1.4;
    color: #0f172a;
    margin-bottom: 11px;
  }}

  .section {{
    margin-bottom: 11px;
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
    margin-bottom: 6px;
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
    margin-bottom: 5.5px;
    font-size: 8.35pt;
    line-height: 1.38;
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
    margin-bottom: 5.5px;
    font-size: 8.35pt;
    line-height: 1.38;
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
    font-size: 8.35pt;
    line-height: 1.38;
    color: #1e293b;
  }}
  .fix-num {{
    flex-shrink: 0;
    width: 16.5px;
    height: 16.5px;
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
    font-size: 6.8pt;
    color: #64748b;
  }}
</style>
</head>
<body>

  <!-- PAGE 1: COVER / MULTI-RUN LEDGER -->
  <section class="page">
    <div class="page-inner">
      <div class="cover-banner">
        <div class="cover-eyebrow">STEAMWHEEDLE CARTEL AUDIT OFFICE · BOOTY BAY &amp; GADGETZAN · WOW FOREVER (1.60.1)</div>
        <div class="cover-title">UBRS &amp; Stratholme (×2) — Goblin Roast &amp; Cartel Audit · Sun, Dec 20, 2026</div>
        <div class="cover-sub">“Time is money, friend!” &nbsp;·&nbsp; 3/3 Clears (0 Wipes) &nbsp;·&nbsp; 2h 53m 01s Logged (10,381.4s) &nbsp;·&nbsp; 12 Unique Players (Avg ilvl 56.90) &nbsp;·&nbsp; WCL b4NjtX6WRhDmQZAY</div>
      </div>

      <div class="summary-grid">
        <div class="stat-card accent-green">
          <div class="stat-label">Dungeon Payout</div>
          <div class="stat-val">3 / 3 Kills</div>
          <div class="stat-sub">0 wipes · UBRS + Strat ×2</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Combined Damage</div>
          <div class="stat-val">9.85m</div>
          <div class="stat-sub">948.6 DPS · 106 interrupts</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Effective Healing</div>
          <div class="stat-val">2.47m</div>
          <div class="stat-sub">237.8 HPS · 169 dispels</div>
        </div>
        <div class="stat-card accent-red">
          <div class="stat-label">Repair Bill &amp; Pots</div>
          <div class="stat-val">29 Deaths</div>
          <div class="stat-sub">17 Melee · 0 WCL pots* (cast note)</div>
        </div>
      </div>

      <div class="encounter-strip">
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Run 1 · Upper Blackrock Spire</span>
            <span class="enc-tag tag-red">1:02:02 · 27D</span>
          </div>
          <div class="enc-desc">6:50 PM CT · 10 players · <strong>4.91m dmg</strong> (1,318.6 DPS). <strong>27 of 29 deaths</strong> happened here—blacksmith’s dream shift!</div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Run 2 · Stratholme Clear 1</span>
            <span class="enc-tag tag-mixed">1:06:29 · 1D</span>
          </div>
          <div class="enc-desc">8:42 PM CT · 5 players (Nvek Tank, Sylvie, Sorry, Exige, Los Pants). 1 death (Los Pants 24:22 Melee). <strong>22m overtime vs Clear 2!</strong></div>
        </div>
        <div class="enc-box">
          <div class="enc-head">
            <span class="enc-name">Run 3 · Stratholme Clear 2</span>
            <span class="enc-tag tag-kill">44:29 · 1D</span>
          </div>
          <div class="enc-desc">10:03 PM CT · 5 players (Aludra Tank, Sylvie, Sorry, Los Pants, Pill Papa). 1 death (Sylvie 21:10 Mind Flay). <strong>Brisk Cartel pace!</strong></div>
        </div>
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-navy"></span>12-Player Cartel Payroll &amp; Performance Ledger (Audited Strictly by Attended Runs!)</div>
      <table class="roster-table">
        <thead>
          <tr>
            <th>Player &amp; Spec</th>
            <th>Role</th>
            <th>Runs</th>
            <th class="num">ilvl</th>
            <th>Primary Output (Attended Runs)</th>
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
        Audited Ledger: Warcraft Logs Forever report <strong>b4NjtX6WRhDmQZAY</strong> ("Strat", Sun Dec 20, 2026, uploaded by StoneMonkeyKing). Covers 3 separate full-dungeon clears (UBRS <code>fight=3</code>, Strat 1 <code>fight=5</code>, Strat 2 <code>fight=14</code>; 10,381.4s total; 2.55m dmg taken). Fair Accounting Rule: single-run and two-run players are judged strictly on the run(s) they attended—never penalized for 3-run combined averages! *WCL summary Potions column = 0 for all 12, though Sorry Apslar’s UBRS cast log shows 4 Healing Potions, 5 Restore Energy, and 10 Blackhand’s Breadth.
      </div>

      <div class="cover-sec-title"><span class="sec-bar bar-amber"></span>Three Cartel Auditor Takeaways (Stop Burning Time &amp; Copper!)</div>
      <div class="takeaways-grid">
        <div class="takeaway-card tk-red">
          <div class="tk-num">Audit Finding 1 · Overtime &amp; Repairs</div>
          <div class="tk-title">27 UBRS Deaths &amp; 22m Strat Overtime</div>
          <div class="tk-body">UBRS caused <strong>93% of all deaths (27/29; 17 Melee overall)</strong>, and Strat 1 dragged to <strong>1:06:29</strong>—a full <strong>22 minutes slower</strong> than Aludra’s 44:29 Strat 2 blitz. Time is money, friend: tighten pulls and stop eating avoidable Melee, Fire Nova, and Conflagration!</div>
        </div>
        <div class="takeaway-card">
          <div class="tk-num">Audit Finding 2 · Utility Freeloaders</div>
          <div class="tk-title">Kicks &amp; Dispels Carried by 3 Players</div>
          <div class="tk-body">Sorry (68) &amp; Aludra (22) did <strong>85% of interrupts</strong> while Fireball (15/31), Shadow Bolt (50/76), and Lightning Bolt (23/28) rained free. Sylvie (102), Nvek (29), &amp; Los Pants (23) did <strong>91% of dispels</strong> while Sjock, Sirena, Shadory &amp; Lumbro logged <strong>0</strong>—leaving 9/9 Demon Armor &amp; Nvek’s fatal Curse of Thorns up!</div>
        </div>
        <div class="takeaway-card tk-navy">
          <div class="tk-num">Audit Finding 3 · Penny-Pinching Pots</div>
          <div class="tk-title">0 WCL Summary Potions Across 2h 53m</div>
          <div class="tk-body">WoW Forever gives <strong>unlimited potions per fight (2m CD)</strong> plus a separate 2m CD for <strong>Healthstones/Runes/Thistle Tea</strong> (and Druids can drink in form!). Props to Sorry’s cast log (4 Healing Pots, 5 Restore Energy)—everyone else, spend a silver on a pot to save 4 gold in repairs!</div>
        </div>
      </div>

      <footer class="page-footer">
        <span>Steamwheedle Cartel Audit · UBRS &amp; Stratholme ×2 (WoW Forever 1.60.1) · Sun, Dec 20, 2026 · WCL b4NjtX6WRhDmQZAY</span>
        <span>Page 1 of 13</span>
      </footer>
    </div>
  </section>

  {player_pages_html}

</body>
</html>
"""

html_path = "/workspace/strat-ubrs-2026-12-20-goblin-roast-test.html"
pdf_path = "/workspace/strat-ubrs-2026-12-20-goblin-roast-test.pdf"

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
