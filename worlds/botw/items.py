from BaseClasses import Item, ItemClassification as IC

GAME = "Breath of the Wild Savage Wind"
ITEM_BASE = 7_377_000_000


class BotWItem(Item):
    game = GAME


# name: (classification, give commands, copies in the pool (None = weighted filler), filler weight)
# Append only: the id is the position in this table, a reorder breaks running seeds.
# Each give is "<actor> <count>" for the Savage Wind console's give command; "!trap <kind>" is handled by the client.
# "!msg <n>": the game's banner (BANNERS below), then the actions after it.
# "!demo <n>": the native client hands the item over with the game's own item-get scene (tools/give_trigger.py, AP_Q<n>)
# and skips the rest; without that trigger in the game's files the actions after it give the item directly.
# "@<k> <action>": only for the k-th copy of that item received (progressive items).
ITEMS = {
    # the champion powers people send you; the second copy is the Champions' Ballad's "+" (2 copies with the DLC)
    # "givekey" needs the patched Savage Wind; "!set/!add/!addf <flag> <v>" write live gamedata (next loading screen)
    "Progressive Mipha's Grace": (IC.progression, [
        "@1 !demo 1", "@1 givekey Obj_HeroSoul_Zora 1", "@2 !demo 21", "@2 givekey Obj_DLC_HeroSoul_Zora 1"], 2, 0),
    "Progressive Daruk's Protection": (IC.progression, [
        "@1 !demo 3", "@1 givekey Obj_HeroSoul_Goron 1", "@2 !demo 23", "@2 givekey Obj_DLC_HeroSoul_Goron 1"], 2, 0),
    "Progressive Revali's Gale": (IC.progression, [
        "@1 !demo 2", "@1 givekey Obj_HeroSoul_Rito 1", "@2 !demo 22", "@2 givekey Obj_DLC_HeroSoul_Rito 1"], 2, 0),
    "Progressive Urbosa's Fury": (IC.progression, [
        "@1 !demo 4", "@1 givekey Obj_HeroSoul_Gerudo 1", "@2 !demo 24", "@2 givekey Obj_DLC_HeroSoul_Gerudo 1"], 2, 0),
    # the sword, then what each Trial of the Sword adds (Beginning, Middle, Final: +10 power each, the last one awakens
    # it for good); 4 copies with the DLC, else 1
    "Progressive Master Sword": (IC.progression, [
        "@1 !demo 7", "@1 givekey Weapon_Sword_070 1",
        "@2 !add MasterSword_Add_Power 10", "@3 !add MasterSword_Add_Power 10",
        "@4 !add MasterSword_Add_Power 10", "@4 !set Open_MasterSword_FullPower 1"], 4, 0),
    "Heart Container": (IC.progression, ["!demo 5", "!add MaxHartValue 4", "!add CurrentHart 4"], 12, 0),
    "Stamina Vessel": (IC.useful, ["!demo 6", "!addf StaminaMax 200"], 10, 0),
    "Spirit Orb": (IC.useful, ["!demo 8", "givekey Obj_DungeonClearSeal 1"], 20, 0),
    "Hylian Shield": (IC.useful, ["Weapon_Shield_030 1"], 1, 0),
    "Travel Medallion": (IC.useful, ["!demo 10", "givekey Obj_WarpDLC 1"], 1, 0),  # DLC only, see __init__
    "Climbing Gear Set": (IC.useful, ["Armor_014_Head 1", "Armor_014_Upper 1", "Armor_014_Lower 1"], 1, 0),
    "Rubber Armor Set": (IC.useful, ["Armor_046_Head 1", "Armor_046_Upper 1", "Armor_046_Lower 1"], 1, 0),
    "Barbarian Armor Set": (IC.useful, ["Armor_048_Head 1", "Armor_048_Upper 1", "Armor_048_Lower 1"], 1, 0),
    "Zora Armor": (IC.progression, ["Armor_006_Upper 1"], 1, 0),  # (waterfalls: Dagah Keek, Mah Eliya...)
    "Snowquill Set": (IC.useful, ["Armor_009_Head 1", "Armor_009_Upper 1", "Armor_009_Lower 1"], 1, 0),
    "Flamebreaker Set": (IC.progression, ["Armor_011_Head 1", "Armor_011_Upper 1", "Armor_011_Lower 1"], 1, 0),
    "Royal Claymore": (IC.useful, ["Weapon_Lsword_024 1"], 1, 0),
    "Savage Lynel Sword": (IC.useful, ["Weapon_Sword_018 1"], 1, 0),
    "Savage Lynel Bow": (IC.useful, ["Weapon_Bow_032 1"], 1, 0),
    "Great Eagle Bow": (IC.useful, ["Weapon_Bow_028 1"], 1, 0),
    "Ancient Bladesaw": (IC.useful, ["Weapon_Lsword_023 1"], 1, 0),
    "Guardian Sword++": (IC.useful, ["Weapon_Sword_015 1"], 1, 0),
    "Lightscale Trident": (IC.useful, ["Weapon_Spear_050 1"], 1, 0),
    "Scimitar of the Seven": (IC.useful, ["Weapon_Sword_052 1"], 1, 0),
    "Boulder Breaker": (IC.useful, ["Weapon_Lsword_054 1"], 1, 0),
    "Daybreaker": (IC.useful, ["Weapon_Shield_037 1"], 1, 0),
    "Ancient Arrows x5": (IC.useful, ["AncientArrow 5"], 3, 0),
    # weighted filler
    "Arrows x10": (IC.filler, ["NormalArrow 10"], None, 3),
    "Korok Seed": (IC.progression_skip_balancing, ["!demo 9", "givekey Obj_KorokNuts 1"], None, 20),
    "Fire Arrows x5": (IC.filler, ["FireArrow 5"], None, 1),
    "Ice Arrows x5": (IC.filler, ["IceArrow 5"], None, 1),
    "Shock Arrows x5": (IC.filler, ["ElectricArrow 5"], None, 1),
    "Bomb Arrows x5": (IC.filler, ["BombArrow_A 5"], None, 1),
    "Diamond": (IC.filler, ["Item_Ore_A 1"], None, 1),
    "Ruby": (IC.filler, ["Item_Ore_B 1"], None, 1),
    "Sapphire": (IC.filler, ["Item_Ore_C 1"], None, 1),
    "Topaz": (IC.filler, ["Item_Ore_D 1"], None, 1),
    "Opal x3": (IC.filler, ["Item_Ore_E 3"], None, 1),
    "Amber x5": (IC.filler, ["Item_Ore_F 5"], None, 1),
    "Star Fragment": (IC.filler, ["Item_Ore_J 1"], None, 1),
    "Lynel Guts": (IC.filler, ["Item_Enemy_14 1"], None, 1),
    "Ancient Core": (IC.filler, ["Item_Enemy_30 1"], None, 1),
    "Hearty Durian x3": (IC.filler, ["Item_Fruit_D 3"], None, 1),
    "Big Hearty Truffle x2": (IC.filler, ["Item_Mushroom_N 2"], None, 1),
    "Endura Carrot x2": (IC.filler, ["Item_PlantGet_Q 2"], None, 1),
    "Mighty Bananas x5": (IC.filler, ["Item_Fruit_H 5"], None, 1),
    "Silent Princess x3": (IC.filler, ["Item_PlantGet_J 3"], None, 1),
    "Wood": (IC.filler, ["Obj_FireWoodBundle 1"], None, 1),
    "Royal Guard's Sword": (IC.filler, ["Weapon_Sword_047 1"], None, 1),
    "Ancient Screw x3": (IC.filler, ["Item_Enemy_27 3"], None, 1),
    # traps (weight comes from the trap_percentage option)
    "Thunderstorm Trap": (IC.trap, ["!trap thunderstorm"], None, 0),
    "Midnight Trap": (IC.trap, ["!trap midnight"], None, 0),
    # what quests and minigames used to give (tools/quest_rewards.py makes them give the Archipelago Item)
    "Thunder Helm": (IC.progression, ["!demo 11", "Armor_115_Head 1"], 1, 0),  # Vah Naboris needs it
    "500 Rupees": (IC.filler, ["!add CurrentRupee 500"], 1, 0),  # The Jewel Trade
    "Blizzard Rod": (IC.useful, ["!demo 12", "Weapon_Sword_049 1"], 1, 0),  # Snowling bowling
    # (horse gear isn't a pouch item: only the item-get scene can give it)
    "Extravagant Bridle": (IC.useful, ["!demo 13"], 1, 0),  # the horse race
    "Extravagant Saddle": (IC.useful, ["!demo 14"], 1, 0),
    "Knight's Bridle": (IC.useful, ["!demo 15"], 1, 0),  # horseback archery
    "Knight's Saddle": (IC.useful, ["!demo 16"], 1, 0),
    "Royal Shield": (IC.useful, ["!demo 17", "Weapon_Shield_022 1"], 1, 0),  # shield surfing
    # a camp chest held them: The Priceless Maracas, and with it Hestu's pouch upgrades, needs them
    "Hestu's Maracas": (IC.progression, ["!demo 18", "givekey Obj_Maracas 1"], 1, 0),
    # what Hestu's trades used to add (tools/quest_rewards.py: his trades send checks instead)
    "Weapon Slot": (IC.useful, ["!add WeaponPorchStockNum 1"], 11, 0),
    "Bow Slot": (IC.useful, ["!add BowPorchStockNum 1"], 8, 0),
    "Shield Slot": (IC.useful, ["!add ShieldPorchStockNum 1"], 16, 0),
    "Hestu's Gift": (IC.filler, ["!demo 19", "givekey Obj_ProofKorok 1"], 1, 0),
    # the old man's gift on the Great Plateau (tools/quest_rewards.py): without it Link can't leave the plateau
    "Paraglider": (IC.progression, ["!demo 20", "givekey PlayerStole2 1"], 1, 0),
    # the runes (the Great Plateau's terminals and Purah no longer give them: tools/quest_rewards.py); the second copy
    # of Remote Bomb, Stasis and the Sheikah Sensor is its "+"
    "Progressive Remote Bomb": (IC.progression, [
        "@1 !demo 25", "@1 !set IsGet_Obj_RemoteBomb 1", "@2 !demo 26", "@2 !set IsGet_Obj_RemoteBombLv2 1"], 2, 0),
    "Progressive Stasis": (IC.progression, [
        "@1 !demo 27", "@1 !set IsGet_Obj_StopTimer 1", "@2 !demo 28", "@2 !set IsGet_Obj_StopTimerLv2 1"], 2, 0),
    "Progressive Sheikah Sensor": (IC.progression, [
        "@1 !set IsStart_Obj_SheikSensor 1", "@1 !demo 29", "@1 !set IsGet_Obj_SheikSensor 1",
        "@2 !demo 30", "@2 !set IsGet_Obj_SheikSensorLv2 1"], 2, 0),
    "Magnesis": (IC.progression, ["!demo 31", "!set IsGet_Obj_Magnetglove 1"], 1, 0),
    "Cryonis": (IC.progression, ["!demo 32", "!set IsGet_Obj_IceMaker 1"], 1, 0),
    # region lock: each region's map opens it (AP_Region_<n>, saved; Savage Wind keeps Link out of the others)
    **{f"{r} Map": (IC.progression, [f"!set AP_Region_{i:02d} 1"], 1, 0)
       for i, r in enumerate(["Hebra", "Tabantha", "Gerudo", "Wasteland", "Woodland", "Central", "Great Plateau",
                              "Dueling Peaks", "Lake", "Eldin", "Akkala", "Lanayru", "Hateno", "Faron", "Ridgeland"])
       if r != "Great Plateau"},
    # more traps, as Waikuteru's randomizer has them: weather, the game's own prohibitions (90 seconds), a hit, a
    # thief, a warp to a random stable; and filler: rupees, a full heal
    "Blizzard Trap": (IC.trap, ["!trap blizzard"], None, 0),
    "Downpour Trap": (IC.trap, ["!trap downpour"], None, 0),
    "No Warping Trap": (IC.trap, ["!trap no_warp"], None, 0),
    "No Saving Trap": (IC.trap, ["!trap no_save"], None, 0),
    "Hunger Trap": (IC.trap, ["!trap no_eat"], None, 0),
    "Ouch Trap": (IC.trap, ["!trap ouch"], None, 0),
    "Rupee Drain Trap": (IC.trap, ["!trap drain"], None, 0),
    "Warp Trap": (IC.trap, ["!trap warp"], None, 0),
    "Red Rupee": (IC.filler, ["!add CurrentRupee 20"], None, 3),
    "Purple Rupee": (IC.filler, ["!add CurrentRupee 50"], None, 2),
    "Silver Rupee": (IC.filler, ["!add CurrentRupee 100"], None, 1),
    "Full Recovery": (IC.filler, [], None, 2),  # (the banner's event heals: Demo_RecoverPlayerLife)
    # the environment for a while (the game's own weather tags, switched by a flag: tools/give_trigger.py),
    # enemies that join the wildlife wherever Link goes for a while (as Waikuteru's spawns), a pouch thief
    "Heat Trap": (IC.trap, ["!trap heat"], None, 0),
    "Cold Trap": (IC.trap, ["!trap cold"], None, 0),
    "Fire Trap": (IC.trap, ["!trap fire"], None, 0),
    "Fog Trap": (IC.trap, ["!trap fog"], None, 0),
    "Darkness Trap": (IC.trap, ["!trap dark"], None, 0),
    "Bokoblin Trap": (IC.trap, ["!trap bokoblins"], None, 0),
    "Moblin Trap": (IC.trap, ["!trap moblins"], None, 0),
    "Lynel Trap": (IC.trap, ["!trap lynels"], None, 0),
    "Thief Trap": (IC.trap, ["!trap thief"], None, 0),
    # the game's own Blood Moon: its scene at midnight, and every monster slain comes back
    "Blood Moon Trap": (IC.trap, ["!trap bloodmoon"], None, 0),
    # the Champions' Ballad's Master Cycle Zero (DLC only, as the Travel Medallion: see __init__)
    # (a rune, as the Final Trial gives it: its banner's event downloads it into the Slate - tools/give_trigger.py)
    "Master Cycle Zero": (IC.useful, ["!set IsGet_Obj_Motorcycle 1"], 1, 0),
    # Gerudo Town's way in (its guards turn a man away: worlds/botw/data/logic.json, the town's checks)
    "Gerudo Set": (IC.progression, ["Armor_053_Head 1", "Armor_053_Upper 1", "Armor_053_Lower 1"], 1, 0),
    # more filler, each rare (so a seed gives a few of each, not hundreds of one): the game's raw materials and its
    # ordinary weapons, bows and shields (none unique, from the DLC or a quest)
    "Swift Carrot x3": (IC.filler, ["Item_PlantGet_M 3"], None, 1),
    "Hinox Tooth": (IC.filler, ["Item_Enemy_33 1"], None, 1),
    "Blue Nightshade x3": (IC.filler, ["Item_PlantGet_I 3"], None, 1),
    "Tabantha Wheat": (IC.filler, ["Item_Material_07 1"], None, 1),
    "Hyrule Herb x3": (IC.filler, ["Item_PlantGet_A 3"], None, 1),
    "Cool Safflina x3": (IC.filler, ["Item_PlantGet_E 3"], None, 1),
    "Hylian Rice": (IC.filler, ["Item_Material_03 1"], None, 1),
    "Hearty Blueshell Snail x3": (IC.filler, ["Item_FishGet_K 3"], None, 1),
    "Acorn x3": (IC.filler, ["Item_Fruit_K 3"], None, 1),
    "Voltfruit x3": (IC.filler, ["Item_Fruit_C 3"], None, 1),
    "Chillfin Trout x3": (IC.filler, ["Item_FishGet_C 3"], None, 1),
    "Armored Porgy x3": (IC.filler, ["Item_FishGet_G 3"], None, 1),
    "Palm Fruit x3": (IC.filler, ["Item_Fruit_G 3"], None, 1),
    "Shard of Naydra's Horn": (IC.filler, ["Item_Enemy_52 1"], None, 1),
    "Luminous Stone x2": (IC.filler, ["Item_Ore_G 2"], None, 1),
    "Shard of Farosh's Horn": (IC.filler, ["Item_Enemy_56 1"], None, 1),
    "Lizalfos Horn x2": (IC.filler, ["Item_Enemy_03 2"], None, 1),
    "Moblin Fang x2": (IC.filler, ["Item_Enemy_07 2"], None, 1),
    "Sunshroom x3": (IC.filler, ["Item_Mushroom_C 3"], None, 1),
    "Lynel Hoof x2": (IC.filler, ["Item_Enemy_13 2"], None, 1),
    "White Chuchu Jelly x2": (IC.filler, ["Item_Enemy_17 2"], None, 1),
    "Endura Shroom x3": (IC.filler, ["Item_Mushroom_O 3"], None, 1),
    "Icy Lizalfos Tail": (IC.filler, ["Item_Enemy_42 1"], None, 1),
    "Ice Keese Wing": (IC.filler, ["Item_Enemy_46 1"], None, 1),
    "Yellow Chuchu Jelly x2": (IC.filler, ["Item_Enemy_16 2"], None, 1),
    "Hearty Truffle x3": (IC.filler, ["Item_Mushroom_F 3"], None, 1),
    "Raw Gourmet Meat x3": (IC.filler, ["Item_Meat_11 3"], None, 1),
    "Chillshroom x3": (IC.filler, ["Item_Mushroom_B 3"], None, 1),
    "Lynel Horn x2": (IC.filler, ["Item_Enemy_12 2"], None, 1),
    "Silent Shroom x3": (IC.filler, ["Item_Mushroom_J 3"], None, 1),
    "Shard of Dinraal's Fang": (IC.filler, ["Item_Enemy_47 1"], None, 1),
    "Yellow Lizalfos Tail": (IC.filler, ["Item_Enemy_43 1"], None, 1),
    "Octo Balloon": (IC.filler, ["Item_Enemy_57 1"], None, 1),
    "Farosh's Scale": (IC.filler, ["Item_Enemy_53 1"], None, 1),
    "Moblin Horn x2": (IC.filler, ["Item_Enemy_06 2"], None, 1),
    "Raw Meat x3": (IC.filler, ["Item_Meat_01 3"], None, 1),
    "Bokoblin Guts x2": (IC.filler, ["Item_Enemy_02 2"], None, 1),
    "Fortified Pumpkin x3": (IC.filler, ["Item_Fruit_J 3"], None, 1),
    "Sizzlefin Trout x3": (IC.filler, ["Item_FishGet_J 3"], None, 1),
    "Hydromelon x3": (IC.filler, ["Item_Fruit_F 3"], None, 1),
    "Ancient Gear": (IC.filler, ["Item_Enemy_26 1"], None, 1),
    "Mighty Porgy x3": (IC.filler, ["Item_FishGet_F 3"], None, 1),
    "Hearty Bass x3": (IC.filler, ["Item_FishGet_B 3"], None, 1),
    "Wildberry x3": (IC.filler, ["Item_Fruit_B 3"], None, 1),
    "Armoranth x3": (IC.filler, ["Item_PlantGet_H 3"], None, 1),
    "Hinox Toenail": (IC.filler, ["Item_Enemy_32 1"], None, 1),
    "Electric Safflina x3": (IC.filler, ["Item_PlantGet_L 3"], None, 1),
    "Goron Spice": (IC.filler, ["Item_Material_02 1"], None, 1),
    "Goat Butter": (IC.filler, ["Item_Material_06 1"], None, 1),
    "Sanke Carp x3": (IC.filler, ["Item_FishGet_Z 3"], None, 1),
    "Octorok Tentacle x2": (IC.filler, ["Item_Enemy_20 2"], None, 1),
    "Molduga Fin x2": (IC.filler, ["Item_Enemy_24 2"], None, 1),
    "Voltfin Trout x3": (IC.filler, ["Item_FishGet_D 3"], None, 1),
    "Bright-Eyed Crab x3": (IC.filler, ["Item_InsectGet_Z 3"], None, 1),
    "Chickaloo Tree Nut x3": (IC.filler, ["Item_Fruit_L 3"], None, 1),
    "Staminoka Bass x3": (IC.filler, ["Item_FishGet_L 3"], None, 1),
    "Armored Carp x3": (IC.filler, ["Item_FishGet_H 3"], None, 1),
    "Ancient Spring": (IC.filler, ["Item_Enemy_28 1"], None, 1),
    "Stealthfin Trout x3": (IC.filler, ["Item_FishGet_X 3"], None, 1),
    "Bird Egg": (IC.filler, ["Item_Material_04 1"], None, 1),
    "Hearty Radish x3": (IC.filler, ["Item_PlantGet_B 3"], None, 1),
    "Dinraal's Scale": (IC.filler, ["Item_Enemy_38 1"], None, 1),
    "Warm Safflina x3": (IC.filler, ["Item_PlantGet_F 3"], None, 1),
    "Monster Extract": (IC.filler, ["Item_Material_08 1"], None, 1),
    "Hinox Guts": (IC.filler, ["Item_Enemy_34 1"], None, 1),
    "Razorshroom x3": (IC.filler, ["Item_Mushroom_L 3"], None, 1),
    "Red Lizalfos Tail": (IC.filler, ["Item_Enemy_41 1"], None, 1),
    "Electric Keese Wing": (IC.filler, ["Item_Enemy_45 1"], None, 1),
    "Keese Wing x2": (IC.filler, ["Item_Enemy_18 2"], None, 1),
    "Zapshroom x3": (IC.filler, ["Item_Mushroom_H 3"], None, 1),
    "Naydra's Scale": (IC.filler, ["Item_Enemy_49 1"], None, 1),
    "Bokoblin Horn x2": (IC.filler, ["Item_Enemy_00 2"], None, 1),
    "Rock Salt x2": (IC.filler, ["Item_Ore_H 2"], None, 1),
    "Raw Bird Thigh x3": (IC.filler, ["Item_Meat_07 3"], None, 1),
    "Lizalfos Talon x2": (IC.filler, ["Item_Enemy_04 2"], None, 1),
    "Rushroom x3": (IC.filler, ["Item_MushroomGet_D 3"], None, 1),
    "Shard of Naydra's Fang": (IC.filler, ["Item_Enemy_51 1"], None, 1),
    "Shard of Farosh's Fang": (IC.filler, ["Item_Enemy_55 1"], None, 1),
    "Moblin Guts x2": (IC.filler, ["Item_Enemy_08 2"], None, 1),
    "Lizalfos Tail x2": (IC.filler, ["Item_Enemy_05 2"], None, 1),
    "Raw Prime Meat x3": (IC.filler, ["Item_Meat_02 3"], None, 1),
    "Flint x2": (IC.filler, ["Item_Ore_I 2"], None, 1),
    "Raw Bird Drumstick x3": (IC.filler, ["Item_Meat_06 3"], None, 1),
    "Bokoblin Fang x2": (IC.filler, ["Item_Enemy_01 2"], None, 1),
    "Farosh's Claw": (IC.filler, ["Item_Enemy_54 1"], None, 1),
    "Naydra's Claw": (IC.filler, ["Item_Enemy_50 1"], None, 1),
    "Keese Eyeball x2": (IC.filler, ["Item_Enemy_19 2"], None, 1),
    "Fire Keese Wing": (IC.filler, ["Item_Enemy_44 1"], None, 1),
    "Chuchu Jelly": (IC.filler, ["Item_Enemy_40 1"], None, 1),
    "Ironshroom x3": (IC.filler, ["Item_Mushroom_M 3"], None, 1),
    "Red Chuchu Jelly x2": (IC.filler, ["Item_Enemy_15 2"], None, 1),
    "Hylian Shroom x3": (IC.filler, ["Item_Mushroom_E 3"], None, 1),
    "Raw Whole Bird x3": (IC.filler, ["Item_Meat_12 3"], None, 1),
    "Shard of Dinraal's Horn": (IC.filler, ["Item_Enemy_48 1"], None, 1),
    "Stamella Shroom x3": (IC.filler, ["Item_Mushroom_A 3"], None, 1),
    "Mighty Thistle x3": (IC.filler, ["Item_PlantGet_G 3"], None, 1),
    "Cane Sugar": (IC.filler, ["Item_Material_01 1"], None, 1),
    "Dinraal's Claw": (IC.filler, ["Item_Enemy_39 1"], None, 1),
    "Fresh Milk": (IC.filler, ["Item_Material_05 1"], None, 1),
    "Big Hearty Radish x3": (IC.filler, ["Item_PlantGet_C 3"], None, 1),
    "Ironshell Crab x3": (IC.filler, ["Item_InsectGet_O 3"], None, 1),
    "Swift Violet x3": (IC.filler, ["Item_PlantGet_O 3"], None, 1),
    "Razorclaw Crab x3": (IC.filler, ["Item_InsectGet_K 3"], None, 1),
    "Giant Ancient Core": (IC.filler, ["Item_Enemy_31 1"], None, 1),
    "Fleet-Lotus Seeds x3": (IC.filler, ["Item_Fruit_E 3"], None, 1),
    "Mighty Carp x3": (IC.filler, ["Item_FishGet_E 3"], None, 1),
    "Molduga Guts x2": (IC.filler, ["Item_Enemy_25 2"], None, 1),
    "Octorok Eyeball x2": (IC.filler, ["Item_Enemy_21 2"], None, 1),
    "Hyrule Bass x3": (IC.filler, ["Item_FishGet_A 3"], None, 1),
    "Apple x3": (IC.filler, ["Item_Fruit_A 3"], None, 1),
    "Spicy Pepper x3": (IC.filler, ["Item_Fruit_I 3"], None, 1),
    "Ancient Shaft": (IC.filler, ["Item_Enemy_29 1"], None, 1),
    "Hearty Salmon x3": (IC.filler, ["Item_FishGet_I 3"], None, 1),
    "Sneaky River Snail x3": (IC.filler, ["Item_FishGet_M 3"], None, 1),
    "Vicious Sickle": (IC.filler, ["Weapon_Sword_053 1"], None, 1),
    "Goddess Sword": (IC.filler, ["Weapon_Sword_057 1"], None, 1),
    "Soldier's Broadsword": (IC.filler, ["Weapon_Sword_002 1"], None, 1),
    "Dragonbone Boko Club": (IC.filler, ["Weapon_Sword_006 1"], None, 1),
    "Lynel Sword": (IC.filler, ["Weapon_Sword_016 1"], None, 1),
    "Demon Carver": (IC.filler, ["Weapon_Sword_073 1"], None, 1),
    "Zora Sword": (IC.filler, ["Weapon_Sword_027 1"], None, 1),
    "Flameblade": (IC.filler, ["Weapon_Sword_033 1"], None, 1),
    "Lightning Rod": (IC.filler, ["Weapon_Sword_062 1"], None, 1),
    "Mighty Lynel Sword": (IC.filler, ["Weapon_Sword_017 1"], None, 1),
    "Lizal Boomerang": (IC.filler, ["Weapon_Sword_007 1"], None, 1),
    "Knight's Broadsword": (IC.filler, ["Weapon_Sword_003 1"], None, 1),
    "Spring-Loaded Hammer": (IC.filler, ["Weapon_Sword_040 1"], None, 1),
    "Bokoblin Arm": (IC.filler, ["Weapon_Sword_019 1"], None, 1),
    "Meteor Rod": (IC.filler, ["Weapon_Sword_048 1"], None, 1),
    "Traveler's Sword": (IC.filler, ["Weapon_Sword_001 1"], None, 1),
    "Sword": (IC.filler, ["Weapon_Sword_058 1"], None, 1),
    "Spiked Boko Club": (IC.filler, ["Weapon_Sword_005 1"], None, 1),
    "Thunderstorm Rod": (IC.filler, ["Weapon_Sword_050 1"], None, 1),
    "Lizal Tri-Boomerang": (IC.filler, ["Weapon_Sword_009 1"], None, 1),
    "Forest Dweller's Sword": (IC.filler, ["Weapon_Sword_025 1"], None, 1),
    "Gerudo Scimitar": (IC.filler, ["Weapon_Sword_029 1"], None, 1),
    "Fire Rod": (IC.filler, ["Weapon_Sword_060 1"], None, 1),
    "Feathered Edge": (IC.filler, ["Weapon_Sword_031 1"], None, 1),
    "Thunderblade": (IC.filler, ["Weapon_Sword_035 1"], None, 1),
    "Ice Rod": (IC.filler, ["Weapon_Sword_061 1"], None, 1),
    "Frostblade": (IC.filler, ["Weapon_Sword_034 1"], None, 1),
    "Moonlight Scimitar": (IC.filler, ["Weapon_Sword_030 1"], None, 1),
    "Royal Broadsword": (IC.filler, ["Weapon_Sword_024 1"], None, 1),
    "Lizalfos Arm": (IC.filler, ["Weapon_Sword_020 1"], None, 1),
    "Boko Club": (IC.filler, ["Weapon_Sword_004 1"], None, 1),
    "Lizal Forked Boomerang": (IC.filler, ["Weapon_Sword_008 1"], None, 1),
    "Boomerang": (IC.filler, ["Weapon_Sword_051 1"], None, 1),
    "Eightfold Blade": (IC.filler, ["Weapon_Sword_041 1"], None, 1),
    "Boko Bat": (IC.filler, ["Weapon_Lsword_004 1"], None, 1),
    "Giant Boomerang": (IC.filler, ["Weapon_Lsword_051 1"], None, 1),
    "Edge of Duality": (IC.filler, ["Weapon_Lsword_055 1"], None, 1),
    "Eightfold Longblade": (IC.filler, ["Weapon_Lsword_041 1"], None, 1),
    "Moblin Club": (IC.filler, ["Weapon_Lsword_010 1"], None, 1),
    "Boat Oar": (IC.filler, ["Weapon_Lsword_038 1"], None, 1),
    "Double Axe": (IC.filler, ["Weapon_Lsword_030 1"], None, 1),
    "Great Frostblade": (IC.filler, ["Weapon_Lsword_034 1"], None, 1),
    "Windcleaver": (IC.filler, ["Weapon_Lsword_074 1"], None, 1),
    "Golden Claymore": (IC.filler, ["Weapon_Lsword_029 1"], None, 1),
    "Great Thunderblade": (IC.filler, ["Weapon_Lsword_035 1"], None, 1),
    "Iron Sledgehammer": (IC.filler, ["Weapon_Lsword_031 1"], None, 1),
    "Moblin Arm": (IC.filler, ["Weapon_Lsword_019 1"], None, 1),
    "Spiked Moblin Club": (IC.filler, ["Weapon_Lsword_011 1"], None, 1),
    "Spiked Boko Bat": (IC.filler, ["Weapon_Lsword_005 1"], None, 1),
    "Traveler's Claymore": (IC.filler, ["Weapon_Lsword_001 1"], None, 1),
    "Mighty Lynel Crusher": (IC.filler, ["Weapon_Lsword_017 1"], None, 1),
    "Knight's Claymore": (IC.filler, ["Weapon_Lsword_003 1"], None, 1),
    "Silver Longsword": (IC.filler, ["Weapon_Lsword_027 1"], None, 1),
    "Great Flameblade": (IC.filler, ["Weapon_Lsword_033 1"], None, 1),
    "Stone Smasher": (IC.filler, ["Weapon_Lsword_037 1"], None, 1),
    "Cobble Crusher": (IC.filler, ["Weapon_Lsword_036 1"], None, 1),
    "Dragonbone Boko Bat": (IC.filler, ["Weapon_Lsword_006 1"], None, 1),
    "Soldier's Claymore": (IC.filler, ["Weapon_Lsword_002 1"], None, 1),
    "Lynel Crusher": (IC.filler, ["Weapon_Lsword_016 1"], None, 1),
    "Dragonbone Moblin Club": (IC.filler, ["Weapon_Lsword_012 1"], None, 1),
    "Fishing Harpoon": (IC.filler, ["Weapon_Spear_038 1"], None, 1),
    "Throwing Spear": (IC.filler, ["Weapon_Spear_030 1"], None, 1),
    "Frostspear": (IC.filler, ["Weapon_Spear_034 1"], None, 1),
    "Royal Halberd": (IC.filler, ["Weapon_Spear_024 1"], None, 1),
    "Silverscale Spear": (IC.filler, ["Weapon_Spear_028 1"], None, 1),
    "Boko Spear": (IC.filler, ["Weapon_Spear_004 1"], None, 1),
    "Enhanced Lizal Spear": (IC.filler, ["Weapon_Spear_008 1"], None, 1),
    "Moblin Spear": (IC.filler, ["Weapon_Spear_010 1"], None, 1),
    "Spiked Moblin Spear": (IC.filler, ["Weapon_Spear_011 1"], None, 1),
    "Spiked Boko Spear": (IC.filler, ["Weapon_Spear_005 1"], None, 1),
    "Traveler's Spear": (IC.filler, ["Weapon_Spear_001 1"], None, 1),
    "Forked Lizal Spear": (IC.filler, ["Weapon_Spear_009 1"], None, 1),
    "Forest Dweller's Spear": (IC.filler, ["Weapon_Spear_025 1"], None, 1),
    "Gerudo Spear": (IC.filler, ["Weapon_Spear_029 1"], None, 1),
    "Thunderspear": (IC.filler, ["Weapon_Spear_035 1"], None, 1),
    "Drillshaft": (IC.filler, ["Weapon_Spear_031 1"], None, 1),
    "Zora Spear": (IC.filler, ["Weapon_Spear_027 1"], None, 1),
    "Flamespear": (IC.filler, ["Weapon_Spear_033 1"], None, 1),
    "Serpentine Spear": (IC.filler, ["Weapon_Spear_037 1"], None, 1),
    "Mighty Lynel Spear": (IC.filler, ["Weapon_Spear_017 1"], None, 1),
    "Knight's Halberd": (IC.filler, ["Weapon_Spear_003 1"], None, 1),
    "Lizal Spear": (IC.filler, ["Weapon_Spear_007 1"], None, 1),
    "Dragonbone Boko Spear": (IC.filler, ["Weapon_Spear_006 1"], None, 1),
    "Soldier's Spear": (IC.filler, ["Weapon_Spear_002 1"], None, 1),
    "Lynel Spear": (IC.filler, ["Weapon_Spear_016 1"], None, 1),
    "Dragonbone Moblin Spear": (IC.filler, ["Weapon_Spear_012 1"], None, 1),
    "Feathered Spear": (IC.filler, ["Weapon_Spear_032 1"], None, 1),
    "Mighty Lynel Bow": (IC.filler, ["Weapon_Bow_026 1"], None, 1),
    "Royal Bow": (IC.filler, ["Weapon_Bow_036 1"], None, 1),
    "Swallow Bow": (IC.filler, ["Weapon_Bow_016 1"], None, 1),
    "Lizal Bow": (IC.filler, ["Weapon_Bow_006 1"], None, 1),
    "Soldier’s Bow": (IC.filler, ["Weapon_Bow_002 1"], None, 1),
    "Spiked Boko Bow": (IC.filler, ["Weapon_Bow_003 1"], None, 1),
    "Forest Dweller's Bow": (IC.filler, ["Weapon_Bow_013 1"], None, 1),
    "Falcon Bow": (IC.filler, ["Weapon_Bow_017 1"], None, 1),
    "Dragon Bone Boko Bow": (IC.filler, ["Weapon_Bow_027 1"], None, 1),
    "Knight's Bow": (IC.filler, ["Weapon_Bow_035 1"], None, 1),
    "Lynel Bow": (IC.filler, ["Weapon_Bow_009 1"], None, 1),
    "Traveler's Bow": (IC.filler, ["Weapon_Bow_001 1"], None, 1),
    "Golden Bow": (IC.filler, ["Weapon_Bow_015 1"], None, 1),
    "Strengthened Lizal Bow": (IC.filler, ["Weapon_Bow_011 1"], None, 1),
    "Duplex Bow": (IC.filler, ["Weapon_Bow_040 1"], None, 1),
    "Silver Bow": (IC.filler, ["Weapon_Bow_014 1"], None, 1),
    "Boko Bow": (IC.filler, ["Weapon_Bow_004 1"], None, 1),
    "Steel Lizal Bow": (IC.filler, ["Weapon_Bow_030 1"], None, 1),
    "Wooden Bow": (IC.filler, ["Weapon_Bow_038 1"], None, 1),
    "Reinforced Lizal Shield": (IC.filler, ["Weapon_Shield_008 1"], None, 1),
    "Boko Shield": (IC.filler, ["Weapon_Shield_004 1"], None, 1),
    "Emblazoned Shield": (IC.filler, ["Weapon_Shield_034 1"], None, 1),
    "Silver Shield": (IC.filler, ["Weapon_Shield_025 1"], None, 1),
    "Hunter's Shield": (IC.filler, ["Weapon_Shield_031 1"], None, 1),
    "Traveler's Shield": (IC.filler, ["Weapon_Shield_035 1"], None, 1),
    "Steel Lizal Shield": (IC.filler, ["Weapon_Shield_009 1"], None, 1),
    "Wooden Shield": (IC.filler, ["Weapon_Shield_001 1"], None, 1),
    "Spiked Boko Shield": (IC.filler, ["Weapon_Shield_005 1"], None, 1),
    "Kite Shield": (IC.filler, ["Weapon_Shield_042 1"], None, 1),
    "Mighty Lynel Shield": (IC.filler, ["Weapon_Shield_017 1"], None, 1),
    "Lizal Shield": (IC.filler, ["Weapon_Shield_007 1"], None, 1),
    "Knight's Shield": (IC.filler, ["Weapon_Shield_003 1"], None, 1),
    "Forest Dweller's Shield": (IC.filler, ["Weapon_Shield_023 1"], None, 1),
    "Fisherman's Shield": (IC.filler, ["Weapon_Shield_032 1"], None, 1),
    "Radiant Shield": (IC.filler, ["Weapon_Shield_036 1"], None, 1),
    "Gerudo Shield": (IC.filler, ["Weapon_Shield_026 1"], None, 1),
    "Soldier’s Shield": (IC.filler, ["Weapon_Shield_002 1"], None, 1),
    "Dragonbone Boko Shield": (IC.filler, ["Weapon_Shield_006 1"], None, 1),
    "Lynel Shield": (IC.filler, ["Weapon_Shield_016 1"], None, 1),
}

# the 13 shrines whose locked door needs the small key in one of their chests (randomize_small_keys): the key Link
# holds there is a saved flag of that shrine's (worlds/botw/data/locations.json "small_key")
SMALL_KEYS = {"Tah Muhl": "000", "Kay Noh": "010", "Voo Lota": "012", "Toto Sah": "015", "Rok Uwog": "018",
              "Shae Mo'sah": "026", "Rota Ooh": "027", "Kah Yah": "034", "Kah Okeo": "059", "Shoda Sah": "061",
              "Sha Gehma": "062", "Qua Raym": "067", "Ruvo Korbah": "135"}
for _s, _d in SMALL_KEYS.items():
    ITEMS[f"Small Key ({_s} Shrine)"] = (IC.progression, [f"!set Dungeon{_d}_SmallKey00 1"], 0, 0)

# The game's own banner (its centred message, as Waikuteru's randomizer shows them) for every item without an
# item-get scene: "!msg <DEMOS + 1 + its place here>" goes first (tools/give_trigger.py reads this list for the words
# and the events: keep it a plain list; append only, as ITEMS).
DEMOS = 32  # (tools/give_trigger.py's ITEMS: the item-get scenes)
BANNERS = [
    "Hylian Shield", "Climbing Gear Set", "Rubber Armor Set", "Barbarian Armor Set", "Zora Armor", "Snowquill Set",
    "Flamebreaker Set", "Royal Claymore", "Savage Lynel Sword", "Savage Lynel Bow", "Great Eagle Bow",
    "Ancient Bladesaw", "Guardian Sword++", "Lightscale Trident", "Scimitar of the Seven", "Boulder Breaker",
    "Daybreaker", "Ancient Arrows x5", "Arrows x10", "Fire Arrows x5", "Ice Arrows x5", "Shock Arrows x5",
    "Bomb Arrows x5", "Diamond", "Ruby", "Sapphire", "Topaz", "Opal x3", "Amber x5", "Star Fragment", "Lynel Guts",
    "Ancient Core", "Hearty Durian x3", "Big Hearty Truffle x2", "Endura Carrot x2", "Mighty Bananas x5",
    "Silent Princess x3", "Wood", "Royal Guard's Sword", "Ancient Screw x3", "Thunderstorm Trap", "Midnight Trap",
    "500 Rupees", "Weapon Slot", "Bow Slot", "Shield Slot",
    "Hebra Map", "Tabantha Map", "Gerudo Map", "Wasteland Map", "Woodland Map", "Central Map", "Dueling Peaks Map",
    "Lake Map", "Eldin Map", "Akkala Map", "Lanayru Map", "Hateno Map", "Faron Map", "Ridgeland Map",
    "Blizzard Trap", "Downpour Trap", "No Warping Trap", "No Saving Trap", "Hunger Trap", "Ouch Trap",
    "Rupee Drain Trap", "Warp Trap", "Red Rupee", "Purple Rupee", "Silver Rupee", "Full Recovery",
    "Heat Trap", "Cold Trap", "Fire Trap", "Fog Trap", "Darkness Trap", "Bokoblin Trap", "Moblin Trap", "Lynel Trap",
    "Thief Trap", "Blood Moon Trap", "Master Cycle Zero",
]
for _i, _n in enumerate(BANNERS):
    _c, _acts, _copies, _w = ITEMS[_n]
    ITEMS[_n] = (_c, [f"!msg {DEMOS + 1 + _i}"] + _acts, _copies, _w)

ITEM_IDS = {name: ITEM_BASE + i for i, name in enumerate(ITEMS)}
CHAMPION_POWERS = ["Progressive Mipha's Grace", "Progressive Daruk's Protection", "Progressive Revali's Gale",
                   "Progressive Urbosa's Fury"]
RUNES = ["Progressive Remote Bomb", "Magnesis", "Progressive Stasis", "Cryonis"]  # (what Link needs off the plateau)
MAPS = [n for n in ITEMS if n.endswith(" Map")]  # (region lock only)
DLC_PROGRESSIVE = CHAMPION_POWERS + ["Progressive Master Sword"]  # (their later copies are DLC content)
# The enemy traps (Bokoblin, Moblin, Lynel) are left out of seeds and TrapLink - the overworld's spawns rarely pick
# them (tested 2026-11-16); the Blood Moon Trap took their place. Still defined: item ids and older seeds keep working
ENEMY_TRAPS = {"Bokoblin Trap", "Moblin Trap", "Lynel Trap"}
TRAPS = [n for n, v in ITEMS.items() if v[0] == IC.trap and n not in ENEMY_TRAPS]
FILLER = {n: v[3] for n, v in ITEMS.items() if v[2] is None and v[0] != IC.trap}
