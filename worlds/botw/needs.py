"""What checks need beyond the runes and the climate (data/logic.json): plain data, no Archipelago imports, so the
tools (tools/map_points.py: the in-game map) read the same rules as the world."""
# freeing a Divine Beast is a game state, not an item: an event on its "Cleared" check, which what comes after needs
BEAST_FREED = {f"{b} Cleared": f"{b} Freed" for b in ("Vah Ruta", "Vah Medoh", "Vah Rudania", "Vah Naboris")}
ALL_FREED = list(BEAST_FREED.values())
# what the game asks for beyond Paraglider + runes (a shrine's chests share its shrine's needs; shops by prefix)
NEEDS = {
    "Dagah Keek Shrine": ["Vah Ruta Freed", "Zora Armor"], "The Ceremonial Song": ["Vah Ruta Freed", "Zora Armor"],
    "Frog Catching": ["Vah Ruta Freed"], "The Giant of Ralis Pond": ["Vah Ruta Freed"],
    "Diving is Beauty!": ["Zora Armor"], "Mah Eliya Shrine": ["Zora Armor"],
    "Bareeda Naag Shrine": ["Vah Medoh Freed"], "Voo Lota Shrine": ["Vah Medoh Freed"],
    "Recital at Warbler's Nest": ["Vah Medoh Freed"], "Shop - Teba": ["Vah Medoh Freed"],
    "The Jewel Trade": ["Vah Rudania Freed"],
    # (boarding Vah Naboris: the Thunder Helm against its lightning)
    "Divine Beast Vah Naboris": ["Thunder Helm"], "Vah Naboris Cleared": ["Thunder Helm"],
    "Vah Naboris Chest": ["Thunder Helm"],
    "Raqa Zunzo Shrine": ["Vah Naboris Freed"], "The Undefeated Champ": ["Vah Naboris Freed"],
    # (the Camera: Purah restores it at Locked Mementos - an event, CAMERA below; quests and shrines that need photos)
    "Captured Memories": ["Camera"], "Find the Fairy Fountain": ["Camera"], "Robbie's Research": ["Camera"],
    "A Shady Customer": ["Camera"], "Slated for Upgrades": ["Camera"], "By Firefly's Light": ["Camera"],
    "Sunshroom Sensing": ["Camera"], "Stalhorse: Pictured!": ["Camera"], "Lynel Safari": ["Camera"],
    "Legendary Rabbit Trial": ["Camera"], "Leviathan Bones": ["Camera"],
    "Guardian Slideshow": ["Camera"], "Shoqa Tatone Shrine": ["Camera"],  # (its shrine rises after the photos)
    "A Fragmented Monument": ["Camera"], "Kah Yah Shrine": ["Camera"],
    "The Eighth Heroine": ["Camera", "Gerudo Set"], "The Forgotten Sword": ["Camera", "Gerudo Set"],
    # (inside Gerudo Town: Forbidden City Entry first)
    "The Seven Heroines": ["Gerudo Set"], "Medicinal Molduga": ["Gerudo Set"], "The Secret Club's Secret": ["Gerudo Set"],
    "Tools of the Trade": ["Gerudo Set"],
    # (after a Divine Beast)
    "The Thunder Helm": ["Vah Naboris Freed"], "The Search for Barta": ["Vah Naboris Freed"],
    "The Mystery Polluter": ["Vah Naboris Freed"], "Face the Frost Talus": ["Vah Medoh Freed"],
    "Find Kheel": ["Vah Medoh Freed"], "Special Delivery": ["Vah Ruta Freed"], "A Wife Washed Away": ["Vah Ruta Freed"],
    "Zora Stone Monuments": ["Vah Ruta Freed"], "My Hero": ["Progressive Master Sword"],
    "Free the Divine Beasts": ALL_FREED, "Shop - Kilton": ALL_FREED,  # (his stock grows with each beast)
    "A Gift from the Monks": ALL_FREED + ["Zora Armor"],  # (every shrine: the beasts' and Dagah Keek's too)
}


CAMERA = "Camera"  # (an event at Locked Mementos: Purah gives it back there, whatever that check holds)


# Compendium photos found only inside a Divine Beast (its blight, Vah Rudania's Sentry): that beast, as its "Freed"
COMPENDIUM_IN_BEAST = {"Enemy_SiteBoss_Spear": "Vah Ruta", "Enemy_SiteBoss_Bow": "Vah Medoh",
                       "Enemy_SiteBoss_Lsword": "Vah Rudania", "Enemy_SiteBoss_Sword": "Vah Naboris",
                       "RemainsFire_Drone_A_01": "Vah Rudania"}


def needs(l):
    if l["category"] == "Memory":  # (each memory is one of the Camera's photos)
        return [CAMERA]
    if l["category"] == "Compendium":
        beast = COMPENDIUM_IN_BEAST.get(l.get("actor"))
        return [CAMERA] + ([f"{beast} Freed"] if beast else [])
    if "needs" in l:  # (bosses and places: the climate, tools/extract.py)
        return l["needs"]
    name = l["name"].split(" Chest")[0] if l["category"] == "Shrine Chest" else l["name"]
    return next((v for k, v in NEEDS.items() if name == k or name.startswith(k + " ")), [])
