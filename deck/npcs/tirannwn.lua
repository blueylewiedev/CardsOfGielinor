local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "tirannwn" } }

Set.cards = {
    
    {
        id = "war_tortoise", name = "War tortoise", rarity = "rare",
        desc = "Definitely not teenaged, although the jury is out on its skills.",
        art = { npc = "LORE_WAR_TURTLE", anim = 25580, cam = { pitch = 0.30, dist = 1504, fov = 35, ty = 220 } },
        tags = { regions = { "kandarin" }, skills = { "summoning" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    {
        id = "dire_wolf", name = "Dire Wolf", rarity = "uncommon",
        desc = "What big teeth you have.",
        art = { npc = "DIREWOLF", anim = 6580, cam = { yaw = -0.60, pitch = 0.30, dist = 1505, fov = 35, ty = 200, tx = 60 } },
        tags = { regions = { "wilderness" }, location = { "arandar", "chaos_tunnels" }, category = { "animal", "monster" }, membership = { "p2p" } },
    },
    
    { id = "amaethwr", name = "Amaethwr", rarity = "common", desc = "Perhaps this gardener might look after your crops for you.", art = { npc = "PAWYA_ELF_GARDENER", anim = 15847, cam = { yaw = 0.20, dist = 860, fov = 30, ty = 600, near = 0.25 } }, tags = { location = { "lletya" }, skills = { "farming" }, category = { "humanoid", "shopkeeper" }, membership = { "p2p" } } },
    { id = "gorajo_hoardstalker_2", name = "Gorajo hoardstalker", rarity = "common", desc = "A dealer of cards.", art = { npc = "ELFCITY_GORAJO", anim = 19687, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 360 } }, tags = { regions = { "wilderness" }, location = { "gorajo_hoardstalker_dungeon", "daemonheim", "prifddinas" }, skills = { "farming" }, category = { "gorajo" }, membership = { "f2p" } } },
}

return Set
