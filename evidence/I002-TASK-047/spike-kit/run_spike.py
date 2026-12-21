#!/usr/bin/env python3
"""SPIKE-012 run script (T-076 / TASK-047). Lives outside every repository. Standard library only.

Sends only the ADR-022 (2) fields to the OpenAI images endpoint, one picture at a time. It holds no
key: it sends the dummy Authorization from spike_settings and the session proxy adds the real key.
It never reads an environment variable for a key. Everything written or printed is scrubbed of
key-form strings.

Commands:
  probe   one real picture (layers-only, English, subject 1) at the first rung      (needs --live)
  run     --round N | --ladder: the 10 criteria pictures per round                  (needs --live)
  supp    --round N: the 12 supplementary pictures (subjects 2, 3) at round N's setting (needs --live)
  export  copy results/requests (and a chosen round's pictures) to the evidence folder
  review  write review.html for a round;  report  write report.md tables;  docs  write guide files
  scan    key-form search over folders (and picture bytes)
Add --fake DIR for the offline proof: a fake transport, no socket, state kept under DIR.
"""
import argparse, base64, hashlib, json, os, re, socket, sys, time, zlib, struct, html, shutil
import urllib.request, urllib.error
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import spike_settings as S
from fixtures import FIXTURES, AC_FIXTURES, LANGS, LABELS, TYPES
import instructions as I

KEY_FORM = re.compile(r"sk-proj-[A-Za-z0-9_\-]{10,}|sk-[A-Za-z0-9_\-]{10,}")
KEY_FORM_B = re.compile(rb"sk-proj-[A-Za-z0-9_\-]{10,}|sk-[A-Za-z0-9_\-]{10,}")
EVIDENCE = Path("/home/user/claude30/evidence/I002-TASK-047")
STATE = HERE / "state"
ALLOWED_FIELDS = {"model", "prompt", "n", "size", "quality", "complexity", S.FIELD_FORMAT, S.FIELD_COMPRESSION}


def scrub(text):
    return KEY_FORM.sub("[REDACTED:credentials]", text)


class Redacting:
    def __init__(self, stream): self.stream = stream
    def write(self, t): return self.stream.write(scrub(t))
    def flush(self): self.stream.flush()
    def __getattr__(self, n): return getattr(self.stream, n)


def say(*a):
    print(scrub(" ".join(str(x) for x in a)), flush=True)


# ---------------------------------------------------------------- request builder
def build_body(plan, lang, fmt, comp, subject=1, only_type=None, model=None):
    """plan = the fixture's allowed fields only; the 'other' answers are never passed in.
    Never a `user` or `safety_identifier` field."""
    body = {"model": model or S.MODEL_ID,
            "prompt": I.build_prompt(plan, lang, subject, only_type),
            "n": 1, "size": S.SIZE, "quality": S.QUALITY, "complexity": S.COMPLEXITY, S.FIELD_FORMAT: fmt}
    if fmt in ("jpeg", "webp"):
        body[S.FIELD_COMPRESSION] = comp
    return body


def canon(body):
    return json.dumps(body, sort_keys=False, ensure_ascii=False, separators=(",", ":"))


def items_main():
    return [{"fixture": f, "lang": l, "subject": 1, "type": None, "model": "flare"} for f in AC_FIXTURES for l in LANGS]


def items_supp():
    return [{"fixture": "mix", "lang": l, "subject": s, "type": t, "model": "flare"}
            for s in (2, 3) for t in TYPES for l in LANGS]


def item_sunburst():
    # Q16: same fixture and request as the first one (layers-only, English, subject 1), model differs only.
    return {"fixture": "layers-only", "lang": "en", "subject": 1, "type": None, "model": "sunburst"}


def item_key(rnd, it):
    return (f"{rnd}:{it['fixture']}:{it['lang']}:s{it['subject']}" + (f":{it['type']}" if it["type"] else "")
            + (":sunburst" if it["model"] == "sunburst" else ""))


# ---------------------------------------------------------------- transports
class RealTransport:
    """Standard-library HTTPS through the session proxy (urllib honours HTTPS_PROXY / SSL_CERT_FILE)."""
    def send(self, url, headers, body_text, timeout):
        req = urllib.request.Request(url, data=body_text.encode(), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), e.read()
        except (TimeoutError, socket.timeout):
            return None, {}, b""
        except urllib.error.URLError as e:
            if isinstance(getattr(e, "reason", None), (TimeoutError, socket.timeout)):
                return None, {}, b""
            raise


def tiny_png(pad):
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    raw = b"\x00\xff\x00\x00"
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"tEXt", b"pad\x00" + b"x" * pad) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


class FakeTransport:
    """Offline proof only: returns a made-up image and usage; logs each call; opens no socket.
    Env FAKE_* are test knobs: FAKE_DELAY seconds, FAKE_SIZES 'comp:bytes,...' base size by
    compression, FAKE_FAIL 'N:status' to fail call N."""
    def __init__(self, d):
        self.dir = Path(d); self.dir.mkdir(parents=True, exist_ok=True)
        self.log = self.dir / "calls.log"; self.n = 0
    def send(self, url, headers, body_text, timeout):
        body = json.loads(body_text)
        self.n += 1
        with open(self.log, "a") as f:
            f.write(json.dumps({"auth": headers.get("Authorization"), "url": url,
                                "prompt_sha": hashlib.sha256(body["prompt"].encode()).hexdigest(),
                                "fmt": body.get(S.FIELD_FORMAT), "comp": body.get(S.FIELD_COMPRESSION)}) + "\n")
            f.flush(); os.fsync(f.fileno())
        time.sleep(float(os.environ.get("FAKE_DELAY", "0")))
        fail = os.environ.get("FAKE_FAIL", "")
        if fail and int(fail.split(":")[0]) == self.n:
            return int(fail.split(":")[1]), {}, json.dumps({"error": {"code": "server_error"}}).encode()
        comp = body.get(S.FIELD_COMPRESSION, 100)
        sizes = dict(p.split(":") for p in os.environ.get("FAKE_SIZES", "").split(",") if p)
        base = int(sizes.get(f"{body.get(S.FIELD_FORMAT)}{comp}", 100000))
        jitter = int(hashlib.sha256(body["prompt"].encode()).hexdigest()[:4], 16) % 20000
        png = tiny_png(base + jitter)
        reply = {"data": [{"b64_json": base64.b64encode(png).decode()}], "model": body["model"] + "-FAKE-snapshot",
                 "usage": {"input_tokens": 300, "output_tokens": 1650, "total_tokens": 1950,
                           "input_tokens_details": {"text_tokens": 300, "image_tokens": 0}}}
        if os.environ.get("FAKE_NOUSAGE") == str(self.n): reply.pop("usage")
        return 200, {}, json.dumps(reply).encode()


# ---------------------------------------------------------------- state and spend
class State:
    def __init__(self, d):
        self.dir = Path(d); (self.dir / "pictures").mkdir(parents=True, exist_ok=True)
        self.sent = self.dir / "sent.jsonl"; self.results = self.dir / "results.jsonl"
        self.meta = self.dir / "meta.json"

    def rows(self, p):
        if not p.exists(): return []
        return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]

    def append(self, p, row):
        with open(p, "a") as f:
            f.write(scrub(json.dumps(row, ensure_ascii=False)) + "\n"); f.flush(); os.fsync(f.fileno())

    def get_meta(self):
        m = json.loads(self.meta.read_text()) if self.meta.exists() else {}
        m.setdefault("resends", 0); return m

    def set_meta(self, m): self.meta.write_text(json.dumps(m))

    def spent(self):
        total = Decimal(0)
        for r in self.rows(self.results):
            total += Decimal(r.get("spend_counted", "0"))
        return total

    def highest_cost(self):
        """Highest cost by usage seen on any flare picture so far (sunburst apart), or None."""
        costs = [Decimal(r["cost_usd"]) for r in self.rows(self.results)
                 if r.get("model_requested") == S.MODEL_ID and r.get("cost_usd") not in (None, "not given")]
        return max(costs) if costs else None

    def estimate(self):
        h = self.highest_cost()
        return h if h is not None else S.NO_USAGE_FALLBACK

    def sunburst_done(self):
        return any(r["key"].endswith(":sunburst") and r["outcome"] in ("ok", "no_answer", "interrupted_no_answer")
                   for r in self.rows(self.results))

    def done(self, key):
        return any(r["key"] == key for r in self.rows(self.results))


def cost_of(usage):
    """Cost by `usage` at the Standard prices; None if the reply has no usable usage."""
    if not usage or usage.get("output_tokens") is None: return None
    det = usage.get("input_tokens_details") or {}
    if det.get("text_tokens") is not None:
        t_in, i_in = det["text_tokens"], det.get("image_tokens", 0) or 0
    else:  # no breakdown: the whole input is priced as text (a generation request sends text only)
        t_in, i_in = usage.get("input_tokens") or 0, 0
    return (Decimal(t_in) * S.PRICE_TEXT_IN + Decimal(i_in) * S.PRICE_IMAGE_IN
            + Decimal(usage["output_tokens"]) * S.PRICE_IMAGE_OUT) / Decimal(1_000_000)


def classify(status, headers, raw):
    """ok | short | lasting | content | noanswer | rejected (S9: a field or model id the endpoint rejects)."""
    if status is None: return "noanswer"
    if status == 200: return "ok"
    code = ""
    try: code = (json.loads(raw).get("error") or {}).get("code") or ""
    except Exception: pass
    if code in ("moderation_blocked", "content_policy_violation"): return "content"
    if code in ("insufficient_quota", "billing_hard_limit_reached", "billing_not_active"): return "lasting"
    if status == 429: return "short" if any(k.lower() == "retry-after" for k in headers) else "lasting"
    if status in (500, 502, 503, 504): return "short"
    if status in (400, 404, 422): return "rejected"
    return "lasting"


def ext(fmt): return "jpg" if fmt == "jpeg" else fmt


def one(st, tr, rnd, it, fmt, comp, cap, reserve=Decimal(0)):
    """Send one picture with the resume rule. Returns the result row, "CAP", or None if already done.
    `reserve` is kept free under the cap (the sunburst picture's share) for flare pictures."""
    key = item_key(rnd, it); sun = it["model"] == "sunburst"
    model = S.SUNBURST_MODEL_ID if sun else S.MODEL_ID
    base = {"key": key, "round": rnd, **{k: it[k] for k in ("fixture", "lang", "subject", "type")},
            "model_requested": model, "complexity": S.COMPLEXITY, "fmt": fmt, "comp": comp}
    if st.done(key): return None
    if any(r["key"] == key for r in st.rows(st.sent)):
        # Sent marker but no result: the request may have been billed. Never resend by mistake.
        row = {**base, "outcome": "interrupted_no_answer", "bytes": None, "seconds": None, "usage": None,
               "model_returned": None, "billed": "unknown (check usage page)", "cost_usd": "not given",
               "spend_counted": str(st.estimate())}
        st.append(st.results, row); say("interrupted earlier, not resent:", key); return row
    plan = FIXTURES[it["fixture"]]["plan"]
    body = build_body(plan, it["lang"], fmt, comp, it["subject"], it["type"], model)
    assert set(body) <= ALLOWED_FIELDS and "user" not in body and "safety_identifier" not in body, "extra field"
    text = canon(body)
    headers = {"Content-Type": "application/json", "Authorization": S.DUMMY_AUTHORIZATION}
    meta = st.get_meta(); attempts = 0
    while True:
        need = reserve if sun else st.estimate()   # the sunburst picture uses what was reserved for it
        limit = cap if sun else cap - (reserve if not st.sunburst_done() else 0)
        if st.spent() + need > limit:
            say("CAP: next picture could pass USD", limit, f"(spent {st.spent()}) - stopping"); return "CAP"
        attempts += 1
        st.append(st.sent, {"key": key, "attempt": attempts, "ts": time.time(), "body": body,
                            "prompt_sha256": I.sha(body["prompt"])})
        t0 = time.perf_counter()
        status, hdr, raw = tr.send(S.ENDPOINT, headers, text, S.TIMEOUT_SECONDS)
        secs = time.perf_counter() - t0
        outcome = classify(status, hdr, raw)
        row = {**base, "status": status, "seconds": round(secs, 3), "bytes": None, "usage": None,
               "model_returned": None, "output_tokens": None, "cost_usd": "not given", "spend_counted": "0",
               "billed": "unknown (check usage page)", "outcome": outcome, "attempt": attempts}
        if outcome == "ok":
            reply = json.loads(raw)
            img = base64.b64decode(reply["data"][0]["b64_json"])
            secs = time.perf_counter() - t0; row["seconds"] = round(secs, 3)
            pdir = st.dir / "pictures" / f"round{rnd}"; pdir.mkdir(parents=True, exist_ok=True)
            name = key.split(":", 1)[1].replace(":", "-") + "." + ext(fmt)
            (pdir / name).write_bytes(img)
            usage = reply.get("usage"); c = cost_of(usage)
            row.update(bytes=len(img), file=name, usage=usage, model_returned=reply.get("model"),
                       output_tokens=(usage or {}).get("output_tokens"), billed="yes (picture made)",
                       cost_usd=str(c) if c is not None else "not given",
                       spend_counted=str(c if c is not None else st.estimate()),
                       usage_missing=c is None,
                       over_300000=len(img) > S.LIMIT_BYTES, over_307200=len(img) > S.LIMIT_BYTES_1024)
            if c is None: say("FINDING: picture usage missing for", key, "- counted", st.estimate())
            st.append(st.results, row); return row
        if outcome == "noanswer":
            row["outcome"] = "no_answer"; row["spend_counted"] = str(st.estimate())
            st.append(st.results, row); return row
        # failed or refused: billed only if the error reply itself carries token usage
        try:
            eu = json.loads(raw).get("usage")
        except Exception:
            eu = None
        if eu and (eu.get("output_tokens") or 0) > 0:
            c = cost_of(eu); row.update(usage=eu, billed="yes (usage in error reply)",
                                        cost_usd=str(c), spend_counted=str(c))
        else:
            row["billed"] = "no usage in the error reply (compare komy's usage page)"
        retry_ok = (outcome == "short") or (outcome == "content" and attempts == 1)
        if retry_ok and meta["resends"] < S.MAX_RESENDS:
            meta["resends"] += 1; st.set_meta(meta); row["outcome"] += "_resent"
            st.append(st.results, {**row, "key": key + f"#try{attempts}", "note": "resend follows"})
            continue
        st.append(st.results, row); return row


def lasting_stop(rows):
    return len(rows) >= 3 and all(r["outcome"] == "lasting" for r in rows[-3:])


def check_live(a):
    if a.fake:
        def _blocked(*x, **k): raise RuntimeError("socket blocked in fake mode")
        socket.socket.connect = _blocked; socket.create_connection = _blocked; socket.getaddrinfo = _blocked
        return FakeTransport(a.fake)
    if not a.live: sys.exit("refused: live requests need --live (lead only, after komy's spend confirmation)")
    if not S.CONFIRMED_FROM_DOCS and not a.accept_unconfirmed:
        sys.exit("refused: model id, fields and prices are not confirmed from published docs "
                 "(spike_settings.CONFIRMED_FROM_DOCS False); pass --accept-unconfirmed to go anyway")
    assert not KEY_FORM.search(S.DUMMY_AUTHORIZATION)
    return RealTransport()


def get_state(a): return State(a.fake if a.fake else a.state)


def run_round(st, tr, rnd, items, fmt, comp, cap, reserve=Decimal(0)):
    rows = []
    for it in items:
        r = one(st, tr, rnd, it, fmt, comp, cap, reserve)
        if r == "CAP": return rows, "cap"
        if r is None: continue
        rows.append(r); say(r["key"], r["outcome"], r.get("bytes"), r.get("output_tokens"), r.get("seconds"))
        if r["outcome"] == "rejected":
            say("S9: the endpoint rejected a field or model id; stopping for the lead"); return rows, "rejected"
        if lasting_stop(st.rows(st.results)): return rows, "lasting"
    return rows, "done"


def round_rows(st, rnd, subj1=True):
    """Flare rows of a round, one per key (resend tries and the sunburst row left out)."""
    seen = {}
    for r in st.rows(st.results):
        if (r["round"] == rnd and "#try" not in r["key"] and r["model_requested"] == S.MODEL_ID
                and (r["subject"] == 1) == subj1):
            seen[r["key"]] = r
    return list(seen.values())


def round_passes(st, rnd):
    rows = round_rows(st, rnd)
    return len(rows) == 10 and all(r["outcome"] == "ok" and r["bytes"] <= S.LIMIT_BYTES for r in rows)


def reserve_of(a, st):
    return Decimal(a.sunburst_reserve) if not st.sunburst_done() else Decimal(0)


def cmd_probe(a):
    tr = check_live(a); st = get_state(a); fmt, comp = S.RUNGS[0]
    r = one(st, tr, 0, items_main()[0], fmt, comp, Decimal(a.cap_usd), reserve_of(a, st))
    say("probe:", r if r in (None, "CAP") else {k: r.get(k) for k in ("outcome", "status", "bytes", "seconds",
        "output_tokens", "model_returned", "usage", "cost_usd", "billed")})


def cmd_run(a):
    tr = check_live(a); st = get_state(a); cap = Decimal(a.cap_usd)
    rungs = S.RUNGS[:a.max_rounds]
    rounds = range(1, len(rungs) + 1) if a.ladder else [a.round]
    for rnd in rounds:
        fmt, comp = rungs[rnd - 1]
        say(f"round {rnd}: {fmt} {comp}; spent so far USD {st.spent()}")
        rows, why = run_round(st, tr, rnd, items_main(), fmt, comp, cap, reserve_of(a, st))
        if why != "done": say("STOPPED:", why, f"spent USD {st.spent()}"); return
        if round_passes(st, rnd):
            say(f"CHOSEN: round {rnd} ({fmt} {comp}): all 10 at most {S.LIMIT_BYTES} bytes"); return
        say(f"round {rnd} not all within {S.LIMIT_BYTES} bytes")
    if a.ladder: say("S13: no rung within ADR-022 achieved it (or cap/rounds stopped the ladder); lead decides")


def cmd_supp(a):
    tr = check_live(a); st = get_state(a); fmt, comp = S.RUNGS[a.round - 1]
    rows, why = run_round(st, tr, a.round, items_supp(), fmt, comp, Decimal(a.cap_usd), reserve_of(a, st))
    made = {(r["subject"], r["type"], r["lang"]) for r in round_rows(st, a.round, False) if r["outcome"] == "ok"}
    unmade = [(x["subject"], x["type"], x["lang"]) for x in items_supp() if (x["subject"], x["type"], x["lang"]) not in made]
    say("supplementary:", why, f"spent USD {st.spent()}", "unmade:", unmade or "none")


def cmd_sunburst(a):
    tr = check_live(a); st = get_state(a); fmt, comp = S.RUNGS[a.round - 1]
    r = one(st, tr, a.round, item_sunburst(), fmt, comp, Decimal(a.cap_usd), Decimal(a.sunburst_reserve))
    say("sunburst:", r if r in (None, "CAP") else {k: r.get(k) for k in ("outcome", "bytes", "seconds",
        "output_tokens", "model_returned", "cost_usd")}, f"spent USD {st.spent()}")


def md_table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def cmd_export(a):
    st = get_state(a); out = Path(a.out); (out / "pictures").mkdir(parents=True, exist_ok=True)
    with open(out / "requests.jsonl", "w") as f:
        for r in st.rows(st.sent):
            f.write(scrub(json.dumps(r, ensure_ascii=False)) + "\n")
    with open(out / "results.jsonl", "w") as f:
        for r in st.rows(st.results):
            f.write(scrub(json.dumps(r, ensure_ascii=False)) + "\n")
    if a.round:
        for p in (st.dir / "pictures" / f"round{a.round}").glob("*"):
            shutil.copy(p, out / "pictures" / f"round{a.round}-{p.name}")
    say("exported to", out)


def pic_cell(r, rnd, extra=""):
    labels = LABELS[r["lang"]]; plan = FIXTURES[r["fixture"]]["plan"]
    types = [r["type"]] if r["type"] else list(plan["types"])
    exp = [labels["house_" + t] for t in types] + [labels[t] for t in types] + [labels["feeders"], labels["drinkers"]]
    return (f"<figure><img src='pictures/round{rnd}-{html.escape(r['file'])}' style='max-width:100%'>"
            f"<figcaption><b>{html.escape(r['fixture'])}</b> subject {r['subject']} {html.escape(r['type'] or '')} "
            f"({r['lang']}){extra}; labels sent (main part names): {html.escape(', '.join(exp))}; {r['bytes']} bytes "
            f"({r['bytes']/1000:.1f} KB); {r['seconds']} s; image output tokens {r.get('output_tokens')}; "
            f"cost USD {r['cost_usd']}; model returned {html.escape(str(r.get('model_returned')))}</figcaption></figure>")


def cmd_review(a):
    st = get_state(a); out = Path(a.out); rnd = a.round
    ok = [r for r in st.rows(st.results) if r["round"] == rnd and r["outcome"] == "ok" and "#try" not in r["key"]]
    def cells(sel): return "\n".join(pic_cell(r, rnd) for r in sel) or "<p>none</p>"
    flare = [r for r in ok if r["model_requested"] == S.MODEL_ID]
    main = [r for r in flare if r["subject"] == 1]
    sun = [r for r in ok if r["model_requested"] == S.SUNBURST_MODEL_ID]
    page = ["<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width'>",
            "<title>SPIKE-012 pictures (made-up farms)</title><body style='font-family:sans-serif;max-width:900px;margin:auto'>",
            f"<h1>SPIKE-012: chosen round {rnd}</h1><p>Made-up farms only. Swahili labels are DRAFT names, not approved.</p>",
            "<h2>English (the 5 criteria pictures)</h2>", cells([r for r in main if r["lang"] == "en"]),
            "<h2>Swahili (the 5 criteria pictures)</h2>", cells([r for r in main if r["lang"] == "sw"]),
            "<h2>Supplementary, subjects 2 and 3 (reported apart)</h2>", cells([r for r in flare if r["subject"] != 1]),
            "<h2>gpt-image-2.6-sunburst comparison picture: information only, in no flare measure</h2>", cells(sun)]
    (out / "review.html").write_text(scrub("\n".join(page)))
    say("wrote", out / "review.html")


def cmd_report(a):
    st = get_state(a); rnd = a.round
    rows = [r for r in st.rows(st.results) if "#try" not in r["key"]]
    flare = [r for r in rows if r["model_requested"] == S.MODEL_ID]
    def line(r):
        return (r["round"], r["fixture"], r["lang"], f"s{r['subject']}" + (f" {r['type']}" if r["type"] else ""),
                f"{r['fmt']} {r.get('comp')}", r["outcome"], r["bytes"], f"{r['bytes']/1000:.1f}" if r["bytes"] else "",
                r["seconds"], r.get("output_tokens"), r["cost_usd"], r.get("model_returned"), r.get("billed"))
    head = ["round", "fixture", "lang", "subject", "setting", "outcome", "bytes", "KB(x1000)", "seconds",
            "image output tokens", "cost USD", "model returned", "billed"]
    per_round = []
    for n in sorted({r["round"] for r in flare if r["round"] > 0 and r["subject"] == 1}):
        rr = round_rows(st, n)
        sizes = [r["bytes"] for r in rr if r["bytes"]]
        per_round.append((n, f"{rr[0]['fmt']} {rr[0].get('comp')}" if rr else "", len(rr),
                          max(sizes) if sizes else "", sum(1 for x in sizes if x > S.LIMIT_BYTES),
                          sum(1 for x in sizes if x > S.LIMIT_BYTES_1024)))
    costs = [Decimal(r["cost_usd"]) for r in flare if r["cost_usd"] != "not given"]
    toks = [r["output_tokens"] for r in flare if r.get("output_tokens")]
    hi = max(costs) if costs else None
    hold = (hi * Decimal("1.10")) if hi is not None else None
    kes = None
    if hold is not None and a.kes_rate:
        import math; kes = math.ceil(hold * Decimal(a.kes_rate))
    missing = [r["key"] for r in rows if r.get("usage_missing")]
    over = [r["key"] for r in flare if (r.get("output_tokens") or 0) > S.TOKEN_LINE]
    sun = [r for r in rows if r["model_requested"] == S.SUNBURST_MODEL_ID]
    first_model = next((r["model_returned"] for r in flare if r.get("model_returned")), None)
    txt = ["# SPIKE-012 report (TASK-047) - DRAFT tables from results.jsonl; the lead completes the judged sections", "",
           f"Prices: {S.PRICE_SOURCE}. Model requested: `{S.MODEL_ID}`, `complexity` {S.COMPLEXITY}, no `safety_identifier`, no `user`.",
           f"Total counted spend: USD {st.spent()} (stop at USD {S.CAP_USD}; sunburst picture included). Resends used: {st.get_meta()['resends']} of {S.MAX_RESENDS}.",
           f"Returned `model` of the first flare picture (measured version): {first_model}", "",
           "## Each round's sizes (flare, criteria pictures; round 0 is the probe)",
           md_table(["round", "setting", "pictures", "largest bytes", "over 300,000", "over 307,200"], per_round), "",
           f"Limit used: 300,000 bytes (stricter); 307,200 shown too.", "",
           "## Every recorded picture (flare and sunburst; sunburst rows marked in the model column of results.jsonl)",
           md_table(head, [line(r) for r in rows]), "",
           "## Cost and tokens (all recorded flare pictures, sunburst apart)",
           f"Pictures with cost by usage: {len(costs)}; highest cost USD {hi}; most image output tokens {max(toks) if toks else None} "
           f"(line: about {S.TOKEN_LINE}); pictures over the line (K9 sponsor decision, DEC-041): {over or 'none'}.",
           f"Pictures with usage missing (finding, counted at highest cost seen or USD {S.NO_USAGE_FALLBACK}): {missing or 'none'}.", "",
           "## Proposed picture hold (K9)",
           f"Highest flare cost plus 10 per cent: USD {hold}" + (f"; at komy's rate {a.kes_rate} KES per USD, rounded up to the next shilling: KES {kes}"
                                                               if kes is not None else "; KES figure pending komy's rate (--kes-rate)"),
           "Per-plan limit: KES 20 unless 3 holds do not fit; komy decides.", "",
           "## Failed or refused requests: billed?",
           md_table(["key", "outcome", "status", "billed"], [(r["key"], r["outcome"], r.get("status"), r.get("billed"))
                    for r in st.rows(st.results) if r["outcome"] not in ("ok",)]), "",
           "## Sunburst comparison picture (apart, information only, in no flare measure)",
           md_table(head, [line(r) for r in sun]) if sun else "not made", "",
           "## Judged set", f"Chosen round {rnd}: the 10 criteria pictures; supplementary and sunburst marked the same way, reported apart.", "",
           "## Chosen format and compression (or S13 or the USD 2.60 stop)", "",
           "## Supplementary subjects not made (if the stop came first)", "",
           "## Tester (marker) marks: number / size / regular row, per picture, share per language and overall", "",
           "## Swahili spelling (komy, K4) and the Q-167 result", "", "## komy's K3 and K9 answers", ""]
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "report.md").write_text(scrub("\n".join(txt))); say("wrote report.md")


def cmd_docs(a):
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    blocks = I.fixed_blocks()
    L = ["# Fixed instruction texts (SPIKE-012), exactly as sent", "",
         "For TASK-050: its fixed instructions must equal these byte for byte. Any change reruns SPIKE-012.", "",
         "The prompt is: subject head, rule.frame, rule.numbers, rule.labels, rule.new, then (subject 1) one s1.type block per "
         "bird type in the order layers, broilers, kienyeji and s1.places; (subjects 2, 3) one line `Bird type: <t>, <n> birds. ` "
         "plus s2s3.type; last the county line. Lines are joined by a single newline.", "",
         "Subjects covered: 1 (whole farm, the 10 criteria pictures) and, as supplementary pictures (komy agreed), 2 (cutaway) "
         "and 3 (inside view) for each bird type in both languages. Any subject left unmade by the USD 2.60 stop is named in report.md.", "",
         "Labels are DRAFT part names (made up, not approved; TASK-048 entries must equal them or spelling is rechecked).", ""]
    for k, v in blocks.items():
        L += [f"## {k}", f"sha256: `{I.sha(v)}`", "", "```", v, "```", ""]
    (out / "instructions.md").write_text(scrub("\n".join(L)))
    F = ["# Fixtures (made-up; no real farmer data)", "",
         "Only the plan fields are sent. The other answers are listed to show they are never sent.", ""]
    rows = [(n, f["plan"]["county"], json.dumps(f["plan"]["types"]), json.dumps(f["other"])) for n, f in FIXTURES.items()]
    F += [md_table(["fixture", "county", "plan (sent)", "other answers (never sent)"], rows), "",
          "`layers-only-twin` has the same plan as `layers-only` and different other answers (AC2 twin pair).", "",
          "## Part names (DRAFT, not approved; made up by the implementer)", ""]
    for lang in LANGS:
        F += [f"### {lang}", md_table(["part", "name"], list(LABELS[lang].items())), ""]
    F += [f"## Request settings (from {S.SOURCE}, second-hand capture of OpenAI's docs, medium confidence)", "",
          f"model `{S.MODEL_ID}` (comparison picture: `{S.SUNBURST_MODEL_ID}`), `complexity` {S.COMPLEXITY}, size `{S.SIZE}`, "
          f"quality `{S.QUALITY}`, fields `{S.FIELD_FORMAT}`, `{S.FIELD_COMPRESSION}`, n 1; no `user`, no `safety_identifier`. "
          f"Prices: {S.PRICE_SOURCE}."]
    (out / "fixtures.md").write_text(scrub("\n".join(F)))
    (out / "key-record.md").write_text("""# Key record (no key value ever here)

This cloud environment is the closed spike copy while komy's key is its network secret for api.openai.com (Q-223 (a)).
No building task (TASK-048 to TASK-053) starts here before the removal and deletion below are recorded.

| Event | When | Who told | Receipt |
|---|---|---|---|
| Key created in OpenAI project kenya-poultry-spike | | komy | |
| Saved as this environment's network secret for api.openai.com | | komy | |
| Lead's one free GET /v1/models check | 2026-12-21 | lead | |
| TASK-047 run started / finished | | lead | |
| Network secret removed in environment settings | | komy | |
| Key deleted in the OpenAI console | | komy | |

## Building tasks: start time against the removal time
| Task | Start time | After removal and deletion? |
|---|---|---|

## OpenAI usage page (spike project, creation to deletion) against the run's request log
(requests in requests.jsonl: ; usage page: ; lead's one check: ; other requests, expected 0: )

## Key-form search result (`run_spike.py scan`)
""")
    (out / "receipts.md").write_text("""# Receipts

- Spend limit and credit under USD 3: user-turn:2026-12-21/Yes, both under USD 3
- Supplementary pictures: user-turn:2026-12-21/Yes, add them
- Handoff v051: user-turn:2026-12-21/Authorise v051 (Recommended)
- K3 (go on / back to the risk-owner step):
- K4 (per Swahili picture):
- K9 (hold and limit; sponsor decision if a picture used more than about 1,650 tokens; sunburst picture seen):
""")
    say("wrote docs to", out)


def cmd_scan(a):
    hits = 0; files = 0
    for d in a.paths:
        for p in Path(d).rglob("*"):
            if p.is_file():
                files += 1
                for m in KEY_FORM_B.finditer(p.read_bytes()):
                    hits += 1; say("KEY-FORM at", p)
    say(f"scan: {files} files, {hits} key-form strings"); sys.exit(1 if hits else 0)


def main(argv=None):
    sys.stdout = Redacting(sys.stdout); sys.stderr = Redacting(sys.stderr)
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["probe", "run", "supp", "sunburst", "export", "review", "report", "docs", "scan"])
    p.add_argument("paths", nargs="*")
    p.add_argument("--live", action="store_true"); p.add_argument("--accept-unconfirmed", action="store_true")
    p.add_argument("--fake"); p.add_argument("--state", default=str(STATE)); p.add_argument("--out", default=str(EVIDENCE))
    p.add_argument("--round", type=int, default=1); p.add_argument("--ladder", action="store_true")
    p.add_argument("--max-rounds", type=int, default=len(S.RUNGS)); p.add_argument("--cap-usd", default=str(S.CAP_USD))
    p.add_argument("--sunburst-reserve", default=str(S.SUNBURST_RESERVE)); p.add_argument("--kes-rate", default=None)
    p.add_argument("--max-resends", type=int, default=S.MAX_RESENDS)
    a = p.parse_args(argv)
    S.MAX_RESENDS = a.max_resends
    {"probe": cmd_probe, "run": cmd_run, "supp": cmd_supp, "export": cmd_export, "review": cmd_review,
     "report": cmd_report, "docs": cmd_docs, "scan": cmd_scan, "sunburst": cmd_sunburst}[a.cmd](a)


if __name__ == "__main__":
    main()
