/*
        spell index,
        spell name,
        minimum level,
        magic point cost,
        duration (power) - comes from CNF
*/

struct spell_info_struct spell_info[] = {
    /* Player-only spells */

    {REVEAL, "Revelation", 1, 1, 0},
    {VISION, "Visioning", 2, 1, 0},
    {KEY, "Key", 3, 1, 0},
    {MAGIC_KEY, "Magic_key", 4, 1, 0},
    {PASS_DOOR, "Pass_door", 5, 1, 0},
    {SPY, "Spying", 7, 1, 0},

    {STRENGTH, "Strength", 10, 2, 60},
    {PURIFY, "Purification", 11, 2, 0},
    {AGGRAVATE, "Aggravation", 11, 1, 120},

    {MAGIC_CIRCLE, "Circle", 12, 3, 60},
    {ENCHANT, "Enchant", 13, 3, 4},

    {PROTECT, "Protection", 14, 4, 360},
    {BRING, "Bringing", 15, 4, 0},
    {SEEK, "Seeking", 16, 4, 0},

    {LEVITATE, "Levitation", 17, 5, 60},
    {ENHANCE, "Enhancement", 18, 5, 8},
    {SAFE_RETURN, "Return", 19, 5, 0},
    {SUMMON, "Summoning", 20, 5, 5},
    {STEALTH, "Stealth", 40, 1, 60},
    {ALCHEMY, "Alchemy", 10, 1, 0},

    /* Player and Monster Spells */

    {HEAL, "Healing", 11, 4, 8},
    {SEE_INVISIBLE, "See_invisible", 12, 2, 120},
    {INVULNERABILITY, "Invulnerability", 13, 2, 60},
    {STURDINESS, "Sturdiness", 14, 2, 60},

    {TELEPORT, "Teleportation", 15, 3, 0},
    {DISPEL_MAGIC, "Dispel_magic", 16, 3, 0},
    {FEAR, "Fear", 17, 3, 0},
    {SLEEP, "Sleep", 18, 3, 60},
    {LIGHTNING, "Lightning", 19, 4, 2},

    {LANGOUR, "Langour", 20, 4, 60},
    {ELICITATION, "Elicitation", 10, 1, 0},
    {MANIA, "Mania", 22, 4, 60},
    {MAGIC_SHIELD, "Shield", 23, 4, 120},
    {VIGOR, "Vigor", 24, 4, 6},

    {BLAST, "Blast", 26, 7, 3},
    {HASTE, "Haste", 27, 5, 60},
    {RESTORE, "Restoration", 28, 5, 10},
    {INVISIBILITY, "Invisibility", 29, 5, 60},
    {CURSE, "Curse", 30, 5, 0},
    {MESMERIZE, "Mesmerization", 31, 5, 30},
    {WEAKNESS, "Weakness", 32, 5, 30},
    {EXHAUSTION, "Exhaustion", 100, 7, 3},
    {FIREBALL, "Fireball", 80, 9, 4},
    {SHOCKWAVE, "Shockwave", 100, 9, 4}};
