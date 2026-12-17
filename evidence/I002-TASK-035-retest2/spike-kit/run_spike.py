#!/usr/bin/env python
"""SPIKE-011 re-test 2 run script (TASK-035 third trial, T-065). Lives outside every repository.

Drives the release's own request builder, slot list and check (kenya-poultry
main b991c23, unchanged) with LIVE switched on in memory only, the model and a
made-up placeholder credential set for this copy only. Measures around the
library's message call. The real key is never here: it comes from the environment
variable SPIKE011_ANTHROPIC_KEY, in memory only. This script reads, writes and prints no
key; every written string passes a key-form scrubber.

Commands (see --help):
  probe     one real step 1 request, to try the proxy and the key path
  run       the full plan (100 step 2, 60 step 1), resumable
  report    write report.md from requests.jsonl
  scan      search the output for any string in the form of an Anthropic key
  selftest  offline: same code path with a fake library call, no network
"""
import argparse
import ast
import json
import os
import random
import re
import socket
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
COPY = HERE / "copy"
sys.path[:0] = [str(HERE), str(COPY)]
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "spike_settings")

MODEL = "claude-sonnet-5-5"
PLACEHOLDER = "placeholder-not-a-key"
PRICE_IN = Decimal("2")     # USD per million word-pieces read
PRICE_OUT = Decimal("10")   # USD per million word-pieces written
KES_RATE = Decimal("130")   # KES per USD (design "Capacity"); komy's own replaces it
N_STEP2, N_STEP1_PER_COMBO = 100, 5
STEP2_LIMIT, STEP1_LIMIT = 90.0, 60.0
KEY_FORM = re.compile(r"sk-ant-[A-Za-z0-9_\-]{8,}|sk-[A-Za-z0-9_\-]{20,}")
DEFAULT_OUT = Path("/home/user/claude30/evidence/I002-TASK-035-retest2")
OLD_DIRS = ("/home/user/spike-011/", "/home/user/claude30/evidence/I002-TASK-035/",
            "/home/user/claude30/evidence/I002-TASK-035-retest/")
EARLY_N = 8  # komy (2026-12-17): pause and ask after the first 8 step 2 replies if all 8 are refused for one reason
FIVE_SLOTS = ("land_length", "land_width", "asked", "birds", "budget")
DEFAULT_STATE = Path("/home/user/spike-011b/state")  # explicit, outside every repository


KEY_ENV = "SPIKE011_ANTHROPIC_KEY"
SECRET = {"value": None}


def scrub(text):
    """Replace any key-form string, and the actual key value, in a text."""
    value = SECRET["value"]
    if value:
        text = text.replace(value, "[REDACTED:credentials]")
    return KEY_FORM.sub("[REDACTED:credentials]", text)


class Redacting:
    """Wraps stdout/stderr so nothing printed, even a traceback, can hold the key."""

    def __init__(self, stream):
        self.stream = stream

    def write(self, text):
        return self.stream.write(scrub(text))

    def flush(self):
        self.stream.flush()

    def __getattr__(self, name):
        return getattr(self.stream, name)


def money(value, places=6):
    return str(Decimal(value).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP))


def cost_of(tokens_in, tokens_out):
    if tokens_in is None or tokens_out is None:
        return None
    return (Decimal(tokens_in) * PRICE_IN + Decimal(tokens_out) * PRICE_OUT) / Decimal(1_000_000)


# ---------------------------------------------------------------- the plan

def make_plan():
    """The fixed, deterministic request list: 100 step 2 then 60 step 1."""
    from fixtures import FIXTURES, LANGS
    combos = [(name, lang) for name in FIXTURES for lang in LANGS]
    plan = []
    for k in range(N_STEP2):
        name, lang = combos[k % len(combos)]
        plan.append({"id": f"s2-{k + 1:03d}", "step": 2, "fixture": name, "lang": lang})
    k = 0
    for rep in range(N_STEP1_PER_COMBO):
        for name, lang in combos:
            k += 1
            plan.append({"id": f"s1-{k:03d}", "step": 1, "fixture": name, "lang": lang})
    return plan


def prepare(item):
    """The release's own computation for one item: inputs, slots, layout."""
    from apps.planner import check, step1, step2, validate
    from apps.planner.fit_tables import TableSet
    from fixtures import FIXTURES
    values = dict(FIXTURES[item["fixture"]])
    low, high = step1.bird_range(TableSet())
    answers, failing = validate.read(values, low, high)
    if failing:
        raise RuntimeError(f"fixture {item['fixture']} fails the form's own checks: {failing}")
    outputs = step1.build(answers)
    inputs = step1.allowed_inputs(values, answers)
    if item["step"] == 1:
        return {"inputs": inputs, "slots": step1.claude_outputs(outputs), "layout": "step1",
                "kinds": None, "case": outputs["case"]}
    s2 = step2.build(inputs)
    return {"inputs": inputs, "slots": step1.claude_outputs(s2["base"]),
            "layout": "step2", "kinds": s2["kinds"],
            "case": s2["base"]["case"], "check_layout": check.step2_layout(s2["kinds"])}


def observe(reply, layout, kinds, step):
    """Numbers and names only from one reply that arrived (T-065 AC5): the
    release's own marker rule and slot parser run in memory; no reply text is
    kept. Marker and slot names are cut to word characters, at most 30 long."""
    from string import Formatter
    from apps.planner import check
    if not isinstance(reply, str):
        return None

    def clean(name):
        name = name or "<empty>"
        return name if re.fullmatch(r"\w{1,30}", name) else "<other>"

    markers, before, sections, current = [], 0, {}, None
    for line in reply.splitlines():
        found = check._MARKER.match(line.strip())
        if found:
            current = clean(found.group(1))
            markers.append(current)
            sections.setdefault(current, [])
        elif current is None:
            before += 1 if line.strip() else 0
        else:
            sections[current].append(line)
    slots, budget_in, braces_ok = {}, [], True
    for name, lines in sections.items():
        try:
            for _, field, spec, conv in Formatter().parse("\n".join(lines)):
                if field is None:
                    continue
                label = clean(field)
                if spec or conv:  # a format part makes it a different, unlisted slot: keep it visible
                    label = (label + ":format")[:40]
                slots[label] = slots.get(label, 0) + 1
                if field == "budget" and name not in budget_in:
                    budget_in.append(name)
        except ValueError:
            braces_ok = False
    want = list(layout)
    roadmaps = [m for m in markers if m.startswith("roadmap_")]
    return {
        "markers": markers,
        "text_lines_before_first_marker": before,
        "section_set_equals_layout": set(markers) == set(want) and len(markers) == len(set(markers)),
        "section_order_equals_layout": markers == want,
        "sections_extra": sorted(set(markers) - set(want)),
        "sections_missing": [m for m in want if m not in markers],
        "sections_repeated": len(markers) - len(set(markers)),
        "roadmap_wanted": sum(1 for m in want if m.startswith("roadmap_")),
        "roadmap_written": len(roadmaps),
        "roadmap_extra": sorted({m for m in roadmaps if m not in want}),
        "roadmap_missing": [m for m in want if m.startswith("roadmap_") and m not in markers],
        "slots": slots,
        "slots_outside_five": sorted(n for n in slots if n not in FIVE_SLOTS),
        "slots_distinct": len(slots),
        "braces_ok": braces_ok,
        "budget_uses": slots.get("budget", 0) if step == 2 else None,
        "budget_sections": budget_in if step == 2 else None,
    }


# ------------------------------------------------------------ measurement

class Meter:
    """Measures around the release's call, in memory. build_request runs in
    the caller's thread (it makes the record), _real_answer in the call's own
    thread (it hands the record on), and the library's message call is
    wrapped to read time and usage."""

    def __init__(self):
        self.tls = threading.local()
        self.by_request = {}
        self.lock = threading.Lock()
        self.calls = 0

    def install(self, fake=None):
        import anthropic
        from anthropic.resources import messages as msgs
        from apps.planner import client

        meter = self
        orig_build = client.build_request
        orig_real = client._real_answer
        orig_create = fake or msgs.Messages.create

        def build_request(inputs, lang, rules):
            request = orig_build(inputs, lang, rules)
            rec = {"done": threading.Event(), "tokens_in": None, "tokens_out": None,
                   "stop_reason": None, "max_tokens": None, "api_seconds": None, "api_class": None,
                   "keys_ok": None}
            with meter.lock:
                meter.by_request[id(request)] = rec
            meter.tls.rec = rec
            return request

        def real_answer(request, timeout, layout="step1"):
            rec = meter.by_request.get(id(request))
            meter.tls.inner = rec
            try:
                return orig_real(request, timeout, layout)
            finally:
                if rec is not None:
                    rec["done"].set()

        def create(self, *args, **kwargs):
            rec = getattr(meter.tls, "inner", None)
            with meter.lock:
                meter.calls += 1
            if rec is not None:
                rec["max_tokens"] = kwargs.get("max_tokens")  # as the release built it
                rec["keys_ok"] = (tuple(kwargs) == client.REAL_REQUEST_KEYS
                                  and kwargs.get("model") == MODEL)
            t0 = time.perf_counter()
            try:
                message = orig_create(self, *args, **kwargs)
            except BaseException as exc:
                if rec is not None:
                    rec["api_seconds"] = time.perf_counter() - t0
                    status = getattr(exc, "status_code", None)
                    rec["api_class"] = type(exc).__name__ + (f"_{status}" if status else "")
                raise
            if rec is not None:
                rec["api_seconds"] = time.perf_counter() - t0
                usage = getattr(message, "usage", None)
                rec["tokens_in"] = getattr(usage, "input_tokens", None)
                rec["tokens_out"] = getattr(usage, "output_tokens", None)
                rec["stop_reason"] = getattr(message, "stop_reason", None)
            return message

        client.build_request = build_request
        client._real_answer = real_answer
        msgs.Messages.create = create
        self.anthropic = anthropic

    def take(self):
        return getattr(self.tls, "rec", None)


# ------------------------------------------------------------- one request

def send_one(meter, item, prep, budget_grace=5.0):
    """Send one request through the release's own ask and check; returns the
    result row (numbers and classes only)."""
    from apps.planner import check, client
    inputs, slots, layout, lang = prep["inputs"], prep["slots"], prep["layout"], item["lang"]
    started = time.monotonic()
    t0 = time.perf_counter()
    outcome, klass, reply, sub, seen = None, None, None, None, None
    try:
        reply = client.ask(inputs, lang, slots, started, layout=layout, kinds=prep["kinds"])
    except client.Failure as failure:
        outcome, klass = "no_reply", failure.kind
    seconds = time.perf_counter() - t0
    rec = meter.take()
    if rec is not None and outcome == "no_reply":
        rec["done"].wait(budget_grace)  # a late reply is still paid for: read its usage
    if outcome is None:
        chk_layout = prep.get("check_layout", check.SECTIONS) if item["step"] == 2 else check.SECTIONS
        seen = observe(reply, chk_layout, prep["kinds"], item["step"])
        reason = None
        try:
            check.check_reply(reply, inputs, slots, lang, chk_layout)
            outcome, klass, sub = "shown", "ok", "none"
        except check.Unparsed as exc:
            outcome, klass, sub = "refused_by_check", "layout", str(exc)  # the check's own sub-reason
        except check.Withheld as exc:
            outcome, klass = "refused_by_check", "content"
            sub = ",".join(str(r) for r in (exc.args[0] if exc.args else [])) or "content"
        if outcome == "refused_by_check":
            reason = check.refusal_reason(reply, inputs, slots, lang, chk_layout)
            klass = f"{klass}:{reason}"
    tokens_in = rec["tokens_in"] if rec else None
    tokens_out = rec["tokens_out"] if rec else None
    cost = cost_of(tokens_in, tokens_out)
    limit = STEP2_LIMIT if item["step"] == 2 else STEP1_LIMIT
    if outcome == "no_reply" and rec and rec["api_class"]:
        klass = f"{klass}:{rec['api_class']}"
    return {
        "id": item["id"], "step": item["step"], "fixture": item["fixture"], "lang": lang,
        "case": prep["case"], "seconds": round(seconds, 3),
        "within_limit": outcome != "no_reply" and seconds <= limit, "limit_seconds": limit,
        "tokens_in": tokens_in, "tokens_out": tokens_out,
        "cost_usd": money(cost) if cost is not None else None,
        "outcome": outcome, "class": klass, "sub_reason": sub, "observed": seen,
        "stop_reason": rec["stop_reason"] if rec else None,
        "max_tokens": rec["max_tokens"] if rec else None,
        "cut_short": bool(rec and rec["stop_reason"] == "max_tokens"),
        "request_ok": rec["keys_ok"] if rec else None,
        "model": MODEL, "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }


# ----------------------------------------------------------------- storage

def read_jsonl(path):
    if not path.exists():
        return []
    rows = []
    for line in path.read_text().splitlines():
        if line.strip():
            try:
                rows.append(json.loads(line))
            except ValueError:
                pass  # a half-written last line after a kill: ignored, id stays "sent"
    return rows


def append(path, row, lock):
    line = scrub(json.dumps(row, sort_keys=True)) + "\n"
    with lock:
        with open(path, "a") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())


# ------------------------------------------------------------------- setup

def live_checks():
    """Refuse to run live unless the credential path is the proxy's. Names
    only: no value is read out or printed."""
    problems = []
    for name in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
        if os.environ.get(name):
            problems.append(f"{name} is set in the environment (unset it; only SPIKE011_ANTHROPIC_KEY is used)")
    base = os.environ.get("ANTHROPIC_BASE_URL", "")
    if base and base.rstrip("/") != "https://api.anthropic.com":
        problems.append("ANTHROPIC_BASE_URL is not https://api.anthropic.com")
    if not os.environ.get("HTTPS_PROXY") and not os.environ.get("https_proxy"):
        problems.append("HTTPS_PROXY is not set (needed to reach api.anthropic.com)")
    return problems


def setup(offline, fake_cfg=None):
    import django
    django.setup()
    from django.conf import settings
    from apps.planner import client
    import anthropic
    assert settings.PLANNER_MODEL == MODEL and settings.PLANNER_AI_CREDENTIAL == PLACEHOLDER
    key = os.environ.get(KEY_ENV, "")
    if key:
        SECRET["value"] = key
    sys.stdout, sys.stderr = Redacting(sys.stdout), Redacting(sys.stderr)
    if offline:
        def blocked(*a, **k):
            raise OSError("selftest: no outbound connection allowed")
        socket.socket.connect = blocked
        socket.socket.connect_ex = blocked
    else:
        if not key:
            print(f"STOP: {KEY_ENV} is not set in the environment. Add it to the cloud "
                  "environment (komy's step), start a new session, and run again.")
            sys.exit(2)
        problems = live_checks()
        if problems:
            print("STOP:", *problems, sep="\n  ")
            sys.exit(2)
        host = anthropic.Anthropic(api_key="placeholder").base_url.host
        if host != "api.anthropic.com":
            print("STOP: the library's host is not api.anthropic.com")
            sys.exit(2)
    if key:
        settings.PLANNER_AI_CREDENTIAL = key  # in memory only; never printed, logged or written
    client.LIVE = True  # in memory only; the repository is not changed
    meter = Meter()
    meter.install(fake=make_fake(fake_cfg) if offline else None)
    return meter


def literal_text(layout, kinds, budget_in="money_meaning"):
    """A reply written exactly as the instruction text says (made-up words, no
    number): the markers alone on their lines, the five slots by the names the
    instructions give ({asked}, {birds}), nothing before the first marker."""
    from apps.planner import check
    names = check.step2_layout(kinds or ["layers"]) if layout == "step2" else check.SECTIONS
    body = {"money_meaning": "Your land is {land_length} long and {land_width} wide. You asked for {asked} birds "
                             "and the plan holds {birds}.",
            "comparison": "Renting, leasing and building each have good and weak sides.",
            "space": "The house gives room for {birds} of the {asked} birds you asked for.",
            "money": "Your budget is {budget}."}
    parts = []
    for name in names:
        line = body.get(name, "Look after the birds and ask a registered vet when in doubt.")
        if layout == "step2" and name == budget_in:
            line += " Your budget is {budget}."
        parts += [f"[{name}]", line]
    return "\n".join(parts)


def variant_text(variant, layout, kinds):
    """Offline kit-check replies: the literal reply and a few broken ones."""
    from apps.planner import check
    kinds = kinds or ["layers"]
    good = literal_text(layout, kinds, budget_in="comparison" if variant == "budget_comparison" else "money_meaning")
    if variant in ("ok", "budget_comparison"):
        return good
    if variant == "text_before":
        return "Here is your plan.\n" + good
    if variant == "extra_roadmap":
        spare = [k for k in ("layers", "broilers", "kienyeji") if k not in kinds] or ["layers"]
        return good + f"\n[roadmap_{spare[0]}]\nExtra words."
    if variant == "missing_roadmap":
        return "\n".join(good.splitlines()[:-2])
    if variant == "unknown_slot":
        return good.replace("{asked}", "{asked_total}").replace("{birds}", "{birds_total}")
    if variant == "format_slot":
        return good.replace("{birds}", "{birds:d}")
    if variant == "number_outside":
        return good + "\nAbout 12 birds."
    raise ValueError(variant)


def make_fake(cfg):
    """A fake library message call for the offline proof: no network. It
    answers with the release's own stand-in text so the real check runs, and
    can be told to be slow, fail or break the check."""
    import anthropic
    import httpx2 as httpx
    from apps.planner import client, standin
    cfg = cfg or {}
    rng = random.Random(cfg.get("seed", 7))
    lock = threading.Lock()
    state = {"n": 0}
    log = cfg.get("call_log")

    class Usage:
        def __init__(self, i, o):
            self.input_tokens, self.output_tokens = i, o

    class Message:
        def __init__(self, text, i, o, stop="end_turn"):
            self.content = [type("B", (), {"type": "text", "text": text})()]
            self.usage, self.stop_reason = Usage(i, o), stop

    def create(self, *args, **kwargs):
        with lock:
            state["n"] += 1
            n = state["n"]
        if log:
            with lock, open(log, "a") as handle:
                handle.write(f"{n}\n")
        request = ast.literal_eval(kwargs["messages"][0]["content"])
        layout = "step2" if kwargs["system"] == client.STEP2_INSTRUCTIONS else "step1"
        kinds = [k for k in ("layers", "broilers", "kienyeji") if f"type_{k}" in request["inputs"]]
        text = standin.text(request["lang"], layout, kinds)
        mode = cfg.get("mode", "standin")
        if mode == "script":  # offline kit check: one named variant per call, in call order
            variant = cfg["script"].pop(0)
            return Message(variant_text(variant, layout, kinds), 900, 400)
        if layout == "step2" and mode == "step2-bad":  # every step 2 reply: text before the first marker
            return Message(variant_text("text_before", layout, kinds), 900, 400)
        if layout == "step2" and mode == "step2-sub2":  # same class layout:layout, two layout sub-reasons
            return Message(variant_text("text_before" if n % 2 else "extra_roadmap", layout, kinds), 900, 400)
        if mode == "step2-slow3" and n == 3:
            time.sleep(cfg.get("slow", 4))
        if layout == "step2" and mode == "step2-mixed":  # two different refusal reasons alternate
            return Message(variant_text("text_before" if n % 2 else "unknown_slot", layout, kinds), 900, 400)
        time.sleep(cfg.get("delay", 0.05) * rng.uniform(0.5, 1.5))
        if n % 17 == 0:
            raise anthropic.APITimeoutError(request=httpx.Request("POST", "https://api.anthropic.com"))
        if n % 13 == 0:
            time.sleep(cfg.get("slow", 0))      # past the (short) test budget
        if n % 11 == 0:
            text = text + "\nAbout 12 birds."   # a number outside a slot: the check refuses
        stop = "max_tokens" if n % 7 == 0 else "end_turn"
        cap = kwargs["max_tokens"]  # the release's own cap for this step, as sent
        return Message(text, rng.randint(600, 1400), cap if stop == "max_tokens" else rng.randint(300, min(900, cap)), stop)

    return create


# ---------------------------------------------------------------- commands

def early_stop(results_path, items):
    """komy's early stop (2026-12-17): once the first EARLY_N step 2 requests are all recorded, if all are
    refused by the check for the same reason (same class), return a PAUSE message; else None. Never decides
    anything: the lead tells komy, and only komy's word lets the lead rerun with --continue-after-early-stop."""
    ids = [i["id"] for i in items if i["step"] == 2][:EARLY_N]
    if len(ids) < EARLY_N:
        return None
    byid = {r["id"]: r for r in read_jsonl(results_path)}
    if not all(i in byid for i in ids):
        return None
    rows = [byid[i] for i in ids]
    if all(r["outcome"] == "refused_by_check" for r in rows) and len({(r["class"], r.get("sub_reason")) for r in rows}) == 1:
        return (f"PAUSE (early stop): the first {EARLY_N} step 2 replies were all refused by the check for one reason "
                f"(class {rows[0]['class']}, sub-reason {rows[0]['sub_reason']}: the same class and the same sub-reason in all {EARLY_N}). Nothing more is sent. "
                f"Lead: tell komy and ask. Only if komy says to keep running, rerun with --continue-after-early-stop. "
                f"The run state is kept and resumable.")
    return None


def early_gate(results_path, items, stop, wait_seconds=150.0):
    """A step 2 request after the first EARLY_N waits until those are recorded, then checks the early stop."""
    ids = [i["id"] for i in items if i["step"] == 2][:EARLY_N]
    end = time.monotonic() + wait_seconds
    while time.monotonic() < end and not stop.is_set():
        recorded = {r["id"] for r in read_jsonl(results_path)}
        if all(i in recorded for i in ids):
            return early_stop(results_path, items)
        time.sleep(0.2)
    if stop.is_set():
        return None
    return (f"WAIT-TIMEOUT (not the same-reason stop): the first {EARLY_N} step 2 replies were not all recorded within "
            f"{wait_seconds:.0f} seconds, so the early-stop check could not be made; nothing more is sent. "
            f"Lead: look at the run (a slow or lost request), then rerun. Exit code 5.")


def cmd_run(args, items, resultfile, label):
    out, state = Path(args.out), Path(args.state)
    out.mkdir(parents=True, exist_ok=True)
    state.mkdir(parents=True, exist_ok=True)
    results_path, sent_path = out / resultfile, state / f"sent-{label}.jsonl"
    done = {r["id"] for r in read_jsonl(results_path)}
    sent = {r["id"] for r in read_jsonl(sent_path)}
    interrupted = sorted(sent - done)
    if interrupted and not args.retry_interrupted:
        print(f"INTERRUPTED earlier (sent, no result; NOT resent, may have been paid): {interrupted}")
        print("  rerun with --retry-interrupted to send these again")
    paused = early_stop(results_path, items) if not args.continue_after_early_stop else None
    if paused:
        print(paused)
        return 4
    todo = [i for i in items if i["id"] not in done and (i["id"] not in sent or args.retry_interrupted)]
    if args.max_requests:
        todo = todo[:args.max_requests]
    print(f"{label}: {len(done)} done, {len(todo)} to send this run, {len(interrupted)} interrupted")
    meter = SETUP["meter"]
    lock, stop = threading.Lock(), threading.Event()
    spent = sum(Decimal(r["cost_usd"]) for r in read_jsonl(results_path) if r.get("cost_usd"))
    stats = {"spent": spent, "api_fail_streak": 0, "sent": 0}
    deadline = time.monotonic() + args.budget_seconds if args.budget_seconds else None

    # Compute the release's inputs, slots and layout once per (step, fixture),
    # in this thread, before any request: it is heavy (seconds) and must not
    # compete with the timing of requests in flight.
    preps = {}
    for item in todo:
        key = (item["step"], item["fixture"])
        if key not in preps:
            preps[key] = prepare(item)

    def work(item):
        try:
            work_inner(item)
        except Exception as exc:  # noqa: BLE001 - never lose the run to one bad item
            print(f"STOP: {item['id']} raised {type(exc).__name__}")
            stop.set()

    def work_inner(item):
        if stop.is_set() or (deadline and time.monotonic() > deadline):
            return
        if stats["spent"] >= Decimal(str(args.cap_usd)):
            print(f"STOP: spent {money(stats['spent'], 4)} USD reached the cap {args.cap_usd}")
            stop.set()
            return
        if label == "run" and not args.continue_after_early_stop and item["step"] == 2 \
                and item["id"] not in {i["id"] for i in items[:EARLY_N]}:
            gate = early_gate(results_path, items, stop, args.gate_wait)  # waits until the first 8 are recorded
            if gate:
                with lock:
                    if not stop.is_set():
                        print(gate)
                    stop.set()
                    stats["paused"] = 5 if gate.startswith("WAIT-TIMEOUT") else 4
                return
            if stop.is_set():
                return
        prep = preps[(item['step'], item['fixture'])]
        append(sent_path, {"id": item["id"], "at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, lock)
        row = send_one(meter, item, prep)
        if args.tag:
            row["tag"] = args.tag
        append(results_path, row, lock)
        with lock:
            stats["sent"] += 1
            if row["cost_usd"]:
                stats["spent"] += Decimal(row["cost_usd"])
            api_fail = row["outcome"] == "no_reply" and ("APIStatusError_4" in row["class"]
                                                         or "Authentication" in row["class"]
                                                         or "PermissionDenied" in row["class"])
            stats["api_fail_streak"] = stats["api_fail_streak"] + 1 if api_fail else 0
            if stats["api_fail_streak"] >= 3:
                print("STOP: 3 requests in a row refused by the service (key, limit or proxy); see classes")
                stop.set()
        print(f"{row['id']} {row['fixture']} {row['lang']} {row['outcome']} {row['class']} "
              f"{row['seconds']}s in={row['tokens_in']} out={row['tokens_out']} usd={row['cost_usd']}",
              flush=True)

    pool = ThreadPoolExecutor(max_workers=4)  # at most 4 at once, as in the release
    try:
        list(pool.map(work, todo))
    except KeyboardInterrupt:
        print("Interrupted: finishing the requests already sent, then stopping.")
        stop.set()
    finally:
        pool.shutdown(wait=True)
    remaining = len(items) - len({r["id"] for r in read_jsonl(results_path)})
    print(f"This run sent {stats['sent']}; spent so far USD {money(stats['spent'], 4)}; "
          f"{remaining} of {len(items)} not yet done")
    if stats.get("paused"):
        return stats["paused"]
    return 3 if stop.is_set() else 0


def cmd_report(args):
    out = Path(args.out)
    rows = [r for r in read_jsonl(out / "requests.jsonl")]
    probes = read_jsonl(out / "probe.jsonl")
    text = build_report(rows, probes, args)
    sent = {r["id"] for r in read_jsonl(Path(args.state) / "sent-run.jsonl")}
    lost = sorted(sent - {r["id"] for r in rows})
    if lost:
        text += ("\n## Sent but no result recorded (run interrupted; not resent unless asked)\n\n"
                 + ", ".join(lost) + "\n")
    (out / "report.md").write_text(scrub(text))
    print(f"wrote {out / 'report.md'} from {len(rows)} request rows")


def release_caps():
    """The release's REPLY_CAPS, read from the copy's apps/planner/client.py source
    (the report command runs without Django, so the module is not imported)."""
    tree = ast.parse((COPY / "apps" / "planner" / "client.py").read_text())
    consts = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "REPLY_CAPS":
                return {ast.literal_eval(k): consts.get(v.id) for k, v in zip(node.value.keys, node.value.values)}
            if isinstance(node.value, ast.Constant):
                consts[name] = node.value.value
    raise RuntimeError("REPLY_CAPS not found in the release's client.py")


def pct(sorted_values, p):
    if not sorted_values:
        return None
    k = max(0, min(len(sorted_values) - 1, int(round(p * (len(sorted_values) - 1)))))
    return sorted_values[k]


def watch_points(rows, plan):
    """AC5: the three T-064 watch points and the slot-name wall, as counts over the replies that arrived
    (derived numbers and names only, from the `observed` field of requests.jsonl)."""
    L = ["## T-064 watch points (counts over the replies that arrived; names and numbers only, no reply text)", ""]
    byid = {r["id"]: r for r in rows}
    for step in (2, 1):
        got = [byid[p["id"]] for p in plan if p["step"] == step and p["id"] in byid]
        seen = [r for r in got if r.get("observed")]
        L += [f"### Step {step}: {len(seen)} replies arrived of {len(got)} recorded", ""]
        if not seen:
            L += ["Nothing to count.", ""]
            continue
        obs = [r["observed"] for r in seen]
        cnt = lambda f: sum(1 for o in obs if f(o))  # noqa: E731
        slotcount = {}
        for o in obs:
            for name, n in o["slots"].items():
                slotcount[name] = slotcount.get(name, 0) + n
        used_in = {}
        for o in obs:
            for sec in (o["budget_sections"] or []):
                used_in[sec] = used_in.get(sec, 0) + 1
        distinct = {}
        for o in obs:
            distinct[o["slots_distinct"]] = distinct.get(o["slots_distinct"], 0) + 1
        nums = [r for r in seen if r["outcome"] == "refused_by_check"
                and ("number" in (r.get("sub_reason") or "") or r["class"].endswith(":number"))]
        L += [f"- Layout: section set equals the layout the chosen bird types need in {cnt(lambda o: o['section_set_equals_layout'])} of {len(obs)}; "
              f"same order in {cnt(lambda o: o['section_order_equals_layout'])}; text before the first marker in "
              f"{cnt(lambda o: o['text_lines_before_first_marker'] > 0)}; extra section names in {cnt(lambda o: bool(o['sections_extra']))}; "
              f"missing sections in {cnt(lambda o: bool(o['sections_missing']))}; repeated markers in {cnt(lambda o: o['sections_repeated'] > 0)}.",
              f"- Slot names used (total uses): {', '.join(f'{k} {v}' for k, v in sorted(slotcount.items())) or 'none'}. "
              f"Replies using a name outside the five: {cnt(lambda o: bool(o['slots_outside_five']))} "
              f"(`asked_total`: {cnt(lambda o: 'asked_total' in o['slots'])}, `birds_total`: {cnt(lambda o: 'birds_total' in o['slots'])}).",
              f"- Distinct slots per reply (distinct slots: replies): {', '.join(f'{k}: {v}' for k, v in sorted(distinct.items()))}.",
              ]
        if step == 2:
            roadway = cnt(lambda o: bool(o["roadmap_extra"]))
            roadmiss = cnt(lambda o: bool(o["roadmap_missing"]))
            allthree = cnt(lambda o: o["roadmap_written"] == 3 and o["roadmap_wanted"] < 3)
            budget_n = cnt(lambda o: (o["budget_uses"] or 0) > 0)
            L += ["", "**Watch point 1: `{budget}` in step 2.** "
                  f"Replies using `{{budget}}`: {budget_n} of {len(obs)}; by section: "
                  f"{', '.join(f'{k} {v}' for k, v in sorted(used_in.items())) or 'none'}. "
                  f"Replies refused for a number outside a slot (the check's reason `number`; the kit cannot tell whether it was a money figure): {len(nums)}. "
                  f"Verdict: {'observed' if budget_n or nums else 'not observed'}.",
                  "", "**Watch point 2: roadmap names.** "
                  f"Replies with a roadmap section for a type the request did not choose: {roadway}; leaving out a chosen one: {roadmiss}; "
                  f"all three written when fewer were chosen: {allthree}. "
                  f"Verdict: {'observed' if roadway or roadmiss or allthree else 'not observed'}.",
                  "", "**Watch point 3: \"exactly one of\" the five slots.** "
                  f"Replies with a slot name outside the five: {cnt(lambda o: bool(o['slots_outside_five']))}; "
                  f"replies with `unlisted_slot` as the check's reason: {sum(1 for r in seen if r['class'].endswith(':unlisted_slot'))}. "
                  "The kit cannot tell whether a slot stands where no number belongs (it reads names, not meaning); "
                  "that part is not observable here. "
                  f"Verdict (names): {'observed' if cnt(lambda o: bool(o['slots_outside_five'])) else 'not observed'}.",
                  "", "**Slot-name wall (`asked`/`birds` against `asked_total`/`birds_total`).** "
                  f"Replies written with `asked_total` or `birds_total`: {cnt(lambda o: 'asked_total' in o['slots'] or 'birds_total' in o['slots'])}. "
                  f"Verdict: {'hit' if cnt(lambda o: 'asked_total' in o['slots'] or 'birds_total' in o['slots']) else 'not hit'}."]
        L += [""]
    return L


def build_report(rows, probes, args):
    plan = make_plan()
    caps = release_caps()
    L = ["# TASK-035 re-test 2 (T-065) / SPIKE-011 report: real Claude step 2 and step 1 time and cost, with the T-064 layout instructions", ""]
    if not rows:
        L += ["**Status: no run yet.** This file is a skeleton; `run_spike.py report` fills it from",
              "`requests.jsonl`. Nothing below is a result.", ""]
    L += ["## How time and cost were measured", "",
          f"- Model: `{MODEL}` (Claude Sonnet 5.5, komy's choice). The release's own request builder, instructions, slot list and",
          "  check were used unchanged (kenya-poultry main b991c23, the T-064 layout fix); the real path was switched on in memory",
          "  only by the run script (no repository change). Library retries off, 90-second budget, at most 4 at once (the release's own rules).",
          "- Time: from the moment the release's `ask` was called to the moment it returned or failed (send to settled reply), per request.",
          "- Word-pieces: read and written, from the reply's own usage. A late reply after a missed budget is read for its usage too.",
          f"- Cost: read x USD {PRICE_IN} per million + written x USD {PRICE_OUT} per million (design prices, SRC-038). KES shown at {KES_RATE} per USD (the design's rate; komy's own replaces it).",
          "- Step 1 within-limit means 60 seconds; step 2 means 90 seconds. `cut_short` means the reply stopped at the release's `max_tokens`.",
          f"- Reply caps used: the release's `REPLY_CAPS` read from its `apps/planner/client.py` at report time: step 1 {caps['step1']}, step 2 {caps['step2']} word-pieces written. "
          "Each request's `max_tokens` is recorded from the request the release built (`requests.jsonl`), not assumed.",
          "- The release's `ask` never retries (its own docstring); this script adds no retry, so ADR-006's optional one retry for a short failure is not exercised.",
          "- Per-request data: `requests.jsonl` (numbers, classes, marker and slot names only; no key, no text of any reply).",
          "- Sub-reason: for a reply the check refused for its layout, the check's own words (`text before the first marker`, `section name`, `sections`, `empty section`, `not text`, `slot name`, `braces`, `slot not supplied`); for a content refusal, the listed reasons.", ""]
    byid = {r["id"]: r for r in rows}
    for step, title, limit, estimate in ((2, "Step 2 (AC1)", 90, Decimal("0.07")), (1, "Step 1 (AC2)", 60, Decimal("0.037"))):
        planned = [p for p in plan if p["step"] == step]
        got = [byid[p["id"]] for p in planned if p["id"] in byid]
        L += [f"## {title}", ""]
        if not got:
            L += ["No requests yet.", ""]
            continue
        shown = [r for r in got if r["outcome"] == "shown"]
        refused = [r for r in got if r["outcome"] == "refused_by_check"]
        noreply = [r for r in got if r["outcome"] == "no_reply"]
        inlim = [r for r in got if r["within_limit"]]
        shown_in = [r for r in shown if r["within_limit"]]
        times = sorted(r["seconds"] for r in got if r["outcome"] != "no_reply")
        costs = [Decimal(r["cost_usd"]) for r in got if r["cost_usd"]]
        L += [f"- Planned {len(planned)}, recorded {len(got)}; accounted for: finished (shown) {len(shown)}, "
              f"refused by the check {len(refused)}, no reply {len(noreply)}; sum {len(shown) + len(refused) + len(noreply)}.",
              f"- Reply settled within {limit} seconds (any outcome, a reply arrived): {len(inlim)} of {len(got)}.",
              f"- Finished within {limit} seconds (reply arrived in time and passed the check): {len(shown_in)} of {len(got)}.",
              ]
        sent_caps = sorted({r.get("max_tokens") for r in got}, key=lambda v: (v is None, v))
        cap_line = (f"- `max_tokens` the release sent: {', '.join(str(c) for c in sent_caps)} "
                    f"(release's cap for this step: {caps['step2' if step == 2 else 'step1']}); "
                    f"replies cut short at it: {sum(1 for r in got if r['cut_short'])} of {len(got)}.")
        if step == 2:
            full = len(got) == N_STEP2
            L += [f"- **At least 95 of 100 finished within 90 seconds? "
                  f"{'YES' if full and len(shown_in) >= 95 else 'NO' if full else 'NOT ANSWERED (run incomplete: ' + str(len(got)) + ' of 100)'}**"
                  f" (by the strict reading, shown and in time; by the loose reading, a reply in time: "
                  f"{'YES' if full and len(inlim) >= 95 else 'NO' if full else 'not answered'}).",
                  cap_line]
        else:
            L += [f"- Share within 60 seconds: {len(shown_in)} of {len(got)} finished"
                  f" ({money(Decimal(len(shown_in)) * 100 / len(got), 1)} percent); "
                  f"{len(inlim)} of {len(got)} with any reply in time.",
                  cap_line]
        if times:
            L += [f"- Time of requests that got a reply (seconds): fastest {times[0]}, median {pct(times, .5)}, "
                  f"95th percentile {pct(times, .95)}, slowest {times[-1]}."]
        if costs:
            top = max(costs)
            L += [f"- Highest cost of one request: USD {money(top)} (KES {money(top * KES_RATE, 2)}) "
                  f"beside the design's estimated most-cost USD {estimate}. Typical (mean): USD {money(sum(costs) / len(costs))}; "
                  f"total USD {money(sum(costs), 4)}."]
        classes = {}
        for r in got:
            if r["outcome"] != "shown":
                classes[(r["outcome"], r["class"])] = classes.get((r["outcome"], r["class"]), 0) + 1
        if classes:
            L += ["- Not finished, by outcome and class: " + "; ".join(f"{o} / {c}: {n}" for (o, c), n in sorted(classes.items())) + "."]
        reasons = {}
        for r in got:
            key = (r["outcome"], r["class"], r.get("sub_reason") or "-")
            reasons[key] = reasons.get(key, 0) + 1
        if reasons:
            L += ["- Count per outcome, class and sub-reason (all replies): "
                  + "; ".join(f"{o} / {c} / {sr}: {n}" for (o, c, sr), n in sorted(reasons.items())) + "."]
        L += ["", "| fixture | lang | n | shown | refused | no reply | median s | slowest s | highest USD |", "|---|---|---|---|---|---|---|---|---|"]
        keys = sorted({(r["fixture"], r["lang"]) for r in got})
        for fx, lg in keys:
            g = [r for r in got if r["fixture"] == fx and r["lang"] == lg]
            t = sorted(r["seconds"] for r in g if r["outcome"] != "no_reply")
            c = [Decimal(r["cost_usd"]) for r in g if r["cost_usd"]]
            L += [f"| {fx} | {lg} | {len(g)} | {sum(r['outcome'] == 'shown' for r in g)} | "
                  f"{sum(r['outcome'] == 'refused_by_check' for r in g)} | {sum(r['outcome'] == 'no_reply' for r in g)} | "
                  f"{pct(t, .5) if t else '-'} | {t[-1] if t else '-'} | {money(max(c)) if c else '-'} |"]
        L += [""]
    L += watch_points(rows, plan)
    total = sum((Decimal(r["cost_usd"]) for r in rows if r["cost_usd"]), Decimal(0))
    L += ["## Spend", "", f"- Total of the recorded requests: USD {money(total, 4)} (KES {money(total * KES_RATE, 0)}); "
          f"probe requests (not counted above): {len(probes)}.", ""]
    L += ["## Not part of this file", "",
          "The 95-of-100 answer and the other findings are the tester's and lead's to record; komy's key creation, deletion and",
          "the string search result are in `key-record.md`. This task changes no money setting.", ""]
    return "\n".join(L)


def cmd_scan(args):
    bad = 0
    secret = os.environ.get(KEY_ENV, "")
    roots = [Path(p) for p in args.paths]
    for root in roots:
        files = [root] if root.is_file() else [p for p in root.rglob("*") if p.is_file()]
        for path in files:
            if "venv" in path.parts or "copy" in path.parts or path.suffix == ".pyc":
                continue
            try:
                text = path.read_text(errors="ignore")
            except OSError:
                continue
            if path.name == "run_spike.py":
                continue  # holds the search pattern itself
            if KEY_FORM.search(text):
                print(f"KEY-FORM STRING FOUND in {path}")
                bad += 1
            elif secret and secret in text:
                print(f"THE VALUE OF {KEY_ENV} FOUND in {path}")
                bad += 1
    print(f"scan finished: {bad} file(s) with a key-form string")
    return 1 if bad else 0


SETUP = {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["probe", "run", "report", "scan", "selftest"])
    ap.add_argument("paths", nargs="*", help="scan: files or folders")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--state", default=str(DEFAULT_STATE))
    ap.add_argument("--max-requests", type=int, default=0, help="send at most this many new requests")
    ap.add_argument("--budget-seconds", type=float, default=0,
                    help="start no new request after this many seconds (so a foreground call ends in time)")
    ap.add_argument("--cap-usd", type=float, default=13.0, help="stop sending when the recorded spend reaches this")
    ap.add_argument("--retry-interrupted", action="store_true")
    ap.add_argument("--tag", default="")
    ap.add_argument("--offline", action="store_true", help="fake library call, no network (also what selftest uses)")
    ap.add_argument("--fake-slow", type=float, default=0)
    ap.add_argument("--fake-delay", type=float, default=0.05)
    ap.add_argument("--call-log", default="")
    ap.add_argument("--fake-mode", default="standin", choices=["standin", "step2-bad", "step2-mixed", "step2-sub2", "step2-slow3"],
                    help="offline only: step2-bad = every step 2 reply refused for one reason; step2-mixed = two classes; "
                         "step2-sub2 = one class (layout:layout), two sub-reasons; step2-slow3 = the 3rd call is slow")
    ap.add_argument("--gate-wait", type=float, default=150.0, help="seconds a step 2 request after the 8th waits for the first 8 (exit 5 if they are not recorded)")
    ap.add_argument("--continue-after-early-stop", action="store_true",
                    help=f"the lead sets this only after komy says to keep running past the early stop ({EARLY_N} step 2 replies)")
    ap.add_argument("--test-budget", type=float, default=0, help="offline only: shorten the 90-second budget")
    args = ap.parse_args()
    if args.command != "scan":
        for parent in (Path(args.state).resolve(), *Path(args.state).resolve().parents):
            if (parent / ".git").exists():  # run state must be outside every repository
                print(f"STOP: --state {args.state} is inside a repository ({parent}); run state must be outside every repository")
                return 2
        for old in OLD_DIRS:  # the old runs' evidence and state are never written by this kit
            for path in (args.out, args.state):
                resolved = str(Path(path).resolve()).rstrip("/") + "/"
                if resolved.startswith(old):
                    print(f"STOP: {path} is an old run's folder ({old}); this kit writes only to its own new folders")
                    return 2
    if args.command == "report":
        return cmd_report(args)
    if args.command == "scan":
        return cmd_scan(args)
    offline = args.offline or args.command == "selftest"
    cfg = {"delay": args.fake_delay, "slow": args.fake_slow, "call_log": args.call_log or None,
           "mode": args.fake_mode}

    SETUP["meter"] = setup(offline, cfg)
    if offline and args.test_budget:
        from django.conf import settings
        settings.PLANNER_BUDGET_SECONDS = args.test_budget
    plan = make_plan()
    if args.command == "probe":
        probe = [p for p in plan if p["id"] == "s1-001"]  # layers-only, English: the cheapest kind
        probe = [{**probe[0], "id": f"probe-{int(time.time())}"}]
        return cmd_run(args, probe, "probe.jsonl", "probe")
    if args.command == "selftest":
        args.tag = args.tag or "selftest"
    return cmd_run(args, plan, "requests.jsonl", "run")


if __name__ == "__main__":
    sys.exit(main())
