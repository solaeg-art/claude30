"""Local-only diagnostic: can the practice copy reach the demo DB with a given
NAKURU_PROCESS role, and how many synthetic phones are seeded?

Never prints credentials or values from the env file. Usage:
    NAKURU_ENV_FILE=/home/user/nakuru-ci.env python diag_db.py <role>
"""
import os
import sys

PLATFORM = "/home/user/nakuru-poultry-platform"

role = sys.argv[1] if len(sys.argv) > 1 else "owner"
os.environ["NAKURU_PROCESS"] = role
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings.demo"
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.path.insert(0, PLATFORM)
os.chdir(PLATFORM)

import django  # noqa: E402

django.setup()

from django.db import connection  # noqa: E402

try:
    with connection.cursor() as cur:
        cur.execute("select current_user")
        db_user = cur.fetchone()[0]
        cur.execute("select count(*) from parties_account")
        accounts = cur.fetchone()[0]
        cur.execute("select count(*) from parties_account where phone like '+2547%'")
        phones = cur.fetchone()[0]
    print(f"role={role} OK db_user={db_user} accounts={accounts} madeup_phones={phones}")
except Exception as exc:  # noqa: BLE001 - diagnostic
    print(f"role={role} FAIL {type(exc).__name__}: {exc}")
    sys.exit(1)
