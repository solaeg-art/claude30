"""Spike copy settings (outside the repository). No database is used. The credential here is a
made-up placeholder; run_spike.py sets the real one in memory from SPIKE011_ANTHROPIC_KEY
and it never appears here."""
import os
os.environ.setdefault("NAKURU_PROCESS", "owner")
os.environ.setdefault("NAKURU_DB_NAME", "spike011")
os.environ.setdefault("NAKURU_DB_PLANNER_NAME", "spike011_planner")
from config.settings.test import *  # noqa: F401,F403
PLANNER_MODEL = "claude-sonnet-5-5"
PLANNER_AI_CREDENTIAL = "placeholder-not-a-key"
