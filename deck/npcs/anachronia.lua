local Set = {}

-- Tags every card in this file gets.
Set.defaults = { regions = { "anachronia" } }

Set.cards = {

    {
        id = "aquatic_jadinko", name = "Aquatic jadinko", rarity = "rare",
        desc = "A slimy plant creature.",
        art = { npc = "ECOSYSTEM_AQUATIC", anim = 3287, cam = { pitch = 0.30, dist = 1137, fov = 35, ty = 220 } },
        tags = { regions = { "karamja" }, location = { "herblore_habitat" }, skills = { "farming", "herblore", "hunter" }, category = { "jadinko" }, membership = { "p2p" } },
    },
    { id = "goob", name = "Goob", rarity = "common", desc = "This ancient zygomite loves gardening.", art = { npc = "FARMING_ANACHRONIA_GARDENER", anim = 32216, cam = { yaw = 0.22, dist = 1385, fov = 30, ty = 310, tx = -0, near = 0.25 } }, tags = { location = { "manor_farm" }, skills = { "farming" }, category = { "zygomite", "shopkeeper" }, membership = { "p2p" } } },
}

return Set
