"""Fixed instruction texts and the request builder's text part (ADR-022 (2), (6); Q-193 Ruling B).
Every block is a constant; the prompt is only blocks plus plan fields. Subject 1 = whole farm
(the 10 criteria pictures). Subjects 2 (cutaway of one type's house) and 3 (inside view) are
supplementary (Open question 1, only if komy agrees)."""
import hashlib
from fixtures import LABELS, TYPES

S1_HEAD = ("Make one photo-like, labelled 3D view of a whole small poultry farm, seen from above and "
           "to one side, standing on plain open ground. Each house has a wooden frame, an iron-sheet "
           "roof, mesh walls and a block dwarf wall. Birds are inside, with feeders and drinkers, and "
           "the floor is not crowded. Also show a feed store, a water point, a manure shed and a "
           "clean entry with a footbath.")
S2_HEAD = ("Make one photo-like, labelled 3D cutaway view of one poultry house with part of the roof "
           "and one wall cut away. The house has a wooden frame, an iron-sheet roof, mesh walls and a "
           "block dwarf wall. Birds are inside, with feeders and drinkers, and the floor is not crowded.")
S3_HEAD = ("Make one photo-like, labelled 3D view from inside one poultry house, looking along the "
           "house. The house has a wooden frame, an iron-sheet roof, mesh walls and a block dwarf wall. "
           "Birds are on the floor with feeders and drinkers, and the floor is not crowded.")
RULE_FRAME = ("Show the timber frame only at the corners, the door, the eave and the ridge, with mesh "
              "panels between, and no row of evenly spaced posts or rafters.")
RULE_NUMBERS = ("No numbers, no measurements, labels are part names only. Any figure in this request "
                "is for you to read and must not be written in the picture.")
RULE_LABELS = ("Write each label exactly as quoted in the list below, spelled as quoted, once each, "
               "and no other text anywhere in the picture.")
RULE_NEW = "Draw everything new; copy nothing from any picture, logo or reference."
COMMON = {1: S1_HEAD, 2: S2_HEAD, 3: S3_HEAD}


def q(words):
    return ", ".join(f'"{w}"' for w in words)


def type_block(lang, t, houses, birds):
    """Per bird type, per language: the fixed per-type instruction (clause text + part names)."""
    L = LABELS[lang]
    return (f"{t.capitalize()} type: {houses} house{'s' if houses != 1 else ''} with {birds} birds. "
            f"Labels for this type: {q([L['house_' + t], L['feeders'], L['drinkers'], L[t]])}.")


def place_block(lang):
    L = LABELS[lang]
    return f"Labels for the farm's places: {q([L['feed_store'], L['water_point'], L['manure_shed'], L['clean_entry']])}."


def part_block(lang, t):
    L = LABELS[lang]
    return (f"Labels for the {t} house: {q([L['house_' + t], L['roof'], L['mesh'], L['dwarf'], L['feeders'], L['drinkers'], L[t]])}.")


def county_block(county):
    return f"The farm is in {county} County, Kenya."


def fixed_blocks():
    """name -> exact text, for instructions.md and its sha256 list."""
    blocks = {"s1.head": S1_HEAD, "s2.head": S2_HEAD, "s3.head": S3_HEAD, "rule.frame": RULE_FRAME,
              "rule.numbers": RULE_NUMBERS, "rule.labels": RULE_LABELS, "rule.new": RULE_NEW}
    for lang in ("en", "sw"):
        blocks[f"s1.places.{lang}"] = place_block(lang)
        for t in TYPES:
            blocks[f"s1.type.{t}.{lang}"] = type_block(lang, t, "{houses}", "{birds}")
            blocks[f"s2s3.type.{t}.{lang}"] = part_block(lang, t)
    blocks["county"] = county_block("{county}")
    return blocks


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_prompt(plan, lang, subject=1, only_type=None):
    """Uses ONLY plan['county'] and plan['types'] (type -> birds, houses). Nothing else is read."""
    types = plan["types"]
    parts = [COMMON[subject], RULE_FRAME, RULE_NUMBERS, RULE_LABELS, RULE_NEW]
    if subject == 1:
        for t in TYPES:  # fixed order, whatever the plan's key order
            if t in types:
                parts.append(type_block(lang, t, types[t]["houses"], types[t]["birds"]))
        parts.append(place_block(lang))
    else:
        t = only_type
        parts.append(f"Bird type: {t}, {types[t]['birds']} birds. " + part_block(lang, t))
    parts.append(county_block(plan["county"]))
    return "\n".join(parts)
