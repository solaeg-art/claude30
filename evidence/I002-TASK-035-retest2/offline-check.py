"""T-065 AC2 offline gate. No key, no network (sockets blocked below), no request. Runs the release's own code
(kenya-poultry b991c23, the spike copy built by `git archive`) on made-up reply texts.

Run from /home/user/spike-011b:
  env -u SPIKE011_ANTHROPIC_KEY -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN venv/bin/python offline-check.py
(a) well-formed replies pass for step 1 and for step 2 with one, two and three bird types (T-063 cases, re-run
    separately by running its offline-check.py against this copy; its output is recorded beside this file);
(b) the system text the real path sends for the six fixtures x two steps x two languages holds each required
    marker once, the five slot names, and the mapping of {asked} and {birds};
(c) slot-name wall: the request's `rules` hold the five source names, and a reply written by following the
    instruction text literally passes the check and plans.fill; one written with {asked_total} or {birds_total}
    is refused as unlisted_slot.
"""
import os
import socket
import sys

SPIKE = "/home/user/spike-011b"
sys.path[:0] = [SPIKE, SPIKE + "/copy"]
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "spike_settings")


def blocked(*a, **k):
    raise OSError("offline gate: no outbound connection allowed")


socket.socket.connect = blocked
socket.socket.connect_ex = blocked
import django  # noqa: E402
django.setup()
from apps.planner import check, client, plans  # noqa: E402
import run_spike  # noqa: E402  (only its prepare(); no request is made)
from fixtures import FIXTURES, LANGS  # noqa: E402

failures = []


def ok(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + (f"   [{detail}]" if detail else ""))
    if not cond:
        failures.append(label)


print(f"release check module: {check.__file__}")
print(f"client module: {client.__file__}")
print("REPLY_CAPS:", client.REPLY_CAPS, "| LIVE (not switched on here):", client.LIVE)

# ---- (a) well-formed replies, step 1 and step 2 with one, two, three bird types
print("\n== (a) well-formed replies (made-up words, no slots)")
BODY = "Keep the house clean and dry."
for label, layout in (("step 1", check.SECTIONS),
                      ("step 2, layers", check.step2_layout(["layers"])),
                      ("step 2, layers+broilers", check.step2_layout(["layers", "broilers"])),
                      ("step 2, layers+broilers+kienyeji", check.step2_layout(["layers", "broilers", "kienyeji"]))):
    reply = "\n".join(f"[{n}]\n{BODY}" for n in layout)
    try:
        check.parse(reply, layout)
        parsed = True
    except check.Unparsed as exc:
        parsed = f"{exc} ({exc.reason})"
    reason = check.refusal_reason(reply, {}, {}, "en", layout)
    ok(f"well-formed {label}: parse passes, refusal_reason is None", parsed is True and reason is None,
       f"layout={layout} parse={parsed} reason={reason}")

# ---- (b) the system text the real path sends
print("\n== (b) system text through the release's own _real_messages_kwargs, six fixtures x two steps x two languages")
REQUIRED = {1: ("space", "money"),
            2: ("money_meaning", "comparison", "roadmap_layers", "roadmap_broilers", "roadmap_kienyeji")}
SLOTS_IN_TEXT = ("{land_length}", "{land_width}", "{asked}", "{birds}", "{budget}")
combos = 0
b_fail = []
c_fail = []
rules_keys = ("land_length", "land_width", "asked_total", "birds_total", "budget")
for fx in FIXTURES:
    for step in (1, 2):
        for lang in LANGS:
            combos += 1
            tag = f"{fx}/step{step}/{lang}"
            prep = run_spike.prepare({"step": step, "fixture": fx, "lang": lang})
            layout_name = "step1" if step == 1 else "step2"
            request = client.build_request(prep["inputs"], lang, prep["slots"])
            kw = client._real_messages_kwargs(request, layout_name)
            system = kw["system"]
            probs = []
            for name in REQUIRED[step]:
                n = system.count(f"[{name}]")
                if n != 1:
                    probs.append(f"[{name}] x{n}")
            for slot in SLOTS_IN_TEXT:
                if slot not in system:
                    probs.append(f"{slot} missing")
            if "{asked} stands for asked_total" not in system or "{birds} stands for birds_total" not in system:
                probs.append("asked/birds mapping missing")
            if "{land_length}, {land_width} and {budget} stand for the request values of the same name" not in system:
                probs.append("other-three mapping missing")
            if kw["max_tokens"] != (2500 if step == 1 else 5000):
                probs.append(f"max_tokens {kw['max_tokens']}")
            if tuple(kw) != client.REAL_REQUEST_KEYS:
                probs.append("request keys")
            if probs:
                b_fail.append((tag, probs))
            # ---- (c) request keys and the literal follower
            missing = [k for k in rules_keys if k not in request["rules"] or request["rules"][k] is None]
            if missing:
                c_fail.append((tag, f"rules missing {missing}"))
            layout = check.SECTIONS if step == 1 else prep["check_layout"]
            if lang == "en":
                prose = "Keep the house clean and dry. Ask a registered vet when in doubt."
            else:
                prose = "Weka nyumba safi na kavu. Muulize daktari wa mifugo aliyesajiliwa ukiwa na shaka."
            facts = ("Land: {land_length} by {land_width}. Birds asked for: {asked}. Birds the plan holds: {birds}. "
                     "Budget: {budget}. ")
            parts = []
            for name in layout:
                parts += [f"[{name}]", (facts if name in ("money_meaning", "space") else "") + prose]
            literal = "\n".join(parts)
            reason = check.refusal_reason(literal, prep["inputs"], prep["slots"], lang, layout)
            try:
                filled = check.check_reply(literal, prep["inputs"], prep["slots"], lang, layout)
                direct = [plans.fill(t, prep["slots"], lang) for t in check.parse(literal, layout).values()]
                clean = all("{" not in t and "}" not in t for t in filled.values()) and len(direct) == len(layout)
                err = None
            except Exception as exc:  # noqa: BLE001 - report
                clean, err = False, f"{type(exc).__name__}: {exc}"
            if reason is not None or not clean:
                c_fail.append((tag, f"literal reply refused: reason={reason} err={err}"))
            wall = literal.replace("{asked}", "{asked_total}").replace("{birds}", "{birds_total}")
            wall_reason = check.refusal_reason(wall, prep["inputs"], prep["slots"], lang, layout)
            if wall_reason != "unlisted_slot":
                c_fail.append((tag, f"asked_total/birds_total reply gave {wall_reason}, expected unlisted_slot"))
ok(f"(b) system text holds each marker once, the five slots and both mappings, max_tokens and request keys, {combos} combinations",
   not b_fail, "; ".join(f"{t}: {p}" for t, p in b_fail[:5]))
ok(f"(c) rules hold land_length, land_width, asked_total, birds_total, budget (not None), the literal-follower reply "
   f"passes check.refusal_reason (None), check_reply and plans.fill, and the {{asked_total}}/{{birds_total}} reply is "
   f"refused as unlisted_slot, {combos} combinations", not c_fail,
   "; ".join(f"{t}: {p}" for t, p in c_fail[:5]))

print("\nsystem text step 1 (as sent):\n  " + client.AI_INSTRUCTIONS)
print("\nsystem text step 2 (as sent):\n  " + client.STEP2_INSTRUCTIONS)
print("\nGATE RESULT:", "PASS (a)(b)(c): a literal follower is not refused by construction" if not failures
      else f"FAIL: {failures}")
sys.exit(1 if failures else 0)
