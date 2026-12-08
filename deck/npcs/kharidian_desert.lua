local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "kharidian_desert" } }

Set.cards = {

    {
        id = "golden_warbler", name = "Golden warbler", rarity = "common",
        desc = "Actually, golden screecher might be a more appropriate name.",
        art = { npc = "HUNTING_BIRD_DESERT", anim = 6773, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 900 } },
        tags = { regions = { "anachronia" }, location = { "uzer_hunter_area" }, skills = { "hunter" }, category = { "animal" }, membership = { "p2p" } },
    },
    {
        id = "tefimhet", name = "Tefimhet", rarity = "common",
        desc = "Found a place where he can breathe easy.",
        art = { npc = "MENAPHOS_COLLECTIONS_CAT13", anim = 19269, cam = { yaw = -0.60, pitch = 0.30, dist = 989, fov = 35, ty = 160, tx = 10 } },
        tags = { regions = { "wilderness" }, location = { "soul_rune_temple" }, category = { "animal" }, membership = { "p2p" } },
    },
    {
        id = "karameir", name = "Kara-Meir", rarity = "uncommon",
        desc = "A tough-looking woman, observing the leftovers.",
        art = { npc = "TUSKA_CRASHSITE_KARA_MEIR", anim = 20778, cam = { yaw = 0.20, dist = 566, fov = 45, ty = 600 } },
        tags = { location = { "goebie_camp", "falador" }, category = { "humanoid" }, membership = { "p2p" } },
    },
    {
        id = "airut", name = "Airut", rarity = "uncommon",
        desc = "An aggressive beast that comes from another world.",
        art = { npc = "HOTM_SLAYER_CREATURE_MELEE", anim = 22166, cam = { pitch = 0.30, dist = 2795, fov = 25, ty = 340, tx = -20, near = 0.25 } },
        tags = { regions = { "kandarin" }, location = { "kuradal_s_dungeon", "piscatoris_peninsula", "mazcab" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "desert_strykewyrm", name = "Desert strykewyrm", rarity = "rare",
        desc = " I dread to think of how many of these are in the sand.",
        art = { npc = "STRYKEWYRM_DESERT", anim = 12790, cam = { pitch = 0.30, dist = 2971, fov = 30, ty = 780, near = 0.25 } },
        tags = { location = { "al_kharid" }, skills = { "slayer" }, category = { "strykewyrm", "monster" }, membership = { "p2p" } },
    },
    {
        id = "exiled_kalphite_guardian", name = "Exiled kalphite guardian", rarity = "uncommon",
        desc = "A dauntless guardian of the Exiled Kalphite Queen.",
        art = { npc = "KK_GUARDIAN", anim = 19478, cam = { pitch = 0.30, dist = 4631, fov = 25, ty = 360, near = 0.25 } },
        tags = { location = { "exiled_kalphite_hive" }, category = { "kalphite", "monster" }, membership = { "p2p" } },
    },
    {
        id = "exiled_kalphite_marauder", name = "Exiled kalphite marauder", rarity = "uncommon",
        desc = "Assaults enemies of the hive with its powerful magic.",
        art = { npc = "KK_GUARDIAN_MAGIC", anim = 19478, cam = { yaw = -0.20, pitch = 0.30, dist = 4631, fov = 25, ty = 520, near = 0.25 } },
        tags = { location = { "exiled_kalphite_hive" }, category = { "kalphite", "monster" }, membership = { "p2p" } },
    },
    {
        id = "exiled_kalphite_paragon", name = "Exiled kalphite paragon", rarity = "uncommon",
        desc = "This kalphite can fling bolts of raw magical energy.",
        art = { npc = "KK_SOLDIER_MAGIC", anim = 19437, cam = { yaw = 0.20, pitch = 0.30, dist = 3256, fov = 25, ty = 240, tx = -20, near = 0.25 } },
        tags = { location = { "exiled_kalphite_hive" }, category = { "kalphite", "monster" }, membership = { "p2p" } },
    },
    {
        id = "exiled_kalphite_soldier", name = "Exiled kalphite soldier", rarity = "uncommon",
        desc = "A fierce warrior for the Exiled Kalphite Queen.",
        art = { npc = "KK_SOLDIER", anim = 19437, cam = { pitch = 0.30, dist = 3256, fov = 25, ty = 300, near = 0.25 } },
        tags = { location = { "exiled_kalphite_hive" }, category = { "kalphite", "monster" }, membership = { "p2p" } },
    },
    {
        id = "exiled_kalphite_worker", name = "Exiled kalphite worker", rarity = "uncommon",
        desc = "Loyal to the Exiled Kalphite Queen.",
        art = { npc = "KK_WORKER", anim = 19476, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 160 } },
        tags = { location = { "exiled_kalphite_hive" }, category = { "kalphite", "monster" }, membership = { "p2p" } },
    },
    {
        id = "mummy", name = "Mummy (Jaldraocht Pyramid)", rarity = "common",
        desc = "A tightly-wrapped monster.",
        art = { npc = "DESERTTREASURE_MUMMY_2", anim = 5548, cam = { pitch = 0.30, dist = 1137, fov = 45, ty = 380 } },
        tags = { regions = { "wilderness" }, location = { "jaldraocht_pyramid", "chaos_tunnels" }, category = { "undead", "monster" }, membership = { "p2p" } },
    },
    {
        id = "phoenix", name = "Phoenix", rarity = "rare",
        desc = "Goodness, gracious, great bird of fire!",
        art = { npc = "LORE_PHOENIX", anim = 11092, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 520 } },
        tags = { regions = { "kandarin" }, skills = { "summoning" }, category = { "phoenix", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ripper_demon", name = "Ripper Demon", rarity = "uncommon",
        desc = "Skilled demonic slasher.",
        art = { npc = "HLM_RIPPER", anim = 27766, cam = { yaw = 0.40, pitch = 0.30, dist = 1137, fov = 45, ty = 80 } },
        tags = { regions = { "wilderness" }, skills = { "slayer" }, category = { "chthonian", "monster" }, membership = { "p2p" } },
    },
    
    {
        id = "amascut", name = "Amascut", rarity = "legendary",
        desc = "The Menaphite goddess of destruction.",
        art = { npc = "REBIRTH_SANCTUM_AMASCUT", anim = 36845, cam = { pitch = 0.30, dist = 565, ty = 820, tx = 40 } },
        tags = { regions = { "misthalin" }, location = { "temple_of_isolation" }, category = { "god" }, membership = { "p2p" } },
    },
    {
        id = "dr_nabanik", name = "Dr Nabanik", rarity = "uncommon",
        desc = "The site's manager.",
        art = { npc = "ARCH_KHARIDET_MANAGER", anim = 23780, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 540 } },
        tags = { location = { "kharid_et_dig_site", "archaeology_campus" }, skills = { "archaeology" }, category = { "mahjarrat", "site_manager" }, membership = { "f2p" } },
    },
    {
        id = "emir_ali_mirza", name = "Emir Ali Mirza", rarity = "rare",
        desc = "He exudes an aura of wisdom far beyond his years might suggest.",
        art = { npc = "OZAN2_PRINCE", anim = 17664, cam = { yaw = -0.20, dist = 478, fov = 55, ty = 680, tx = 10 } },
        tags = { location = { "al_kharid", "draynor", "temple_of_amascut" }, category = { "humanoid", "royalty" }, membership = { "f2p" } },
    },
    {
        id = "gorvek", name = "Gorvek", rarity = "legendary",
        desc = "His feral instincts are no longer suppressed.",
        art = { npc = "GWD2_ZAROS_BOSS_GORVEK", anim = 28267, cam = { yaw = 0.40, pitch = 0.30, dist = 4116, fov = 30, ty = 720, tx = -90, near = 0.25 } },
        tags = { regions = { "misthalin" }, category = { "dragon", "boss", "monster" }, membership = { "p2p" } },
    },
    {
        id = "nymora_the_vengeful", name = "Nymora, the Vengeful", rarity = "legendary",
        desc = "Feared for invoking Zamorak's wrath on those who break oaths.",
        art = { npc = "GWD2_ZAM_BOSS_RANGED", anim = 28237, cam = { yaw = 0.40, pitch = 0.30, dist = 1731, ty = 860, tx = -10 } },
        tags = { regions = { "misthalin" }, location = { "heart_of_gielinor" }, category = { "avernic", "boss", "monster" }, membership = { "p2p" } },
    },
    { id = "slasher_demon", name = "Slasher Demon", rarity = "uncommon", desc = "Skilled demonic slasher.", art = { npc = "HLM_RIPPER_ELITE", anim = 27766, cam = { yaw = -0.47, pitch = 0.40, dist = 3568, fov = 20, ty = 310, tx = -15, near = 0.25 } }, tags = { regions = { "wilderness" }, skills = { "slayer" }, category = { "chthonian", "monster" }, membership = { "p2p" } } },
    { id = "the_curator", name = "The Curator", rarity = "uncommon", desc = "A collector, dedicated to discovering and archiving tales.", art = { npc = "GWD2_MINIQUEST_CURATOR_VIS", anim = 18019, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { regions = { "asgarnia" }, location = { "burthorpe", "heart_of_gielinor" }, category = { "humanoid", "shopkeeper" }, membership = { "f2p" } } },
    { id = "zahra_menaphos", name = "Zahra (Menaphos)", rarity = "common", desc = "This gardener might look after your cactus for you.", art = { npc = "FARMING_MENAPHOS_GARDENER", anim = 18038, cam = { yaw = 0.35, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "menaphos", "imperial_district" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
}

return Set
