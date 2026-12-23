
import re
p="/workspace/generate_strat_2026_12_21_zazzik_roast.py"
s=open(p,encoding="utf-8").read()
R=[]
def rep(old,new,count=1):
    global s
    n=s.count(old)
    assert n>=count, (n, old[:80])
    s=s.replace(old,new,count)

# Cover strip
rep('''        ("Potion Shelf: Bare", "0 Pots · 0 Stones", "tag-red",
         "<strong>0 combat potions and 0 healthstones</strong> logged on the WCL Summary for all 5 players—free copper left on the counter in a run with a wipe!"),''',
'''        ("Idle Hands Between Pulls", "Nymphia 36.48% Active", "tag-mixed",
         "<strong>Nymphia</strong> (36.48%) and <strong>Swipey</strong> (47.49%) spent more than half the run not casting—while Nymphia’s <strong>318.6 avg boss DPS</strong> shows the damage is there when she actually casts."),''')

# Footnote
rep(''' <strong>Consumables caveat:</strong> WCL’s Buffs endpoint returned 404 for this report, so flasks, elixirs, and food could not be verified; only the Summary’s 0 combat potions / 0 healthstones is confirmed.",''',
''' Dungeon rule: potions are raid-only consumables, so no grades or critiques here are based on potion or healthstone use.",''')

# Verdict
rep(''' while active only 36.48% of the run, and the whole crew logged <strong>0 combat potions and 0 healthstones</strong>. Time is money''',
''' while active only 36.48% of the run, and the tank’s <strong>130.2 DPS sat -37.9% below the Protection Paladin median</strong>. Time is money''')

# Takeaways
rep("Kick Shadow Bolts and Banshee Wails, and keep a potion on hand.", "Kick Shadow Bolts and Banshee Wails, and have Sirena’s <strong>Lay on Hands</strong> or <strong>Divine Shield</strong> ready for the spike.")
rep('''        ("tk-green", "Audit Finding 3 · Utility Earned Its Keep", "24 Kicks · 28 + 18 Dispels",
         "<strong>Sorry’s 24 interrupts</strong>, <strong>Pill Papa’s 28 dispels</strong>, and <strong>Swipey’s 18 dispels</strong> kept the curses and plagues off the heal bill. That’s the one line on this ledger Zazzik won’t haggle over."),''',
'''        ("tk-green", "Audit Finding 3 · Uneven Utility &amp; Tank Threat", "Sirena 3 Dispels · -37.9% Tank DPS",
         "<strong>Sorry’s 24 interrupts</strong>, <strong>Pill Papa’s 28 dispels</strong>, and <strong>Swipey’s 18 dispels</strong> carried the utility load, but tank <strong>Sirena logged only 3 dispels</strong> despite <strong>Cleanse</strong> covering Magic, Poison, and Disease—and her <strong>130.2 DPS</strong> trails the Protection Paladin median by 37.9%, which is threat left on the table."),''')

# Categories
rep('''                ("Prep &amp; Consumes", "F", "0 pots · 0 stones"),''', '''                ("Boss Execution", "B", "#1 on 5/7 · 439.4 avg"),''')
rep('''                ("Prep &amp; Consumes", "F", "0 pots · 0 stones"),''', '''                ("Boss Execution", "B-", "#1 Anastari · 304.8 avg"),''')
rep('''                ("Prep &amp; Consumes", "F", "0 pots · 0 stones"),''', '''                ("Boss Execution", "B-", "#1 Barthilas · 318.6 avg"),''')
rep('''                ("Prep &amp; Consumes", "F", "0 pots · 0 stones"),''', '''                ("Boss Execution", "C", "154.5 boss avg DPS"),''')
rep('''                ("Prep &amp; Consumes", "F", "0 pots · 0 stones"),''', '''                ("Boss Execution", "B+", "239.5 boss avg HPS"),''')
assert "Prep &amp; Consumes" not in s

# Overall grades
rep('''"num": 3, "name": "Nymphia Wínd", "spec": "Arcane Mage (35/13/3)", "ilvl": "ilvl 59", "role": "RANGED",
            "overall": "D+",''', '''"num": 3, "name": "Nymphia Wínd", "spec": "Arcane Mage (35/13/3)", "ilvl": "ilvl 59", "role": "RANGED",
            "overall": "C-",''')
rep('''"num": 4, "name": "Sirena Celese", "spec": "Protection Paladin (6/31/14)", "ilvl": "ilvl 56", "role": "TANK",
            "overall": "C-",''', '''"num": 4, "name": "Sirena Celese", "spec": "Protection Paladin (6/31/14)", "ilvl": "ilvl 56", "role": "TANK",
            "overall": "C",''')
rep('''"num": 5, "name": "Pill Papa", "spec": "Holy Priest (22/29/0)", "ilvl": "ilvl 56", "role": "HEALER",
            "overall": "B-",''', '''"num": 5, "name": "Pill Papa", "spec": "Holy Priest (22/29/0)", "ilvl": "ilvl 56", "role": "HEALER",
            "overall": "B+",''')
rep('''59.3% act.", "0", "3", "1", "C-"),''', '''"59.3% act.", "0", "3", "1", "C"),''')
rep('''518.6k", "5", "3", "1", "D+"),''', '''· 518.6k", "5", "3", "1", "C-"),''')
rep('''21.91% OH", "0", "28", "1", "B-"),''', '''· 21.91% OH", "0", "28", "1", "B+"),''')

# Metrics utility cells
rep('''"24 Interrupts", "0 dispels · 0 pots · 0 healthstones"''', '''"24 Interrupts", "0 dispels · #1 on 5 of 7 bosses"''')
rep('''"18 Dispels", "0 interrupts · 0 pots · 0 healthstones"''', '''"18 Dispels", "0 interrupts · 3 dispels on Anastari"''')
rep('''"5 Int · 3 Dispels", "0 pots · 0 healthstones"''', '''"5 Int · 3 Dispels", "Counterspell + Decurse utility"''')
rep('''"3 Dispels", "0 interrupts · 0 pots · 0 healthstones"''', '''"3 Dispels", "0 interrupts · Cleanse under-used"''')
rep('''"28 Dispels", "0 interrupts · 0 pots · 0 healthstones"''', '''"28 Dispels", "0 interrupts · 4 dispels on Anastari"''')
rep("<th>Utility &amp; Consumes</th>", "<th>Utility (Kicks / Dispels)</th>")

# Openers
rep(" And <strong>0 combat potions, 0 healthstones</strong>? A rogue who won’t spend a copper on a potion is a rogue leaving gold on the table!",
    " On bosses you averaged <strong>439.4 DPS</strong>—nearly double your run number—so the damage is there; the wipe is where the gold leaked.")
rep("logged a measly <strong>3 dispels</strong> while <strong>Cleanse</strong> handles Magic, Poison, AND Disease, and—surprise—<strong>0 potions, 0 healthstones</strong>.",
    "logged a measly <strong>3 dispels</strong> while <strong>Cleanse</strong> handles Magic, Poison, AND Disease. A tank who won’t press Cleanse is leaving healer mana on the table!")
rep(" Last to die is still dead, friend—and <strong>0 combat potions, 0 healthstones</strong> means you brought no emergency copper to a fight that needed it.",
    " Last to die is still dead, friend—and your boss healing averaged <strong>239.5 HPS</strong>, so the output is there when the damage spikes; the question is surviving the spike yourself.")

# Fixes
rep("pop <strong>Evasion</strong> when melee stacks up, and keep a <strong>healthstone</strong>—none were logged for anyone this run.",
    "pop <strong>Evasion</strong> when melee stacks up, and use <strong>Vanish</strong> to drop threat if the hits keep coming.")
rep('''("Stack your weapon buffs and actually drink potions:", "Forever lets <strong>Poisons stack with Sharpening/Weightstones</strong>, and <strong>Expose Armor coexists with Sunder</strong>. Potions run on a <strong>2-minute shared cooldown and are unlimited per fight</strong>, while <strong>Thistle Tea</strong> sits on its own separate 2-minute cooldown—use both."),''',
'''("Stack your weapon buffs and keep Energy flowing on bosses:", "Forever lets <strong>Poisons stack with Sharpening/Weightstones</strong>, and <strong>Expose Armor coexists with Sunder</strong>. Your <strong>124.1 DPS on the Anastari kill</strong> was your worst boss by far—keep <strong>Slice and Dice</strong> rolling, spend <strong>Adrenaline Rush</strong>, and use <strong>Thistle Tea</strong> (its own separate 2-minute cooldown) when Energy runs dry."),''')
rep(" Heal yourself and pop <strong>Barkskin</strong>, or <strong>Innervate</strong> the healer. Carry <strong>healthstones/healing potions</strong>—potions are unlimited per fight on a 2-minute cooldown, and you logged zero.",
    " Heal yourself and pop <strong>Barkskin</strong>, or <strong>Innervate</strong> the healer. A Druid has the tools to save itself—use them before the melee finishes the job.")
rep("use <strong>Frost Nova</strong> to peel, and carry a <strong>healthstone or healing potion</strong>. Remember <strong>Mana Gems share a 2-minute cooldown with Healthstones but NOT with Mana Potions</strong>—you can use a Mana Potion and a Mana Gem on the same fight.",
    "use <strong>Frost Nova</strong> to peel, and pop <strong>Ice Barrier</strong> or <strong>Blink</strong> away before three melee swings stack up.")
rep("before you hit zero. Carry healthstones and healing potions.", "before you hit zero.")
rep("Keep a <strong>Power Word: Shield</strong> on yourself when melee turn on you, and have a <strong>healthstone/healing potion</strong> ready—none were logged.",
    "Keep a <strong>Power Word: Shield</strong> on yourself when melee turn on you, and use <strong>Psychic Scream</strong> or <strong>Fade</strong> to buy the seconds you need.")
rep('''("Remember your dispel limits and bring mana help:", "Priests <strong>cannot dispel Poison</strong>—leave poisons to Swipey (Cure/Abolish Poison) and Sirena (Cleanse). Drink <strong>Mana Potions</strong>; they’re unlimited per fight on a 2-minute shared cooldown."),''',
'''("Remember your dispel limits and pace your mana:", "Priests <strong>cannot dispel Poison</strong>—leave poisons to Swipey (Cure/Abolish Poison) and Sirena (Cleanse). Your lowest boss healing, <strong>79.2 HPS on Maleki</strong> and <strong>125.2 on Anastari</strong>, is where mana pacing and pre-shielding matter most."),''')

open(p,"w",encoding="utf-8").write(s)
print("patched")
