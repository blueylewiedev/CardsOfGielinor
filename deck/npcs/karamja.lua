local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "karamja" } }

Set.cards = {

    {
        id = "elvarg", name = "Elvarg", rarity = "epic",
        desc = "A dragon who prefers to be left alone.",
        art = { npc = "ELVARG", anim = 14256, cam = { yaw = 0.40, pitch = -0.15, dist = 3998, fov = 20, ty = 500, tx = 40 } },
        tags = { category = { "dragon", "boss", "monster" }, membership = { "f2p" } },
    },
    {
        id = "amphibious_jadinko", name = "Amphibious jadinko", rarity = "rare",
        desc = "A froggish plant creature.",
        art = { npc = "ECOSYSTEM_AMPHIBIAN", anim = 3287, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "anachronia" }, location = { "herblore_habitat" }, skills = { "farming", "herblore", "hunter" }, category = { "jadinko" }, membership = { "p2p" } },
    },
    {
        id = "carrion_jadinko", name = "Carrion jadinko", rarity = "rare",
        desc = "A plant creature that smells unpleasant.",
        art = { npc = "ECOSYSTEM_CARRION", anim = 3287, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "anachronia" }, location = { "herblore_habitat" }, skills = { "farming", "herblore", "hunter" }, category = { "jadinko" }, membership = { "p2p" } },
    },
    {
        id = "common_jadinko", name = "Common jadinko", rarity = "rare",
        desc = "A strange plant beast.",
        art = { npc = "ECOSYSTEM_BASIC", anim = 3287, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "anachronia" }, location = { "herblore_habitat" }, skills = { "farming", "herblore", "hunter" }, category = { "jadinko" }, membership = { "p2p" } },
    },
    {
        id = "adamant_dragon", name = "Adamant dragon", rarity = "rare",
        desc = "Its scales seem to be fused with adamant.",
        art = { npc = "ADAMANT_DRAGON", anim = 12248, cam = { yaw = -0.60, pitch = 0.30, dist = 3730, fov = 25, ty = 520, tx = 120, near = 0.25 } },
        tags = { regions = { "kandarin" }, location = { "dragonkin_lair", "adamant_dragon_dungeon" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "bronze_dragon", name = "Bronze dragon", rarity = "uncommon",
        desc = "Its scales seem to be made of bronze.",
        art = { npc = "BRONZE_DRAGON", anim = 14251, cam = { yaw = 0.40, pitch = 0.30, dist = 1731, fov = 55, ty = 460, tx = -10 } },
        tags = { regions = { "wilderness" }, location = { "brimhaven", "chaos_tunnels" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "dragonstone_dragon", name = "Dragonstone dragon", rarity = "rare",
        desc = "A dragon decorated in dragonstone gems.",
        art = { npc = "GEMSTONE_DRAGON_DRAGONSTONE", anim = 12248, cam = { yaw = 0.40, pitch = 0.30, dist = 3730, fov = 30, ty = 520, tx = -70, near = 0.25 } },
        tags = { regions = { "wilderness" }, location = { "gemstone_cavern", "deep_wilderness_dungeon" }, skills = { "slayer" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "hydrix_dragon", name = "Hydrix dragon", rarity = "rare",
        desc = "A dragon decorated in hydrix gems.",
        art = { npc = "GEMSTONE_DRAGON_HYDRIX", anim = 12248, cam = { yaw = -0.60, pitch = 0.30, dist = 3730, fov = 30, ty = 640, tx = 150, near = 0.25 } },
        tags = { regions = { "wilderness" }, location = { "gemstone_cavern", "wilderness_level_47_lava_maze_mine", "deep_wilderness_dungeon" }, skills = { "slayer" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ketzek", name = "Ket-Zek", rarity = "rare",
        desc = "This huge beast burns with magical potential.",
        art = { npc = "TZHAAR_FIGHTCAVE_SWARM_5A", anim = 16137, cam = { yaw = -0.80, pitch = 0.30, dist = 7908, fov = 25, ty = 1040, tx = 140, near = 0.25 } },
        tags = { category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "king_scorpion", name = "King Scorpion", rarity = "common",
        desc = "Wow! Scorpions shouldn't grow that big.",
        art = { npc = "KINGSCORPION", anim = 33938, cam = { pitch = 0.30, dist = 1137, ty = 220 } },
        tags = { regions = { "asgarnia" }, location = { "crandor", "dwarven_mines" }, category = { "insect", "monster" }, membership = { "f2p" } },
    },
    {
        id = "mutated_jadinko_baby", name = "Mutated jadinko baby", rarity = "rare",
        desc = "Nowhere near as cute as its non-mutated counterpart.",
        art = { npc = "JARO_MUTATED_JADINKO_BABY", anim = 3013, cam = { yaw = 1.20, pitch = 0.30, dist = 1137, fov = 35, ty = 160, tx = 30 } },
        tags = { location = { "jadinko_lair" }, skills = { "slayer" }, category = { "jadinko", "monster" }, membership = { "p2p" } },
    },
    {
        id = "mutated_jadinko_guard", name = "Mutated jadinko guard", rarity = "rare",
        desc = "They're supposed to protect the Queen, but this one has mutated.",
        art = { npc = "JARO_MUTATED_JADINKO_GUARD", anim = 3165, cam = { yaw = -0.60, pitch = 0.30, dist = 1137, fov = 55, ty = 360, tx = 80 } },
        tags = { location = { "jadinko_lair" }, skills = { "slayer" }, category = { "jadinko", "monster" }, membership = { "p2p" } },
    },
    {
        id = "onyx_dragon", name = "Onyx dragon", rarity = "rare",
        desc = "A dragon decorated in onyx gems.",
        art = { npc = "GEMSTONE_DRAGON_ONYX", anim = 12248, cam = { yaw = -0.60, pitch = 0.30, dist = 1731, fov = 55, ty = 520, tx = 150 } },
        tags = { regions = { "wilderness" }, location = { "gemstone_cavern", "deep_wilderness_dungeon" }, skills = { "slayer" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "red_dragon", name = "Red dragon", rarity = "uncommon",
        desc = "A big powerful dragon.",
        art = { npc = "RED_DRAGON", anim = 12248, cam = { yaw = 0.60, pitch = 0.30, dist = 1731, fov = 55, ty = 460, tx = -100 } },
        tags = { regions = { "wilderness" }, location = { "red_dragon_isle", "brimhaven" }, category = { "dragon", "monster" }, membership = { "f2p" } },
    },
    {
        id = "tokxil", name = "Tok-Xil", rarity = "uncommon",
        desc = "The Tok-Xil fires deadly spines out of its arm.",
        art = { npc = "TZHAAR_FIGHTCAVE_SWARM_3A", anim = 16128, cam = { pitch = 0.30, dist = 4473, fov = 30, ty = 660, near = 0.25 } },
        tags = { category = { "volcanic_creature", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarhur", name = "TokHaar-Hur", rarity = "rare",
        desc = "A sleek obsidian craftsman, but ready for battle.",
        art = { npc = "TZKILN_MELEE_WEAK", anim = 16176, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 300 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarket", name = "TokHaar-Ket", rarity = "rare",
        desc = "Its crushing fists are composed of solid obsidian.",
        art = { npc = "TZKILN_MELEE", anim = 16107, cam = { pitch = 0.30, dist = 2971, fov = 25, ty = 560, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarket_champion", name = "TokHaar-Ket Champion", rarity = "rare",
        desc = "Larger and more ferocious than any of the other TokHaar-Ket.",
        art = { npc = "TZHAAR3_TOKHAAR_CHAMPION_CAULDRON", anim = 16107, cam = { pitch = 0.30, dist = 3241, fov = 30, ty = 700, near = 0.25 } },
        tags = { category = { "tzhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarketzek", name = "TokHaar-Ket-Zek", rarity = "rare",
        desc = "This huge beast slobbers molten obsidian.",
        art = { npc = "TZKILN_MAGIC_STRONG", anim = 16137, cam = { yaw = 0.60, pitch = 0.30, dist = 8994, fov = 20, ty = 780, tx = -150, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarmej", name = "TokHaar-Mej", rarity = "rare",
        desc = "A potent combination of magical prowess and honed obsidian.",
        art = { npc = "TZKILN_MAGIC", anim = 16125, cam = { pitch = 0.30, dist = 3241, fov = 30, ty = 460, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaartokxil", name = "TokHaar-Tok-Xil", rarity = "rare",
        desc = "Avoid the spines it fires from its deadly fist.",
        art = { npc = "TZKILN_RANGE_STRONG", anim = 16128, cam = { pitch = 0.30, dist = 5057, fov = 25, ty = 700, tx = 90, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarxil", name = "TokHaar-Xil", rarity = "rare",
        desc = "Its sharp obsidian edges will slice through the flesh of its foes",
        art = { npc = "TZKILN_RANGE", anim = 16150, cam = { pitch = 0.30, dist = 2971, fov = 30, ty = 560, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tokhaarytmejkot", name = "TokHaar-Yt-MejKot", rarity = "rare",
        desc = "This creature's claws slice through rock with frightening ease.",
        art = { npc = "TZKILN_MELEE_STRONG", anim = 16099, cam = { yaw = -0.40, pitch = 0.30, dist = 5198, fov = 30, ty = 1020, near = 0.25 } },
        tags = { category = { "tokhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tzhaarhur", name = "TzHaar-Hur", rarity = "uncommon",
        desc = "The Hur caste, with their dexterous hands, are skilled craftsmen.",
        art = { npc = "TZHAAR_HUR6", anim = 16176, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 300 } },
        tags = { location = { "tzhaar_city" }, category = { "tzhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tzhaarket", name = "TzHaar-Ket", rarity = "uncommon",
        desc = "Must be a guard or something.",
        art = { npc = "TZHAAR_KET2", anim = 16107, cam = { pitch = 0.30, dist = 2450, fov = 30, ty = 580, near = 0.25 } },
        tags = { location = { "tzhaar_city" }, category = { "tzhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tzhaarmej", name = "TzHaar-Mej", rarity = "uncommon",
        desc = "The Mej caste protect the TzHaar using powerful fire magic.",
        art = { npc = "TZHAAR_MEJ1", anim = 16125, cam = { pitch = 0.30, dist = 1729, fov = 45, ty = 500 } },
        tags = { location = { "tzhaar_city" }, category = { "tzhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "tzhaarxil", name = "TzHaar-Xil", rarity = "uncommon",
        desc = "It belongs to the hunter class.",
        art = { npc = "TZHAAR_XIL2", anim = 16150, cam = { yaw = 0.40, pitch = 0.30, dist = 3110, fov = 30, ty = 520, tx = -210, near = 0.25 } },
        tags = { location = { "tzhaar_city" }, category = { "tzhaar", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ytmejkot", name = "Yt-MejKot", rarity = "rare",
        desc = "Made from fire and rock. The Yt-MejKot is a fearsome foe.",
        art = { npc = "TZHAAR_FIGHTCAVE_SWARM_4A", anim = 16099, cam = { yaw = 0.60, pitch = 0.30, dist = 3478, fov = 40, ty = 920 } },
        tags = { category = { "volcanic_creature", "monster" }, membership = { "p2p" } },
    },
    {
        id = "black_knight_titan", name = "Black Knight Titan", rarity = "rare",
        desc = "He looks mean and powerful.",
        art = { npc = "GOWER_BLACK_KNIGHT_TITAN_ENEMY", anim = 28896, cam = { yaw = 0.20, pitch = 0.30, dist = 1731, ty = 520, tx = -180 } },
        tags = { regions = { "misthalin" }, location = { "fisher_realm", "behind_the_scenes_location" }, category = { "giant", "boss", "monster" }, membership = { "p2p" } },
    },
    { id = "pirate", name = "Pirate", rarity = "common", desc = "Avast ye scurvy land lubbers!", art = { npc = "PIRATE3", anim = 7188, cam = { pitch = 0.15, dist = 859, ty = 480 } }, tags = { regions = { "asgarnia" }, location = { "brimhaven" }, category = { "humanoid", "pirate", "monster" }, membership = { "p2p" } } },
    { id = "tzhaarhurzuh", name = "TzHaar-Hur-Zuh", rarity = "common", desc = "Maybe it'll look after my possessions.", art = { npc = "TZHAAR_BANKER", anim = 16177, cam = { yaw = -0.42, dist = 1676, fov = 30, ty = 335, tx = 39, near = 0.25 } }, tags = { location = { "tzhaar_city" }, skills = { "farming" }, category = { "tzhaar", "banker" }, membership = { "p2p" } } },
    { id = "tzhaarmejjal", name = "TzHaar-Mej-Jal", rarity = "common", desc = "This Mej runs the Fight Cave.", art = { npc = "TZHAAR_FIGHTCAVE_MASTER", anim = 16125, cam = { yaw = 0.20, dist = 2028, fov = 30, ty = 665, tx = -14, near = 0.25 } }, tags = { location = { "tzhaar_city" }, skills = { "farming" }, category = { "tzhaar" }, membership = { "p2p" } } },
}

return Set
