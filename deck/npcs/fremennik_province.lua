local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "fremennik_province" } }

Set.cards = {

    {
        id = "black_unicorn", name = "Black unicorn", rarity = "uncommon",
        desc = "A unicorn with a blackened heart.",
        art = { npc = "BLACK_UNICORN", anim = 33036, cam = { yaw = -0.60, pitch = 0.30, dist = 1730, fov = 35, ty = 340, tx = 40 } },
        tags = { regions = { "wilderness" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "giant_rock_crab", name = "Giant Rock Crab", rarity = "uncommon",
        desc = "No one likes crabs... especially really big ones!",
        art = { npc = "GIANT_ROCKCRAB_DEEPER", anim = 1311, cam = { yaw = -1.40, pitch = 0.30, dist = 2287, fov = 35, ty = 320 } },
        tags = { regions = { "wilderness" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "dagannoth_sentinel", name = "Dagannoth sentinel", rarity = "rare",
        desc = "The greatest of the Dagannoth Mother's guardians.",
        art = { npc = "EVQ_SENTINEL", anim = 1338, cam = { yaw = 0.40, dist = 4003, fov = 20, ty = 640, tx = 10 } },
        tags = { category = { "dagannoth", "boss", "monster" }, membership = { "p2p" } },
    },
    {
        id = "acheron_mammoth", name = "Acheron mammoth", rarity = "uncommon",
        desc = "Large, noble and wooly. He's still going to smush you into paste.",
        art = { npc = "HLM_MAMMOTH", anim = 27814, cam = { yaw = -0.60, pitch = 0.30, dist = 6873, fov = 30, ty = 1220, tx = 130, near = 0.25 } },
        tags = { regions = { "wilderness" }, location = { "mammoth_iceberg", "frozen_waste_plateau" }, skills = { "slayer" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "aquanite", name = "Aquanite", rarity = "rare",
        desc = "It has a light on its forehead. What a pretty light... So shiny!",
        art = { npc = "SLAYER_AQUANITE", anim = 12038, cam = { yaw = 0.60, pitch = 0.30, dist = 2971, fov = 30, ty = 420, near = 0.25 } },
        tags = { location = { "fremennik_slayer_dungeon" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "basilisk", name = "Basilisk", rarity = "uncommon",
        desc = "The eyes of evil.",
        art = { npc = "SLAYER_BASILISK", anim = 23874, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 80 } },
        tags = { regions = { "kharidian_desert" }, location = { "fremennik_slayer_dungeon", "pollnivneach_slayer_dungeon" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "dagannoth", name = "Dagannoth", rarity = "uncommon",
        desc = "A horror from the ocean depths...",
        art = { npc = "HORROR_DAGGANOTH_JR", anim = 1338, cam = { yaw = -0.60, pitch = 0.30, dist = 1137, fov = 35, ty = 260, tx = 30 } },
        tags = { location = { "lighthouse_dungeon" }, category = { "dagannoth", "monster" }, membership = { "p2p" } },
    },
    {
        id = "dagannoth_guardian", name = "Dagannoth guardian", rarity = "uncommon",
        desc = "The Dagannoth Mother's guardians.",
        art = { npc = "EVQ_GUARDIAN", anim = 1338, cam = { yaw = 0.40, pitch = 0.15, dist = 3094, fov = 25, ty = 480, tx = -60, near = 0.25 } },
        tags = { location = { "dagannoth_guardian_dungeon" }, category = { "dagannoth", "guard", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ice_strykewyrm", name = "Ice strykewyrm", rarity = "rare",
        desc = "Now that's just cold.",
        art = { npc = "STRYKEWYRM_ICE", anim = 12790, cam = { pitch = 0.30, dist = 3110, fov = 30, ty = 920, near = 0.25 } },
        tags = { regions = { "wilderness" }, skills = { "slayer" }, category = { "strykewyrm", "monster" }, membership = { "p2p" } },
    },
    {
        id = "jelly", name = "Jelly", rarity = "uncommon",
        desc = "Looks scared to see me.",
        art = { npc = "SLAYER_JELLY_1", anim = 24979, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "wilderness" }, location = { "fremennik_slayer_dungeon", "jhallan_s_resting_place", "chaos_tunnels" }, skills = { "slayer" }, category = { "jelly", "monster" }, membership = { "p2p" } },
    },
    {
        id = "kurask", name = "Kurask", rarity = "uncommon",
        desc = "Large, heavy, with sharp things attached to its head.",
        art = { npc = "SLAYER_KURSK_1", anim = 24439, cam = { yaw = -0.40, pitch = 0.30, dist = 1137, fov = 45, ty = 280, tx = 70 } },
        tags = { regions = { "kharidian_desert" }, location = { "fremennik_slayer_dungeon", "pollnivneach_slayer_dungeon" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "penguin", name = "Penguin", rarity = "common",
        desc = "An inhabitant of icy regions.",
        art = { npc = "PENGUIN", anim = 5668, cam = { yaw = 0.20, pitch = 0.30, dist = 861, fov = 35, ty = 180 } },
        tags = { regions = { "kandarin" }, location = { "here_be_penguins", "ardougne" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "polar_kebbit", name = "Polar kebbit", rarity = "common",
        desc = "It looks clean, but it smells disgusting.",
        art = { npc = "HUNTING_POLAR_KEBBIT", anim = 5272, cam = { yaw = 1.00, pitch = 0.30, dist = 989, fov = 35, ty = 180, tx = 40 } },
        tags = { regions = { "asgarnia" }, location = { "rellekka", "taverley" }, skills = { "hunter" }, category = { "kebbit" }, membership = { "f2p" } },
    },
    
    {
        id = "pauline_polaris", name = "Pauline Polaris", rarity = "uncommon",
        desc = "She has a certain twinkle in her eye.",
        art = { npc = "LUNARFM_PAULINE_HEALTHY", anim = 3480, cam = { yaw = 0.20, dist = 989, fov = 30, ty = 820, near = 0.25 } },
        tags = { location = { "lunar_isle" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } },
    },
    { id = "cart_conductor", name = "Cart conductor", rarity = "common", desc = "He makes sure the carts don't run anyone over.", art = { npc = "DWARF_CITY_TRAIN_CONDUCTOR1", anim = 17844, cam = { yaw = -0.20, dist = 912, fov = 37, ty = 287, tx = 12, near = 0.25 } }, tags = { regions = { "asgarnia" }, location = { "keldagrim", "dwarven_tunnel", "dwarven_mines" }, category = { "humanoid" }, membership = { "f2p" } } },
    { id = "oneiromancer", name = "Oneiromancer", rarity = "rare", desc = "Spiritual leader of the Moonclan.", art = { npc = "LUNAR_ONEIROMANCER", anim = 4424, cam = { yaw = 0.21, dist = 860, fov = 48, ty = 689, tx = 7, near = 0.25 } }, tags = { regions = { "asgarnia" }, location = { "lunar_isle", "burthorpe" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bentamir", name = "Bentamir", rarity = "common", desc = "This dwarf doesn't seem to be very well off.", art = { npc = "DWARF_CITY_DWARF_MAN2", anim = 17844, cam = { yaw = -0.02, dist = 566, ty = 322, near = 0.25 } }, tags = { location = { "keldagrim" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "farmer_fromund", name = "Farmer Fromund", rarity = "common", desc = "He looks a bit seedy.", art = { npc = "MISC_ETC_FARMER", anim = 17251, cam = { yaw = 0.52, dist = 5260, fov = 7, ty = 505, tx = -129, near = 0.50 } }, tags = { location = { "etceteria" }, skills = { "farming" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "grundt", name = "Grundt", rarity = "uncommon", desc = "A dwarven trader from Keldagrim. ", art = { npc = "RA5_POSTQUEST_BRENDT_EXILE_APPEARANCE", anim = 101, cam = { yaw = 0.35, dist = 566, ty = 340, near = 0.25 } }, tags = { regions = { "kandarin" }, location = { "jatizso", "king_s_axe_inn", "yanille", "keldagrim" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "karl", name = "Karl", rarity = "common", desc = "A short, merry guy.", art = { npc = "DWARF_CITY_DWARF_MAN5", anim = 17844, cam = { yaw = -0.07, dist = 566, ty = 340 } }, tags = { location = { "keldagrim" }, skills = { "farming" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "reinald", name = "Reinald", rarity = "common", desc = "A seller of fine wrist-wear.", art = { npc = "DWARF_CITY_DWARF_MAN4", anim = 17844, cam = { yaw = 0.26, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "keldagrim" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "rhazien", name = "Rhazien", rarity = "common", desc = "Perhaps this gardener might look after your crops for you.", art = { npc = "FARMING_GARDENER_BUSH_3", anim = 2163, cam = { yaw = 0.13, dist = 1041, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "etceteria" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "rind_the_gardener", name = "Rind the gardener", rarity = "common", desc = "He tends to the plants in the palace garden.", art = { npc = "DWARF_CITY_GARDENER_DWARF", anim = 17844, cam = { yaw = 0.34, dist = 912, fov = 41, ty = 340 } }, tags = { location = { "keldagrim" }, skills = { "farming" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "ulifed", name = "Ulifed", rarity = "common", desc = "A dwarf minding his own business.", art = { npc = "DWARF_CITY_DWARF_MAN3", anim = 17844, cam = { yaw = 0.34, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "keldagrim" }, skills = { "farming" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "vigr", name = "Vigr", rarity = "uncommon", desc = "Proprietor of Vigr's Warhammers.", art = { npc = "RA5_SPIES_VIGR", anim = 17844, cam = { yaw = 0.48, dist = 566, ty = 340, near = 0.25 } }, tags = { regions = { "kandarin" }, location = { "keldagrim", "yanille" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
}

return Set
