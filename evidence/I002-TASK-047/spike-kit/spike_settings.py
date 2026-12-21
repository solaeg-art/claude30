"""SPIKE-012 settings (outside every repository). No key lives here or anywhere in this copy.
The proxy adds the real key to HTTPS requests for api.openai.com; the script sends only the
placeholder below, which is plainly not key-shaped."""
from decimal import Decimal

ENDPOINT = "https://api.openai.com/v1/images/generations"
DUMMY_AUTHORIZATION = "Bearer PLACEHOLDER-NOT-A-KEY"

# Model, fields and prices: .discovery/I-002/evidence/SRC-067.md (lead's capture of OpenAI's docs,
# read 2026-12-21; medium confidence, second hand). A field or id the live endpoint rejects stops
# the run for the lead (S9); the script never guesses.
CONFIRMED_FROM_DOCS = True
SOURCE = "SRC-067 (read 2026-12-21)"
MODEL_ID = "gpt-image-2.6-flare"            # alias, no dated snapshot; reply `model` is recorded
SUNBURST_MODEL_ID = "gpt-image-2.6-sunburst"  # one comparison picture, reported apart
COMPLEXITY = "medium"                        # sent on every request
SIZE = "1536x1024"
QUALITY = "medium"
FIELD_FORMAT = "output_format"               # jpeg | webp | png
FIELD_COMPRESSION = "output_compression"     # 0-100, jpeg and webp only
# never sent: user, safety_identifier

# Standard prices, USD per 1M tokens (SRC-067 Q5): same for flare and sunburst.
PRICE_TEXT_IN = Decimal("5")
PRICE_IMAGE_IN = Decimal("8")
PRICE_IMAGE_OUT = Decimal("30")
PRICE_SOURCE = "Standard tier, USD per 1M tokens: text input 5, image input 8, image output 30; SRC-067 Q5, read 2026-12-21"
TOKEN_LINE = 1650                            # packet check line: image output tokens a picture
# Q14: a reply without usage counts the highest cost seen so far, else this figure.
NO_USAGE_FALLBACK = Decimal("0.07")
SUNBURST_RESERVE = Decimal("0.05")           # Q15: kept under the cap until the sunburst picture is made

RUNGS = [("jpeg", 80), ("jpeg", 60), ("jpeg", 40), ("jpeg", 20), ("webp", 40)]
CAP_USD = Decimal("2.60")
MAX_RESENDS = 5
TIMEOUT_SECONDS = 150
LIMIT_BYTES = 300_000          # "300 KB" read as 300 x 1000 (stricter); 307_200 also shown
LIMIT_BYTES_1024 = 307_200
