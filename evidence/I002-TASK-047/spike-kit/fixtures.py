"""Made-up fixtures for SPIKE-012 (CON-004: no real farmer data).
"plan" holds the only fields ADR-022 (2) allows: number of houses per type, bird type and its
number, county. "other" holds answers the builder must never send (land, budget, water, power,
warmth, ground, flock start, experience). Values in "other" are distinctive so a leak is visible.
Counties are names from the planner form's own list."""

TYPES = ("layers", "broilers", "kienyeji")


def other(n, **kw):
    base = {"length_m": f"7{n}", "width_m": f"4{n}", "budget_kes": f"73{n}10000",
            "water_source": "borehole", "power": "mains", "warmth": "warm",
            "ground": "flat_dry", "flock_start": "day_old_chicks", "experience": "kept_layers"}
    base.update(kw)
    return base


FIXTURES = {
    "layers-only": {"plan": {"county": "Nakuru", "types": {"layers": {"birds": 1200, "houses": 1}}},
                    "other": other(1)},
    "broilers-only": {"plan": {"county": "Kiambu", "types": {"broilers": {"birds": 2000, "houses": 1}}},
                      "other": other(2, power="solar", flock_start="n/a")},
    "kienyeji-only": {"plan": {"county": "Machakos", "types": {"kienyeji": {"birds": 800, "houses": 1}}},
                      "other": other(3, water_source="rain_tank", power="none",
                                     experience="few_home_chickens")},
    "mix": {"plan": {"county": "Kisumu", "types": {"layers": {"birds": 1200, "houses": 1},
                                                     "broilers": {"birds": 2000, "houses": 1},
                                                     "kienyeji": {"birds": 800, "houses": 1}}},
            "other": other(4, water_source="piped", warmth="cool")},
    "large-flock": {"plan": {"county": "Uasin Gishu", "types": {"layers": {"birds": 4800, "houses": 2}}},
                    "other": other(5, ground="sloping", experience="first_time")},
}
# Twin of layers-only: same types, numbers, county; every other answer different (AC2).
FIXTURES["layers-only-twin"] = {
    "plan": {"county": "Nakuru", "types": {"layers": {"birds": 1200, "houses": 1}}},
    "other": other(9, water_source="none", power="none", warmth="cool", ground="sloping",
                   flock_start="ready_to_lay", experience="first_time"),
}
AC_FIXTURES = ("layers-only", "broilers-only", "kienyeji-only", "mix", "large-flock")
LANGS = ("en", "sw")

# DRAFT part names (T-076 Open question 4): made up by the implementer, "draft, not approved".
# TASK-048's approved wording entries must equal these or the spelling is rechecked.
LABELS = {
    "en": {
        "feeders": "feeders", "drinkers": "drinkers",
        "layers": "layer hens", "broilers": "broiler chickens", "kienyeji": "kienyeji chickens",
        "house_layers": "layer house", "house_broilers": "broiler house",
        "house_kienyeji": "kienyeji house",
        "feed_store": "feed store", "water_point": "water point", "manure_shed": "manure shed",
        "clean_entry": "clean entry with footbath",
        "roof": "iron-sheet roof", "mesh": "mesh wall", "dwarf": "block dwarf wall",
    },
    "sw": {
        "feeders": "vyombo vya chakula", "drinkers": "vyombo vya maji",
        "layers": "kuku wa mayai", "broilers": "kuku wa nyama", "kienyeji": "kuku wa kienyeji",
        "house_layers": "banda la kuku wa mayai", "house_broilers": "banda la kuku wa nyama",
        "house_kienyeji": "banda la kuku wa kienyeji",
        "feed_store": "stoo ya chakula", "water_point": "kituo cha maji",
        "manure_shed": "banda la samadi", "clean_entry": "mlango safi wenye dawa ya miguu",
        "roof": "paa la mabati", "mesh": "ukuta wa wavu", "dwarf": "ukuta mfupi wa matofali",
    },
}
