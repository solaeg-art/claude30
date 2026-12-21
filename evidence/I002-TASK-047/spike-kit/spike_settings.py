"""SPIKE-012 settings (outside every repository). No key lives here or anywhere in this copy.
The proxy adds the real key to HTTPS requests for api.openai.com; the script sends only the
placeholder below, which is plainly not key-shaped."""
from decimal import Decimal

ENDPOINT = "https://api.openai.com/v1/images/generations"
DUMMY_AUTHORIZATION = "Bearer PLACEHOLDER-NOT-A-KEY"

# UNCONFIRMED (T-076 Open question 7, pass 1): published OpenAI docs could not be read in the
# prepare session (host not allowed by the session proxy). Model id, field names, size value and
# token prices below are from the lead's/ADR-022 wording and the implementer's recall of the
# gpt-image-1 API, NOT from a published page. The lead confirms them (or edits them) and sets
# CONFIRMED_FROM_DOCS = True; until then live commands need --accept-unconfirmed.
CONFIRMED_FROM_DOCS = False
MODEL_ID = "gpt-image-2"
SIZE = "1536x1024"
QUALITY = "medium"
FIELD_FORMAT = "output_format"            # value "jpeg" | "webp" | "png"
FIELD_COMPRESSION = "output_compression"  # integer 0-100, jpeg and webp only

# Token prices, USD per million tokens. None = not confirmed: cost reads "not given" and the
# script counts the fallback below toward the cap (SRC-066: about USD 0.041 a picture).
PRICE_TEXT_IN = None
PRICE_IMAGE_IN = None
PRICE_IMAGE_OUT = None
PRICE_SOURCE = "not confirmed (docs unreachable in prepare session)"
FALLBACK_PER_PICTURE = Decimal("0.041")

# The ladder (Goal, Procedure): whole 10-picture rounds, highest quality first.
RUNGS = [("jpeg", 80), ("jpeg", 60), ("jpeg", 40), ("jpeg", 20), ("webp", 40)]
CAP_USD = Decimal("2.60")
MAX_RESENDS = 5
TIMEOUT_SECONDS = 150
LIMIT_BYTES = 300_000          # "300 KB" read as 300 x 1000 (stricter); 307_200 also shown
LIMIT_BYTES_1024 = 307_200
