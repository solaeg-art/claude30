# Fixtures (made-up; no real farmer data)

Only the plan fields are sent. The other answers are listed to show they are never sent.

| fixture | county | plan (sent) | other answers (never sent) |
|---|---|---|---|
| layers-only | Nakuru | {"layers": {"birds": 1200, "houses": 1}} | {"length_m": "71", "width_m": "41", "budget_kes": "73110000", "water_source": "borehole", "power": "mains", "warmth": "warm", "ground": "flat_dry", "flock_start": "day_old_chicks", "experience": "kept_layers"} |
| broilers-only | Kiambu | {"broilers": {"birds": 2000, "houses": 1}} | {"length_m": "72", "width_m": "42", "budget_kes": "73210000", "water_source": "borehole", "power": "solar", "warmth": "warm", "ground": "flat_dry", "flock_start": "n/a", "experience": "kept_layers"} |
| kienyeji-only | Machakos | {"kienyeji": {"birds": 800, "houses": 1}} | {"length_m": "73", "width_m": "43", "budget_kes": "73310000", "water_source": "rain_tank", "power": "none", "warmth": "warm", "ground": "flat_dry", "flock_start": "day_old_chicks", "experience": "few_home_chickens"} |
| mix | Kisumu | {"layers": {"birds": 1200, "houses": 1}, "broilers": {"birds": 2000, "houses": 1}, "kienyeji": {"birds": 800, "houses": 1}} | {"length_m": "74", "width_m": "44", "budget_kes": "73410000", "water_source": "piped", "power": "mains", "warmth": "cool", "ground": "flat_dry", "flock_start": "day_old_chicks", "experience": "kept_layers"} |
| large-flock | Uasin Gishu | {"layers": {"birds": 4800, "houses": 2}} | {"length_m": "75", "width_m": "45", "budget_kes": "73510000", "water_source": "borehole", "power": "mains", "warmth": "warm", "ground": "sloping", "flock_start": "day_old_chicks", "experience": "first_time"} |
| layers-only-twin | Nakuru | {"layers": {"birds": 1200, "houses": 1}} | {"length_m": "79", "width_m": "49", "budget_kes": "73910000", "water_source": "none", "power": "none", "warmth": "cool", "ground": "sloping", "flock_start": "ready_to_lay", "experience": "first_time"} |

`layers-only-twin` has the same plan as `layers-only` and different other answers (AC2 twin pair).

## Part names (DRAFT, not approved; made up by the implementer)

### en
| part | name |
|---|---|
| feeders | feeders |
| drinkers | drinkers |
| layers | layer hens |
| broilers | broiler chickens |
| kienyeji | kienyeji chickens |
| house_layers | layer house |
| house_broilers | broiler house |
| house_kienyeji | kienyeji house |
| feed_store | feed store |
| water_point | water point |
| manure_shed | manure shed |
| clean_entry | clean entry with footbath |
| roof | iron-sheet roof |
| mesh | mesh wall |
| dwarf | block dwarf wall |

### sw
| part | name |
|---|---|
| feeders | vyombo vya chakula |
| drinkers | vyombo vya maji |
| layers | kuku wa mayai |
| broilers | kuku wa nyama |
| kienyeji | kuku wa kienyeji |
| house_layers | banda la kuku wa mayai |
| house_broilers | banda la kuku wa nyama |
| house_kienyeji | banda la kuku wa kienyeji |
| feed_store | stoo ya chakula |
| water_point | kituo cha maji |
| manure_shed | banda la samadi |
| clean_entry | mlango safi wenye dawa ya miguu |
| roof | paa la mabati |
| mesh | ukuta wa wavu |
| dwarf | ukuta mfupi wa matofali |

## Request settings (from SRC-067 (read 2026-12-21), second-hand capture of OpenAI's docs, medium confidence)

model `gpt-image-2.6-flare` (comparison picture: `gpt-image-2.6-sunburst`), `complexity` medium, size `1536x1024`, quality `medium`, fields `output_format`, `output_compression`, n 1; no `user`, no `safety_identifier`. Prices: Standard tier, USD per 1M tokens: text input 5, image input 8, image output 30; SRC-067 Q5, read 2026-12-21.