-- deck/npcs/kandarin.lua
-- NPC cards for Ardougne, Seers' Village, Yanille and the rest of Kandarin. Every card in this file is tagged `regions = { "kandarin" }`
-- automatically (see `defaults`), so each card only lists its own location, skills and category.
--
-- Only NPCs that belong to this region go here. NPCs found all over the game (guards, shop
-- keepers, animals) go in deck/npcs/general.lua instead, so a card for them counts for all of
-- them and region packs do not draw them.
--
-- Every card below is a draft: its `art = { npc = "" }` is empty, because the NPC's config
-- name has to be found in the game (stand next to the NPC and use Nearby NPCs in the dev
-- tools). Until `npc` has a name in it, the card is left out of packs, the collection and the
-- totals, so an unfinished card never shows up as a blank card. Fill in the name, reload the
-- plugin, and the card goes live. NPC cards show the body model by default (add `body = false` to `art` for the head), and
-- tune the camera in the preview as usual.
--
-- The `id` is what gets saved, so do not change it once the card is live. It does not have to
-- match the NPC: the NPC comes from `art.npc`.
--
-- Tag words must be on the lists in TagWords.words (core/tagwords.lua), or the plugin refuses to load
-- and tells you which card has the typo.

local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "kandarin" } }

Set.cards = {
    -- Drafts (waiting for an NPC name)

    {
        id = "king_lathas", name = "King Lathas", rarity = "epic",
        desc = "Rules Ardougne with a firm hand.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, category = { "royalty" } },
    },

    {
        id = "edmond", name = "Edmond", rarity = "uncommon",
        desc = "Worries about his daughter Elena.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, category = { "humanoid" } },
    },

    {
        id = "elena", name = "Elena", rarity = "uncommon",
        desc = "Came to help against the plague.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, category = { "humanoid" } },
    },

    {
        id = "mourner", name = "Mourner", rarity = "common",
        desc = "Hides behind a mask and a cloak.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, category = { "humanoid" } },
    },

    {
        id = "head_mourner", name = "Head mourner", rarity = "rare",
        desc = "Keeps the plague wall closed.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, category = { "humanoid" } },
    },

    {
        id = "ardougne_knight", name = "Knight of Ardougne", rarity = "common",
        desc = "Guards the city and carries coin.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "knight" } },
    },

    {
        id = "paladin", name = "Paladin", rarity = "rare",
        desc = "A holy warrior with full pockets.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "knight" } },
    },

    {
        id = "hero", name = "Hero", rarity = "epic",
        desc = "Rarely seen without a full pack.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "adventurer" } },
    },

    {
        id = "baker", name = "Baker", rarity = "common",
        desc = "Sells fresh bread from a stall.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "stallholder" } },
    },

    {
        id = "silk_merchant", name = "Silk merchant", rarity = "uncommon",
        desc = "Haggles over every roll of silk.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "stallholder" } },
    },

    {
        id = "fur_trader", name = "Fur trader", rarity = "uncommon",
        desc = "Keeps warm and prices high.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "stallholder" } },
    },

    {
        id = "spice_seller", name = "Spice seller", rarity = "uncommon",
        desc = "Smells of cinnamon and bargains.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "stallholder" } },
    },

    {
        id = "gem_merchant", name = "Gem merchant", rarity = "rare",
        desc = "Keeps the best gems under glass.",
        art = { npc = "" },
        tags = { location = { "ardougne" }, skills = { "thieving" }, category = { "stallholder" } },
    },
    {
        id = "guard", name = "Guard (Catherby)", rarity = "common",
        desc = "Maintaining order in the market",
        art = { npc = "OMGE_MARKET_GUARD", anim = 808, cam = { pitch = 0.15, dist = 859, ty = 480 } },
        tags = { location = { "catherby" }, category = { "humanoid", "guard", "monster" }, membership = { "p2p" } },
    },
    
    {
        id = "crimson_swift", name = "Crimson swift", rarity = "common",
        desc = "This bird obviously doesn't believe in subtlety.",
        art = { npc = "HUNTING_BIRD_JUNGLE", anim = 6773, cam = { yaw = -0.40, pitch = 0.30, dist = 989, fov = 35, ty = 920 } },
        tags = { regions = { "asgarnia" }, location = { "feldip_hunter_area", "taverley" }, skills = { "hunter" }, category = { "animal" }, membership = { "f2p" } },
    },
    {
        id = "monkey", name = "Monkey", rarity = "common",
        desc = "Perhaps our oldest relatives?",
        art = { npc = "MONKEY", anim = 219, cam = { yaw = -0.60, dist = 989, fov = 35, ty = 220, tx = 50 } },
        tags = { regions = { "karamja" }, category = { "animal", "monster" }, membership = { "f2p" } },
    },
    {
        id = "snake", name = "Snake", rarity = "common",
        desc = "A slithering serpent.",
        art = { npc = "SNAKE", anim = 277, cam = { pitch = 0.30, dist = 749, fov = 35, ty = 100 } },
        tags = { regions = { "karamja" }, category = { "animal", "monster" }, membership = { "f2p" } },
    },
    {
        id = "highwayman", name = "Highwayman", rarity = "common",
        desc = "They hold up passers by.",
        art = { npc = "HIGHWAYMAN", anim = 18015, cam = { yaw = 0.20, dist = 2082, fov = 20, ty = 480, near = 0.25 } },
        tags = { regions = { "asgarnia" }, category = { "humanoid", "monster" }, membership = { "f2p" } },
    },
    {
        id = "zamorak_mage", name = "Zamorak mage", rarity = "uncommon",
        desc = "A mage of Zamorak.",
        art = { npc = "RC_ZMI_MAGE", anim = 20211, cam = { pitch = 0.15, dist = 859, ty = 480 } },
        tags = { regions = { "wilderness" }, category = { "humanoid", "monster" }, membership = { "p2p" } },
    },
    {
        id = "zamorak_warrior", name = "Zamorak warrior", rarity = "uncommon",
        desc = "A warrior of Zamorak.",
        art = { npc = "RC_ZMI_MELEE2", anim = 14730, cam = { pitch = 0.15, dist = 859, ty = 480 } },
        tags = { regions = { "wilderness" }, category = { "humanoid", "monster" }, membership = { "p2p" } },
    },
    {
        id = "black_warlock", name = "Black warlock", rarity = "uncommon",
        desc = "A black warlock. The air seems to distort wherever it passes.",
        art = { npc = "BUTTERFLY_WARLOCK", anim = 362, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 800 } },
        tags = { regions = { "anachronia" }, location = { "feldip_hunter_area" }, skills = { "agility", "hunter" }, category = { "insect" }, membership = { "p2p" } },
    },
    {
        id = "ruby_harvest", name = "Ruby harvest", rarity = "common",
        desc = "It's a ruby harvest butterfly.",
        art = { npc = "BUTTERFLY_RUBY", anim = 362, cam = { pitch = 0.30, dist = 1137, ty = 720 } },
        tags = { regions = { "anachronia" }, location = { "piscatoris_hunter_area" }, skills = { "agility", "hunter" }, category = { "insect" }, membership = { "p2p" } },
    },
    {
        id = "george_laxmeister", name = "George Laxmeister", rarity = "uncommon",
        desc = "A member of the Piscatoris Fishing Colony.",
        art = { npc = "SWAN_COLONIST_2", anim = 808, cam = { yaw = 0.20, dist = 1306, fov = 20, ty = 600 } },
        tags = { location = { "piscatoris_fishing_colony", "falador" }, category = { "humanoid" }, membership = { "p2p" } },
    },
    {
        id = "bird", name = "Bird", rarity = "common",
        desc = "It's a brightly coloured bird of the jungle.",
        art = { npc = "MM_JUNGLE_BIRD_GREEN", anim = 6772, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 880 } },
        tags = { regions = { "asgarnia" }, location = { "ape_atoll", "crash_island", "life_altar" }, category = { "animal", "monster" }, membership = { "f2p" } },
    },
    {
        id = "capsarius", name = "Capsarius", rarity = "rare",
        desc = "A support unit from the Order of Ascension.",
        art = { npc = "ASC_CAPSARIUS", anim = 20236, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 640 } },
        tags = { location = { "monastery_of_ascension" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "gladius", name = "Gladius", rarity = "uncommon",
        desc = "A highly mobile Order of Ascension unit.",
        art = { npc = "ASC_GLADIUS", anim = 20242, cam = { yaw = 0.40, pitch = 0.30, dist = 1137, fov = 45, ty = 320, tx = 10 } },
        tags = { location = { "monastery_of_ascension" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "guard_dog", name = "Guard dog", rarity = "uncommon",
        desc = "He doesn't seem pleased to see me.",
        art = { npc = "GUARDDOG", anim = 6561, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "karamja" }, location = { "handelmort_mansion", "mcgrubor_s_wood", "brimhaven", "ardougne", "east_ardougne" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ice_spider", name = "Ice spider", rarity = "uncommon",
        desc = "I think this spider has been magically modified.",
        art = { npc = "ICE_SPIDER", anim = 5326, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 120 } },
        tags = { regions = { "asgarnia" }, location = { "temple_of_ikov_dungeon", "ice_queen_s_lair" }, category = { "insect", "monster" }, membership = { "p2p" } },
    },
    {
        id = "mithril_dragon", name = "Mithril dragon", rarity = "rare",
        desc = "Experimenting with mithril gone bad!",
        art = { npc = "BRUT_MITHRIL_DRAGON", anim = 14251, cam = { yaw = -0.60, pitch = 0.30, dist = 1731, ty = 460, tx = 150 } },
        tags = { regions = { "karamja" }, location = { "ancient_cavern", "brimhaven" }, category = { "dragon", "monster" }, membership = { "p2p" } },
    },
    {
        id = "ogre", name = "Ogre", rarity = "common",
        desc = "A large dim looking humanoid.",
        art = { npc = "OGRE2", anim = 10626, cam = { pitch = 0.15, dist = 2450, fov = 30, ty = 560, near = 0.25 } },
        tags = { regions = { "tirannwn" }, category = { "giant", "monster" }, membership = { "p2p" } },
    },
    {
        id = "rorarius", name = "Rorarius", rarity = "uncommon",
        desc = "Weakest of the Order of Ascension's units.",
        art = { npc = "ASC_RORARIUS", anim = 20244, cam = { yaw = -0.80, pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { location = { "monastery_of_ascension" }, skills = { "slayer" }, category = { "monster" }, membership = { "p2p" } },
    },
    {
        id = "shadow_hound", name = "Shadow Hound", rarity = "uncommon",
        desc = "Looks hungry!",
        art = { npc = "SHADOW_DOG_WILD", anim = 6561, cam = { yaw = 0.80, pitch = 0.30, dist = 1137, fov = 35, ty = 220, tx = -30 } },
        tags = { regions = { "wilderness" }, location = { "shadow_dungeon", "chaos_tunnels" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "shadow_spider", name = "Shadow spider", rarity = "uncommon",
        desc = "Is it a spider or is it a shadow?",
        art = { npc = "SHADOW_SPIDER", anim = 5326, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 120 } },
        tags = { regions = { "wilderness" }, location = { "waterfall_dungeon", "chaos_tunnels" }, category = { "insect", "monster" }, membership = { "p2p" } },
    },
    {
        id = "white_wolf", name = "White wolf", rarity = "common",
        desc = "A vicious mountain wolf.",
        art = { npc = "WHITEWOLF", anim = 23577, cam = { yaw = -0.60, pitch = 0.30, dist = 1505, fov = 35, ty = 200, tx = 60 } },
        tags = { regions = { "asgarnia" }, location = { "white_wolf_mountain" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "roger_murray", name = "Roger Murray", rarity = "common",
        desc = "Not the cleanest of men.",
        art = { npc = "CSI_MUGGER_VICTIM", anim = 808, cam = { yaw = 0.20, dist = 858, fov = 30, ty = 600, near = 0.25 } },
        tags = { location = { "seers_village" }, category = { "humanoid" }, membership = { "p2p" } },
    },
    
    {
        id = "awowogei", name = "Awowogei", rarity = "uncommon",
        desc = "A rather dapper little monkey.",
        art = { npc = "MM_AWOWOGEI_CUTSCENE", anim = 1386, cam = { pitch = 0.30, dist = 942, fov = 30, ty = 240, near = 0.25 } },
        tags = { regions = { "misthalin" }, location = { "ape_atoll", "lumbridge" }, category = { "animal" }, membership = { "p2p" } },
    },
    {
        id = "double_agent", name = "Double agent", rarity = "uncommon",
        desc = "He's playing both sides!",
        art = { npc = "DOUBLE_AGENT_4", anim = 808, cam = { pitch = 0.15, dist = 650, ty = 560 } },
        tags = { regions = { "misthalin" }, category = { "humanoid", "monster" }, membership = { "p2p" } },
    },
    {
        id = "hazelmere", name = "Hazelmere", rarity = "epic",
        desc = "An ancient looking gnome.",
        art = { npc = "GRANDTREE_HAZELMERE", anim = 3965, cam = { yaw = -0.20, dist = 566, ty = 340 } },
        tags = { regions = { "misthalin" }, location = { "hazelmere_s_island", "yanille", "city_of_um" }, category = { "humanoid", "wizard" }, membership = { "p2p" } },
    },
    {
        id = "zanik", name = "Zanik", rarity = "epic",
        desc = "Chosen Commander and saviour of the Cave Goblins.",
        art = { npc = "QUEST_NOMEL_SIEGE_ASSAULT_ZANIK", anim = 28094, cam = { yaw = -0.20, pitch = 0.15, dist = 749, fov = 55, ty = 340 } },
        tags = { regions = { "misthalin" }, location = { "warforge_dig_site", "dorgesh_kaan" }, category = { "goblin", "shopkeeper", "site_manager" }, membership = { "p2p" } },
    },
    {
        id = "zaros", name = "Zaros", rarity = "legendary",
        desc = "The so-called Empty Lord. ",
        art = { npc = "QUEST_ENDGAME_PRO", anim = 22989, cam = { pitch = 0.30, dist = 1612, fov = 25, ty = 860, near = 0.25 } },
        tags = { location = { "freneskae" }, category = { "creation_of_mah", "god" }, membership = { "p2p" } },
    },
    {
        id = "zombie", name = "Zombie", rarity = "common",
        desc = "Dead man walking. The walking dead.",
        art = { npc = "ZOMBIE_ARMED", anim = 35252, cam = { pitch = 0.30, dist = 744, fov = 55, ty = 420 } },
        tags = { regions = { "misthalin" }, category = { "undead", "monster" }, membership = { "f2p" } },
    },
    { id = "local_thug_2", name = "Local thug", rarity = "common", desc = "An axe-wielding thug who serves a dark lord.", art = { npc = "LUC2_LUCIEN_IKOV_THUG", anim = 7188, cam = { yaw = 0.16, pitch = 0.15, dist = 859, ty = 480 } }, tags = { regions = { "misthalin" }, location = { "east_ardougne", "edgeville", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "dwarven_miner", name = "Dwarven Miner", rarity = "uncommon", desc = "He works for Doric & Son.", art = { npc = "PNR_MINER", anim = 17844, cam = { yaw = -0.20, dist = 566, ty = 340 } }, tags = { regions = { "asgarnia" }, location = { "coal_truck_mine", "mining_guild", "legends_guild_south_west_mine" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "idria", name = "Idria", rarity = "uncommon", desc = "A wise, albeit flighty, lady with a keen sense of purpose.", art = { npc = "LUC2_IDRIA", anim = 7188, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { regions = { "asgarnia" }, location = { "forester_s_arms", "white_knights_castle" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "milk_seller", name = "Milk seller", rarity = "common", desc = "She sells milk.", art = { npc = "MILKSHOP_KEEPER", anim = 3950, cam = { pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { regions = { "asgarnia" }, location = { "sinclair_mansion", "falador" }, category = { "humanoid", "shopkeeper" }, membership = { "f2p" } } },
    { id = "blackeye", name = "'Black-eye'", rarity = "uncommon", desc = "Famous for his fights.", art = { npc = "TOL_NPC_BUILDER01", anim = 5817, cam = { yaw = 2.39, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "tower_of_life_building" }, skills = { "thieving" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "currency_the_alchemist", name = "'Currency' The Alchemist", rarity = "uncommon", desc = "All he wants is gold.", art = { npc = "TOL_NPC_MAGE02", anim = 5823, cam = { yaw = 0.24, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "tower_of_life_building", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "gummy", name = "'Gummy'", rarity = "uncommon", desc = "He wishes he had teeth.", art = { npc = "TOL_NPC_BUILDER03", anim = 5816, cam = { yaw = 0.62, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "tower_of_life_building" }, skills = { "thieving" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "no_fingers", name = "'No fingers'", rarity = "common", desc = "Count them pinkies!", art = { npc = "TOL_NPC_BUILDER02", anim = 5815, cam = { yaw = 0.38, pitch = 0.15, dist = 859, ty = 485, tx = -166 } }, tags = { location = { "tower_of_life_building" }, skills = { "thieving" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "the_guns", name = "'The Guns'", rarity = "uncommon", desc = "He likes to weightlift a little too much.", art = { npc = "TOL_NPC_BUILDER04", anim = 1735, cam = { yaw = 0.20, dist = 1524, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "tower_of_life_building", "fishing_guild" }, skills = { "thieving" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "transmute_the_alchemist", name = "'Transmute' The Alchemist", rarity = "uncommon", desc = "He wants to create everything from nothing.", art = { npc = "TOL_NPC_MAGE01", anim = 5823, cam = { yaw = -0.23, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "tower_of_life_building", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "aberab", name = "Aberab", rarity = "uncommon", desc = "A huge brutish gorilla. He looks like a jail guard.", art = { npc = "MM_ABERAB", anim = 1399, cam = { yaw = 0.54, pitch = 0.15, dist = 1512, fov = 23, ty = 262, tx = -65, near = 0.25 } }, tags = { location = { "ape_atoll" }, category = { "animal", "guard" }, membership = { "p2p" } } },
    { id = "adam_antite", name = "Adam Antite", rarity = "common", desc = "An explorer with a soft spot for baby animals.", art = { npc = "POF_FARMHAND_TRAPPER_VIS", anim = 808, cam = { yaw = -0.18, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "manor_farm" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "adventurer_deep_sea_fishing", name = "Adventurer (Deep Sea Fishing)", rarity = "common", desc = "An adventurer from Waiko.", art = { npc = "DSF_FLAVOUR_ADVENTURER", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "deep_sea_fishing", "deep_sea_fishing_hub" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "aemad", name = "Aemad", rarity = "common", desc = "He runs the adventurers' shop.", art = { npc = "AEMAD", anim = 23780, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "air_elemental", name = "Air elemental", rarity = "uncommon", desc = "An air elemental.", art = { npc = "ELEMENTAL_AIR", anim = 1039, cam = { yaw = -0.48, pitch = 0.30, dist = 1137, fov = 35, ty = 574, tx = 13 } }, tags = { location = { "elemental_workshop" }, category = { "elemental", "monster" }, membership = { "p2p" } } },
    { id = "aleck", name = "Aleck", rarity = "common", desc = "He acts as if he owns the place.", art = { npc = "HUNTING_SHOP_OWNER_YANILLE", anim = 23790, cam = { yaw = -0.18, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "yanille" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "almera", name = "Almera", rarity = "uncommon", desc = "Nice hair.", art = { npc = "ALMERA_WATERFALL_QUEST", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "baxtorian_falls" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "alomone", name = "Alomone", rarity = "uncommon", desc = "Leader of the Hazeel cult.", art = { npc = "HAZEELCULT_ALOMONE_COMBAT", anim = 813, cam = { yaw = 0.20, dist = 3592, fov = 7, ty = 600, near = 0.50 } }, tags = { location = { "southern_ardougne_sewer", "ardougne" }, category = { "humanoid", "monster" }, membership = { "p2p" } } },
    { id = "alrena", name = "Alrena", rarity = "uncommon", desc = "She looks concerned.", art = { npc = "ALRENA", anim = 808, cam = { yaw = -0.22, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "aluft_gianne_snr", name = "Aluft Gianne snr.", rarity = "common", desc = "The famous tree gnome chef.", art = { npc = "ALUFT_GIANNE", anim = 37961, cam = { yaw = -0.20, dist = 912, fov = 45, ty = 340, near = 0.25 } }, tags = { location = { "grand_tree", "tree_gnome_stronghold" }, category = { "humanoid", "shopkeeper", "cook" }, membership = { "p2p" } } },
    { id = "ambassador_gimblewap", name = "Ambassador Gimblewap", rarity = "common", desc = "He's very diplomatic.", art = { npc = "ALUFT_GNOME_DIPLOMAT_ARDOUGNE", anim = 37961, cam = { yaw = -0.20, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "anemone", name = "Anemone", rarity = "uncommon", desc = "Looks like she'd gladly beat anyone to a pulp.", art = { npc = "DEADLY_ANEMONE", anim = 1370, cam = { yaw = 0.29, pitch = 0.30, dist = 2216, fov = 24, ty = 634, tx = 79, near = 0.25 } }, tags = { location = { "northern_sea" }, category = { "mermaid" }, membership = { "p2p" } } },
    { id = "angor", name = "Angor", rarity = "uncommon", desc = "A tough-looking Khazard barman.", art = { npc = "KHAZARD_BARMAN", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "fight_arena_bar" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "angry_barbarian_spirit", name = "Angry barbarian spirit", rarity = "rare", desc = "He looks a tad upset.", art = { npc = "BRUT_ANGRY_SPIRIT1", anim = 6729, cam = { yaw = 0.13, pitch = 0.30, dist = 1376, fov = 35, ty = 509, tx = 35 } }, tags = { location = { "ancient_cavern" }, category = { "monster" }, membership = { "p2p" } } },
    { id = "angry_woman", name = "Angry woman", rarity = "common", desc = "She seems pretty damn annoyed.", art = { npc = "DSF_FLAVOUR_ANNOYED", anim = 19167, cam = { yaw = -0.85, pitch = 0.15, dist = 587, ty = 265, tx = 205 } }, tags = { location = { "deep_sea_fishing_hub" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "anita", name = "Anita", rarity = "uncommon", desc = "Glough's girlfriend.", art = { npc = "GRANDTREE_ANITA", anim = 37961, cam = { yaw = -0.20, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "tree_gnome_stronghold" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "anna", name = "Anna", rarity = "uncommon", desc = "She's dressed in a red top and green trousers.", art = { npc = "ANNA_SINCLAIR", anim = 808, cam = { yaw = -0.17, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "sinclair_mansion" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "araxyte_spider", name = "Araxyte spider", rarity = "rare", desc = "What nightmare have you brought into the world?", art = { npc = "POF_ANIMAL_SPIDER_SHINY", anim = 24063, cam = { yaw = -0.27, pitch = 0.30, dist = 1137, fov = 42, ty = 155, tx = 40, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "insect" }, membership = { "p2p" } } },
    { id = "archer_ardougne", name = "Archer (Ardougne)", rarity = "uncommon", desc = "Good with arrows.", art = { npc = "ARDOUGNE_ARCHER", anim = 808, cam = { yaw = 0.21, pitch = 0.15, dist = 945, ty = 486, tx = 6, near = 0.25 } }, tags = { location = { "ardougne", "east_ardougne" }, category = { "humanoid", "monster" }, membership = { "p2p" } } },
    { id = "arcspore_zygomite", name = "Arcspore zygomite", rarity = "uncommon", desc = "He's a real fun-guy.", art = { npc = "POF_ANIMAL_ZYGOMITE_ARC", anim = 32216, cam = { yaw = -0.22, pitch = 0.30, dist = 1504, fov = 29, ty = 251, tx = 25 } }, tags = { location = { "manor_farm" }, category = { "zygomite" }, membership = { "p2p" } } },
    { id = "arhein", name = "Arhein", rarity = "uncommon", desc = "He looks fairly well-to-do.", art = { npc = "ARHEIN", anim = 23790, cam = { yaw = 0.09, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "catherby" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "armour_salesman", name = "Armour salesman", rarity = "rare", desc = "Supplier of Rangers armour.", art = { npc = "RANGING_GUILD_ARMOUR_SALESMAN", anim = 23790, cam = { yaw = -0.18, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "ranging_guild" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "arnold_lydspor", name = "Arnold Lydspor", rarity = "uncommon", desc = "Secretary and Storemaster for the Piscatoris Fishing Colony.", art = { npc = "SWAN_ARNOLD", anim = 23781, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "piscatoris_fishing_colony" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "arresting_officer", name = "Arresting officer", rarity = "common", desc = "An officer of the law.", art = { npc = "CSI_ARRESTING_OFFICER", anim = 7222, cam = { yaw = -0.12, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "seers_village" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "assistant_le_smith", name = "Assistant Le Smith", rarity = "common", desc = "A helpful assistant.", art = { npc = "ZEP_ASSIST_GNO", anim = 37961, cam = { yaw = -0.20, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "tree_gnome_stronghold" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "assistant_marrow", name = "Assistant Marrow", rarity = "common", desc = "A helpful assistant.", art = { npc = "ZEP_ASSIST_CAST", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "castle_wars" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "automaton_guardian", name = "Automaton Guardian", rarity = "rare", desc = "A tough melee fighter.", art = { npc = "TSD_SLAYER_MELEE", anim = 19809, cam = { pitch = 0.30, dist = 1504, fov = 47, ty = 551, tx = -28 } }, tags = { location = { "guthixian_ruins" }, skills = { "slayer" }, category = { "construct", "monster" }, membership = { "p2p" } } },
    { id = "automaton_tracer", name = "Automaton Tracer", rarity = "rare", desc = "Fires lethal projectiles.", art = { npc = "TSD_SLAYER_RANGED", anim = 19809, cam = { pitch = 0.30, dist = 1504, fov = 47, ty = 515, tx = -10 } }, tags = { location = { "guthix_s_cave", "guthixian_ruins" }, skills = { "slayer" }, category = { "construct", "monster" }, membership = { "p2p" } } },
    { id = "automaton_generator", name = "Automaton generator", rarity = "rare", desc = "Generates magical energy for use in battle.", art = { npc = "TSD_SLAYER_MAGE", anim = 19809, cam = { pitch = 0.30, dist = 1504, fov = 47, ty = 506 } }, tags = { location = { "guthix_s_cave", "guthixian_ruins" }, skills = { "slayer" }, category = { "construct", "monster" }, membership = { "p2p" } } },
    { id = "azure_chinchompa", name = "Azure chinchompa", rarity = "common", desc = "It looks fluffy and cute; it's probably deadly.", art = { npc = "POF_ANIMAL_CHINCHOMPA_AZURE", anim = 32194, cam = { yaw = -0.71, pitch = 0.30, dist = 1137, fov = 35, ty = 150, tx = -5 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "baby_shakes", name = "Baby Shakes", rarity = "common", desc = "The fabled 'happy farm' where animals sometimes go.", art = { npc = "POF_CONTRACT_BUYER_TRASH", anim = 15813, cam = { yaw = 0.23, pitch = 0.30, dist = 1820, fov = 24, ty = 243, tx = 4, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "troll" }, membership = { "p2p" } } },
    { id = "baby_platypus", name = "Baby platypus", rarity = "uncommon", desc = "A most unlikely creature.", art = { npc = "AFR_PLATYPUS_BABY1", anim = 8671, cam = { yaw = -0.52, pitch = 0.30, dist = 1137, fov = 26, ty = 83, tx = 2 } }, tags = { location = { "oo_glog" }, skills = { "hunter", "summoning" }, category = { "platypus" }, membership = { "p2p" } } },
    { id = "balnea", name = "Balnea", rarity = "uncommon", desc = "She looks like she means business.", art = { npc = "AFR_CUTSCENE_BALNEA", anim = 808, cam = { yaw = -0.40, dist = 3592, fov = 10, ty = 539, tx = -3, near = 0.50 } }, tags = { location = { "oo_glog" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bandosian_bantam_hen", name = "Bandosian bantam hen", rarity = "common", desc = "Yep. Definitely a chicken.", art = { npc = "POF_ANIMAL_CHICKEN_HEN_BROWN", anim = 32189, cam = { yaw = 0.33, pitch = 0.30, dist = 1137, fov = 35, ty = 141, tx = 10 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "barbtailed_kebbit", name = "Barb-tailed kebbit", rarity = "common", desc = "It uses its tail to hunt and skewer fish.", art = { npc = "HUNTINGBEAST_BARBEDTAIL", anim = 5273, cam = { yaw = -0.77, pitch = 0.30, dist = 1137, fov = 35, ty = 155 } }, tags = { location = { "feldip_hunter_area" }, skills = { "hunter" }, category = { "kebbit" }, membership = { "p2p" } } },
    { id = "barbarian_guard", name = "Barbarian guard", rarity = "uncommon", desc = "Not very civilised looking.", art = { npc = "BARBGUARD1", anim = 2561, cam = { yaw = -0.42, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "barbarian_outpost" }, category = { "humanoid", "guard" }, membership = { "p2p" } } },
    { id = "barman_grand_tree", name = "Barman (Grand Tree)", rarity = "common", desc = "He serves cocktails.", art = { npc = "BLURBERRYBARMEN", anim = 37961, cam = { yaw = -0.28, dist = 912, fov = 45, ty = 340, near = 0.25 } }, tags = { location = { "grand_tree", "tree_gnome_stronghold" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bartender_dragon_inn", name = "Bartender (Dragon Inn)", rarity = "common", desc = "I could get a beer from him.", art = { npc = "DRAGON_BARTENDER", anim = 808, cam = { yaw = 0.17, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "dragon_inn", "yanille" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bartender_flying_horse_inn", name = "Bartender (Flying Horse Inn)", rarity = "common", desc = "I could get a beer from him.", art = { npc = "FLYINGHORSE_BARTENDER", anim = 808, cam = { yaw = -0.31, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "ardougne" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bartender_foresters_arms", name = "Bartender (Forester's Arms)", rarity = "common", desc = "I could get a beer from him.", art = { npc = "FORESTERS_BARTENDER", anim = 808, cam = { yaw = 0.32, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "forester_s_arms", "seers_village" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "beekeeper", name = "Beekeeper", rarity = "uncommon", desc = "He loves bees!", art = { npc = "RAME_BEEKEEPER", anim = 18019, cam = { yaw = -0.09, dist = 860, fov = 48, ty = 512, tx = 18, near = 0.25 } }, tags = { location = { "beehive" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "berserk_barbarian_spirit", name = "Berserk barbarian spirit", rarity = "rare", desc = "He looks a tad upset.", art = { npc = "BRUT_ANGRY_SPIRIT3", anim = 6729, cam = { yaw = 0.11, pitch = 0.30, dist = 1137, fov = 42, ty = 497, tx = 38 } }, tags = { location = { "ancient_cavern" }, category = { "monster" }, membership = { "p2p" } } },
    { id = "bert", name = "Bert", rarity = "uncommon", desc = "He's covered in sand, but he looks happy.", art = { npc = "HANDSAND_BERT", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "yanille" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "big_dave", name = "Big Dave", rarity = "uncommon", desc = "I can see how he got his name.", art = { npc = "BIGDAVE", anim = 808, cam = { yaw = -0.34, dist = 4347, fov = 8, ty = 600, near = 0.50 } }, tags = { location = { "hemenster" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "big_snake", name = "Big Snake", rarity = "uncommon", desc = "A big snake.", art = { npc = "HUNDRED_ILM_SNAKE", anim = 3535, cam = { yaw = -0.47, pitch = 0.46, dist = 1504, fov = 20, ty = 113, tx = 65 } }, tags = { location = { "snake_pit" }, category = { "animal", "monster" }, membership = { "p2p" } } },
    { id = "billy_rehnison", name = "Billy Rehnison", rarity = "common", desc = "The Rehnisons' eldest son.", art = { npc = "BILLY_REHNISON", anim = 7158, cam = { yaw = 0.15, dist = 860, fov = 36, ty = 375, tx = 30, near = 0.50 } }, tags = { location = { "west_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "black_ewe", name = "Black ewe", rarity = "common", desc = "Black and fluffy.", art = { npc = "POF_ANIMAL_SHEEP_EWE_BLACK", anim = 32190, cam = { yaw = -0.55, pitch = 0.30, dist = 1137, fov = 35, ty = 260, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "black_ram", name = "Black ram", rarity = "common", desc = "Black and fluffy.", art = { npc = "POF_ANIMAL_SHEEP_RAM_BLACK", anim = 32190, cam = { yaw = 0.40, pitch = 0.30, dist = 1137, fov = 35, ty = 260, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "bladed_muspah", name = "Bladed muspah", rarity = "rare", desc = "A nightmarish divine creation that uses melee attacks.", art = { npc = "TPR_MUSPAH_MELEE", anim = 22976, cam = { yaw = -0.07, pitch = 0.30, dist = 1137, fov = 56, ty = 260, near = 0.25 } }, tags = { category = { "muspah", "monster" }, membership = { "p2p" } } },
    { id = "blood_nihil", name = "Blood nihil", rarity = "epic", desc = "A vampyric abomination.", art = { npc = "LORE_BLOOD_NIHIL", anim = 23012, cam = { pitch = 0.30, dist = 1504, fov = 35, ty = 400, near = 0.25 } }, tags = { skills = { "summoning" }, category = { "nihil", "monster" }, membership = { "p2p" } } },
    { id = "blurberry", name = "Blurberry", rarity = "uncommon", desc = "He seems to run the cocktail bar.", art = { npc = "BLURBERRY", anim = 37961, cam = { yaw = -0.20, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "grand_tree", "tree_gnome_stronghold" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bogrog", name = "Bogrog", rarity = "common", desc = "Ugly and bad-tempered (but don't tell him).", art = { npc = "WOLF_BOGROG_OGRE", anim = 10626, cam = { yaw = 0.54, pitch = 0.15, dist = 2679, fov = 23, ty = 553, tx = 0, near = 0.50 } }, tags = { location = { "gu_tanoth" }, skills = { "summoning" }, category = { "giant", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bolkoy", name = "Bolkoy", rarity = "common", desc = "It's a tree gnome.", art = { npc = "TREEVILLAGE_SHOPKEEPER1", anim = 37961, cam = { yaw = -0.20, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "tree_gnome_village_location" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bolongo", name = "Bolongo", rarity = "uncommon", desc = "Perhaps this gardener might look after your crops for you.", art = { npc = "FARMING_GARDENER_FRUIT_1", anim = 37961, cam = { yaw = 0.17, dist = 1468, fov = 21, ty = 311, tx = -12, near = 0.25 } }, tags = { location = { "tree_gnome_stronghold" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bolrie", name = "Bolrie", rarity = "uncommon", desc = "Shifty.", art = { npc = "POG_BOLRIE", anim = 37961, cam = { yaw = -0.16, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "arposandra", "tree_gnome_village_city", "tree_gnome_stronghold" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bonafido", name = "Bonafido", rarity = "uncommon", desc = "He knows everything has a reason.", art = { npc = "TOL_NPC_BARRY01", anim = 5814, cam = { yaw = 0.47, pitch = 0.15, dist = 1830, fov = 23, ty = 262, tx = -65, near = 0.50 } }, tags = { location = { "tower_of_life_building" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bones_2", name = "Bones", rarity = "common", desc = "Lovely, cute, and possibly what dreams are made of.", art = { npc = "VC_BONES", anim = 9158, cam = { yaw = -0.44, pitch = 0.30, dist = 1137, fov = 16, ty = 59, tx = 30 } }, tags = { location = { "east_ardougne" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "bonzara", name = "Bonzara", rarity = "common", desc = "A small monkey dressed in purple clothes. He looks like a priest.", art = { npc = "MM_BONZARA", anim = 1387, cam = { yaw = -0.48, pitch = 0.30, dist = 1137, fov = 35, ty = 260 } }, tags = { location = { "banana_plantation_ape_atoll", "ape_atoll" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "bonzo", name = "Bonzo", rarity = "uncommon", desc = "The Fishing Contest judge.", art = { npc = "BONZO", anim = 808, cam = { yaw = 0.20, dist = 946, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "hemenster" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bop", name = "Bop", rarity = "uncommon", desc = "A shiny, happy star sprite.", art = { npc = "AREA_STAR_SPRITE_8", anim = 6686, cam = { yaw = -0.06, pitch = 0.30, dist = 1137, fov = 35, ty = 260, near = 0.25 } }, tags = { location = { "zolarea" }, category = { "star_sprite" }, membership = { "p2p" } } },
    { id = "bouncer", name = "Bouncer", rarity = "rare", desc = "Postie Pete's worst nightmare.", art = { npc = "ARENA_BOUNCER", anim = 6580, cam = { yaw = -0.56, pitch = 0.30, dist = 1329, fov = 30, ty = 263, tx = 43, near = 0.25 } }, tags = { category = { "hellhound", "boss", "monster" }, membership = { "p2p" } } },
    { id = "bow_and_arrow_salesman", name = "Bow and Arrow salesman", rarity = "common", desc = "Supplier of Archery equipment.", art = { npc = "RANGING_GUILD_BOW_SALESMAN", anim = 23790, cam = { yaw = 0.20, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "ranging_guild" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "bravek", name = "Bravek", rarity = "uncommon", desc = "The city warder of West Ardougne.", art = { npc = "BRAVEK", anim = 808, cam = { yaw = -0.25, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "civic_office_of_west_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "brian_twitcher", name = "Brian Twitcher", rarity = "uncommon", desc = "A worshipper of Guthix.", art = { npc = "PHOENIX_GUTHIX_PRIEST_NAME", anim = 12513, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "piscatoris_fishing_colony" }, category = { "humanoid", "priest" }, membership = { "p2p" } } },
    { id = "brimstail", name = "Brimstail", rarity = "uncommon", desc = "Small but wise, he is.", art = { npc = "GNOME_BRIMSTAIL", anim = 37961, cam = { yaw = 0.24, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "tree_gnome_stronghold" }, category = { "humanoid", "wizard" }, membership = { "p2p" } } },
    { id = "brother_cedric", name = "Brother Cedric", rarity = "uncommon", desc = "An old drunk monk.", art = { npc = "BROTHER_CEDRIC", anim = 808, cam = { yaw = -0.24, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "east_ardougne" }, category = { "humanoid", "priest" }, membership = { "p2p" } } },
    { id = "brother_kojo", name = "Brother Kojo", rarity = "uncommon", desc = "A peaceful monk.", art = { npc = "BROTHER_KOJO", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "clock_tower_building", "west_ardougne", "ardougne" }, category = { "humanoid", "priest" }, membership = { "p2p" } } },
    { id = "brother_maledict", name = "Brother Maledict", rarity = "uncommon", desc = "A fresh-faced and innocent priest. The priest of Witchaven.", art = { npc = "SLUG2_MALEDICT_STAGE1", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "witchaven", "slug_citadel" }, category = { "humanoid", "priest" }, membership = { "p2p" } } },
    { id = "brother_omad", name = "Brother Omad", rarity = "uncommon", desc = "An old monk.", art = { npc = "BROTHER_OMAD", anim = 808, cam = { yaw = -0.33, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "ardougne" }, category = { "humanoid", "priest" }, membership = { "p2p" } } },
    { id = "brutal_green_dragon", name = "Brutal green dragon", rarity = "rare", desc = "It appears intelligent and savage.", art = { npc = "BRUT_GREEN_DRAGON", anim = 12248, cam = { yaw = -0.60, pitch = 0.30, dist = 1731, ty = 460, tx = 150 } }, tags = { location = { "ancient_cavern" }, category = { "dragon", "monster" }, membership = { "p2p" } } },
    { id = "bubbles_deep_sea_fishing", name = "Bubbles (Deep Sea Fishing)", rarity = "common", desc = "Named after the first thing he tried to eat...", art = { npc = "DSF_FLAVOUR_TROLL_1", anim = 10814, cam = { yaw = -0.29, pitch = 0.30, dist = 1820, fov = 26, ty = 246, tx = 14 } }, tags = { location = { "deep_sea_fishing", "deep_sea_fishing_hub" }, category = { "troll" }, membership = { "p2p" } } },
    { id = "bugs", name = "Bugs", rarity = "uncommon", desc = "This must be Rantz's son.", art = { npc = "BUGS", anim = 8627, cam = { yaw = -0.25, pitch = 0.30, dist = 1137, fov = 42, ty = 375, tx = 26 } }, tags = { location = { "rantz_s_cave" }, category = { "giant" }, membership = { "p2p" } } },
    { id = "bull", name = "Bull", rarity = "common", desc = "Converts grass to beef.", art = { npc = "POF_ANIMAL_COW_BULL", anim = 32197, cam = { yaw = 0.37, pitch = 0.30, dist = 1504, fov = 35, ty = 274, tx = 6, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "bunkdo", name = "Bunkdo", rarity = "uncommon", desc = "A seasoned looking Gnome foot soldier.", art = { npc = "MM_BUNKDO", anim = 37961, cam = { yaw = -0.29, dist = 566, ty = 340 } }, tags = { location = { "ape_atoll" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "bunkwicket", name = "Bunkwicket", rarity = "uncommon", desc = "This gnome is busy applying some kind of pasty material to the cave walls.", art = { npc = "MM_BUNKWICKET", anim = 37961, cam = { yaw = 0.25, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "ape_atoll" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "burkor", name = "Burkor", rarity = "common", desc = "A lean mean gnome fighting machine.", art = { npc = "ALUFT_GNOMEKNIGHT", anim = 37961, cam = { yaw = 0.25, dist = 566, ty = 340 } }, tags = { location = { "tree_gnome_stronghold" }, category = { "humanoid", "guard" }, membership = { "p2p" } } },
    { id = "butler", name = "Butler", rarity = "common", desc = "He knows how to buttle.", art = { npc = "POH_SERVANT_MAITRE_D_MAN_1OP", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "servants_guild", "player_owned_house" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "butler_crichton", name = "Butler Crichton", rarity = "uncommon", desc = "An admirably competent butler.", art = { npc = "CARNI_BUTLER_FOLLOWER", anim = 808, cam = { yaw = -0.34, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "butler_jones", name = "Butler Jones", rarity = "uncommon", desc = "The Carnellian family butler.", art = { npc = "HAZEELCULT_BUTLERJONES", anim = 808, cam = { yaw = 0.28, dist = 1306, fov = 20, ty = 600, near = 0.25 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "callia", name = "Callia", rarity = "common", desc = "Became a nature spirit to save baby animals. ", art = { npc = "POF_FARMHAND_COLLECTOR_VIS", anim = 17455, cam = { yaw = -0.38, pitch = 0.30, dist = 1137, fov = 35, ty = 485, tx = 14, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "nature_spirit" }, membership = { "p2p" } } },
    { id = "candlemaker", name = "Candle-maker", rarity = "uncommon", desc = "Has an odd smell about him.", art = { npc = "CANDLE_MAKER", anim = 23780, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "catherby" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "captain_barnaby", name = "Captain Barnaby", rarity = "uncommon", desc = "An old sailor.", art = { npc = "MYARM_BARNABY_SHIP", anim = 808, cam = { yaw = -0.33, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "captain_belmondo", name = "Captain Belmondo", rarity = "uncommon", desc = "Golrie's father.", art = { npc = "GLO3_BAILEY", anim = 37961, cam = { yaw = 0.25, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "tree_gnome_village_location" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "captain_cain", name = "Captain Cain", rarity = "common", desc = "He looks pretty mean.", art = { npc = "BARBASSAULT_BARBARIAN_CAPTAIN", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "barbarian_assault", "barbarian_outpost" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "captain_deathbeard", name = "Captain Deathbeard", rarity = "common", desc = "What a handsome guy.", art = { npc = "DSF_DISTRACTION_DEATHBEARD", anim = 27621, cam = { yaw = -3.56, dist = 860, fov = 33, ty = 388, tx = 39, near = 0.50 } }, tags = { location = { "lumbridge_swamp", "deep_sea_fishing_hub", "deep_sea_fishing" }, category = { "undead_human", "pirate" }, membership = { "f2p" } } },
    { id = "captain_lawgof", name = "Captain Lawgof", rarity = "uncommon", desc = "The head honcho around here.", art = { npc = "LAWGOF2", anim = 17844, cam = { yaw = -0.12, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "coal_truck_mining_site" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "carado", name = "Carado", rarity = "common", desc = "A seasoned looking Gnome foot soldier.", art = { npc = "MM_CARADO", anim = 37961, cam = { yaw = 0.22, dist = 566, ty = 340, near = 0.25 } }, tags = { location = { "ape_atoll" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "carla", name = "Carla", rarity = "uncommon", desc = "She looks upset.", art = { npc = "ME3_ARDOUGNE_CARLA_COMBAT", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "west_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "carnivorous_chinchompa", name = "Carnivorous chinchompa", rarity = "common", desc = "It looks fluffy and cute; it's probably deadly.", art = { npc = "HUNTING_CHINCHOMPA_BIG", anim = 5182, cam = { yaw = -0.43, pitch = 0.30, dist = 1137, fov = 29, ty = 54, tx = 33 } }, tags = { location = { "feldip_hunter_area", "manor_farm" }, skills = { "hunter" }, category = { "animal", "monster" }, membership = { "f2p" } } },
    { id = "carol", name = "Carol", rarity = "uncommon", desc = "She's wearing a blue top and red trousers.", art = { npc = "CAROL_SINCLAIR", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "sinclair_mansion" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "caroline", name = "Caroline", rarity = "uncommon", desc = "She looks very worried about something.", art = { npc = "CAROLINE", anim = 808, cam = { yaw = -0.36, dist = 860, fov = 30, ty = 600, near = 0.50 } }, tags = { location = { "witchaven" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "cave_wolf_matriarch", name = "Cave Wolf Matriarch", rarity = "rare", desc = "A supernaturally large wolf.", art = { npc = "CARNI_GIANTWOLF", anim = 17011, cam = { yaw = 0.48, pitch = 0.30, dist = 3478, fov = 24, ty = 327, tx = -97, near = 0.50 } }, tags = { category = { "animal", "boss", "monster" }, membership = { "p2p" } } },
    { id = "cave_lizard", name = "Cave lizard", rarity = "uncommon", desc = "A cave dweller.", art = { npc = "RC_ZMI_LIZARD", anim = 7209, cam = { yaw = -0.49, pitch = 0.30, dist = 1137, fov = 29, ty = 113, tx = 16 } }, tags = { location = { "ourania_cave" }, category = { "lizard", "monster" }, membership = { "p2p" } } },
    { id = "ceril_carnillean", name = "Ceril Carnillean", rarity = "uncommon", desc = "Head of the Carnillean household.", art = { npc = "SIR_CERIL_CARNILLEAN", anim = 16995, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "east_ardougne", "rat_catchers_mansion", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "chadwell", name = "Chadwell", rarity = "common", desc = "Shopkeeper.", art = { npc = "CHADWELL", anim = 23780, cam = { yaw = 0.04, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "west_ardougne", "ardougne" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "chaos_druid_warrior", name = "Chaos druid warrior", rarity = "uncommon", desc = "A crazy evil druid.", art = { npc = "CHAOS_DRUID_WARRIOR", anim = 808, cam = { yaw = -0.24, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "yanille" }, category = { "humanoid", "monster" }, membership = { "p2p" } } },
    { id = "char", name = "Char", rarity = "epic", desc = "She still smoulders with her desire for revenge.", art = { npc = "DOM_CHAR_SAFE", anim = 15707, cam = { yaw = -0.16, dist = 3874, fov = 17, ty = 1081, tx = 38, near = 0.50 } }, tags = { location = { "char_s_training_cave", "archaeology_campus", "sliske_s_endgame" }, category = { "auspah", "boss" }, membership = { "p2p" } } },
    { id = "chargurr", name = "Chargurr", rarity = "uncommon", desc = "I didn't know culinary artists came in this shape.", art = { npc = "AFR_OGRESS_CHEF_POKER", anim = 8655, cam = { yaw = 2.47, pitch = 0.15, dist = 3241, fov = 23, ty = 632, tx = -15, near = 0.25 } }, tags = { location = { "oo_glog" }, category = { "giant", "shopkeeper", "cook" }, membership = { "p2p" } } },
    { id = "chief_tess", name = "Chief Tess", rarity = "uncommon", desc = "She walks as if she owns the place.", art = { npc = "AFR_OGRESS_CHIEF", anim = 8627, cam = { yaw = 0.54, pitch = 0.15, dist = 2214, fov = 23, ty = 651, tx = -38, near = 0.25 } }, tags = { location = { "oo_glog" }, category = { "giant", "archaeology_collector" }, membership = { "p2p" } } },
    { id = "chief_zookeeper", name = "Chief Zookeeper", rarity = "uncommon", desc = "Orders around other zookeepers.", art = { npc = "PENG_RAK_ZOO_KEEPER", anim = 808, cam = { yaw = 0.33, dist = 860, fov = 30, ty = 624, tx = -28, near = 0.50 } }, tags = { location = { "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "chief_servant", name = "Chief servant", rarity = "common", desc = "Head of the servants' guild.", art = { npc = "POH_CHIEF_SERVANT", anim = 808, cam = { yaw = -0.37, pitch = 0.15, dist = 859, ty = 480, near = 0.25 } }, tags = { location = { "servants_guild", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "child", name = "Child", rarity = "common", desc = "A child of West Ardougne.", art = { npc = "W_ARDOUNGECHILD3", anim = 7158, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 382, tx = 18, near = 0.25 } }, tags = { location = { "west_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "chinchompa_hunter", name = "Chinchompa (Hunter)", rarity = "common", desc = "It looks fluffy and cute; it's probably deadly.", art = { npc = "HUNTING_CHINCHOMPA", anim = 5182, cam = { yaw = -0.59, pitch = 0.30, dist = 1137, fov = 32, ty = 150, tx = 24 } }, tags = { location = { "hunter", "piscatoris_hunter_area" }, skills = { "hunter" }, category = { "animal", "monster" }, membership = { "f2p" } } },
    { id = "chocolate_cow", name = "Chocolate cow", rarity = "common", desc = "An amoosing generator of chocolate milk.", art = { npc = "POF_ANIMAL_COW_CHOCOLATE", anim = 32197, cam = { yaw = -0.73, pitch = 0.30, dist = 1137, fov = 40, ty = 260, tx = 70, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "chomp", name = "Chomp", rarity = "common", desc = "A little nipper.", art = { npc = "AFR_OGRE_CHILD3_FINAL_GRAPHICS", anim = 8627, cam = { yaw = 0.42, pitch = 0.30, dist = 1137, fov = 35, ty = 408, near = 0.25 } }, tags = { location = { "oo_glog" }, category = { "giant" }, membership = { "p2p" } } },
    { id = "chompy_bird", name = "Chompy bird", rarity = "common", desc = "A large boisterous bird, a delicacy for ogres.", art = { npc = "CHOMPYBIRD", anim = 6764, cam = { yaw = -0.62, pitch = 0.30, dist = 1137, fov = 32, ty = 155, tx = 14 } }, tags = { location = { "feldip_hills", "castle_wars" }, category = { "animal", "monster" }, membership = { "p2p" } } },
    { id = "chuck", name = "Chuck", rarity = "uncommon", desc = "Agent of the PBJ.", art = { npc = "PENG_RAK_POLAR_BEAR_PALM_TREE", anim = 11714, cam = { yaw = -0.82, pitch = 0.30, dist = 2971, fov = 20, ty = 1045, tx = -9, near = 0.50 } }, tags = { location = { "ardougne", "island_hunt_for_red_raktuber" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "city_guard", name = "City guard", rarity = "uncommon", desc = "Tries to keep the peace.", art = { npc = "CITY_GUARD", anim = 11462, cam = { yaw = 0.40, pitch = 0.15, dist = 859, fov = 67, ty = 598, tx = 54, near = 0.25 } }, tags = { location = { "gu_tanoth" }, category = { "giant", "guard", "monster" }, membership = { "p2p" } } },
    { id = "civilian", name = "Civilian", rarity = "common", desc = "A citizen of Ardougne.", art = { npc = "WANTCAT1", anim = 808, cam = { yaw = -0.33, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "west_ardougne", "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "claus_the_chef", name = "Claus the chef", rarity = "common", desc = "The Carnillean family chef.", art = { npc = "CARNI_CHEF", anim = 17052, cam = { yaw = 0.37, pitch = 0.30, dist = 1665, fov = 26, ty = 561, tx = -38, near = 0.25 } }, tags = { location = { "east_ardougne", "ardougne" }, category = { "humanoid", "cook" }, membership = { "p2p" } } },
    { id = "clerk", name = "Clerk", rarity = "uncommon", desc = "A bureaucratic administrator.", art = { npc = "CLERK", anim = 808, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "civic_office_of_west_ardougne", "ardougne", "seers_village" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "clive", name = "Clive", rarity = "uncommon", desc = "Kimberly's father.", art = { npc = "KEN_CLIVE", anim = 808, cam = { yaw = -0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "witchaven" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "clivet", name = "Clivet", rarity = "uncommon", desc = "A member of the Hazeel cult.", art = { npc = "CLIVET_HAZEEL_CULTIST", anim = 813, cam = { yaw = 0.20, dist = 2699, fov = 11, ty = 600, near = 0.25 } }, tags = { location = { "ardougne" }, category = { "humanoid" }, membership = { "p2p" } } },
    { id = "clothears", name = "Clothears", rarity = "common", desc = "He looks to be in a world of his own.", art = { npc = "QIP_OBS_GOBLIN_KID", anim = 6836, cam = { yaw = -0.20, dist = 2601, fov = 10, ty = 199, tx = 5, near = 0.25 } }, tags = { location = { "observatory" }, category = { "goblin" }, membership = { "p2p" } } },
    { id = "cobalt_chinchompa", name = "Cobalt chinchompa", rarity = "common", desc = "It looks fluffy and cute; it's probably deadly.", art = { npc = "POF_ANIMAL_CHINCHOMPA_COBALT", anim = 32194, cam = { yaw = -0.80, pitch = 0.30, dist = 1137, fov = 35, ty = 260, near = 0.25 } }, tags = { location = { "manor_farm" }, category = { "animal" }, membership = { "p2p" } } },
    { id = "cobalt_skillchompa_hunter", name = "Cobalt skillchompa (Hunter)", rarity = "common", desc = "Once caught, this creature can be used to enhance gathering.", art = { npc = "HUNTING_SKILLCHOMPA_MITHRIL", anim = 5182, cam = { yaw = -0.47, pitch = 0.30, dist = 1137, fov = 22, ty = 86, tx = 33 } }, tags = { location = { "hunter", "tree_gnome_stronghold" }, skills = { "hunter" }, category = { "animal", "monster" }, membership = { "f2p" } } },
}

return Set
