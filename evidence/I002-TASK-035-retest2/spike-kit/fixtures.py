"""Made-up fixtures for SPIKE-011 (CON-004: no real farmer data). Each is a
set of posted answers, as the planner form posts them; run_spike reads them
through the release's own validate.read and step1.allowed_inputs."""
BASE = {
    "unit": "metres", "county": "Nakuru",
    "water_source": "borehole", "power": "mains",
    "warmth": "warm", "ground": "flat_dry", "experience": "kept_layers",
}
FIXTURES = {
    "layers-only": {
        **BASE, "length": "60", "width": "30", "budget": "6000000",
        "type_layers": "on", "layers": "800", "flock_start_layers": "day_old_chicks",
    },
    "broilers-only": {
        **BASE, "county": "Kiambu", "length": "50", "width": "25", "budget": "4000000",
        "type_broilers": "on", "broilers": "1500", "power": "solar",
    },
    "kienyeji-only": {
        **BASE, "county": "Machakos", "length": "40", "width": "25", "budget": "3000000",
        "type_kienyeji": "on", "kienyeji": "500", "flock_start_kienyeji": "young_birds",
        "water_source": "rain_tank", "power": "none", "experience": "few_home_chickens",
    },
    "mix": {
        **BASE, "county": "Kisumu", "length": "120", "width": "80", "budget": "30000000",
        "type_layers": "on", "layers": "1200", "flock_start_layers": "ready_to_lay",
        "type_broilers": "on", "broilers": "2000",
        "type_kienyeji": "on", "kienyeji": "800", "flock_start_kienyeji": "day_old_chicks",
    },
    "large-flock": {
        **BASE, "county": "Uasin Gishu", "length": "400", "width": "250", "budget": "300000000",
        "type_layers": "on", "layers": "4800", "flock_start_layers": "day_old_chicks",
        "water_source": "piped", "ground": "sloping",
    },
    "far-too-small": {
        **BASE, "county": "Siaya", "length": "12", "width": "8", "budget": "150000",
        "type_layers": "on", "layers": "300", "flock_start_layers": "day_old_chicks",
        "type_broilers": "on", "broilers": "400", "experience": "first_time",
    },
}
LANGS = ("en", "sw")
