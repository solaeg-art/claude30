"""T-063 offline layout diagnosis. Made-up reply texts only; no network, no key,
no Claude request. Runs the release's own `apps.planner.check` module (3fe19b6,
read from a scratch/spike copy outside every repository) on texts that mimic
the plausible shapes of a Claude reply.

Run:  RELEASE=/home/user/spike-011/copy \
      /home/user/spike-011/venv/bin/python offline-check.py
It records, per case, the layout step's own result: PASS or the Unparsed
sub-reason, and the full refusal_reason() class.
"""
import os
import sys

RELEASE = os.environ.get("RELEASE", "/home/user/spike-011/copy")
sys.path.insert(0, RELEASE)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.test")
os.environ.setdefault("NAKURU_PROCESS", "owner")
os.environ.setdefault("NAKURU_DB_NAME", "scratch")
os.environ.setdefault("NAKURU_DB_PLANNER_NAME", "scratch_planner")
import django  # noqa: E402
django.setup()
from apps.planner import check, client  # noqa: E402

S1 = check.SECTIONS
K3 = ("layers", "broilers", "kienyeji")
S2_ONE = check.step2_layout(["layers"])
S2_ALL = check.step2_layout(list(K3))
BODY = "Keep the house clean and dry."


def good(layout):
    return "\n".join(f"[{n}]\n{BODY}" for n in layout)


def variants(layout, label):
    names = list(layout)
    first = names[0]
    rows = []
    rows.append(("well-formed reply", good(layout)))
    rows.append(("no marker lines (plain prose)", BODY + "\n\n" + BODY))
    rows.append(("no marker lines (labelled prose, 'Name: text')",
                 "\n".join(f"{n}: {BODY}" for n in names)))
    rows.append(("friendly opening line, then correct markers", "Here is your plan.\n" + good(layout)))
    rows.append(("blank lines only before first marker", "\n\n" + good(layout)))
    rows.append(("bold names **[name]**", "\n".join(f"**[{n}]**\n{BODY}" for n in names)))
    rows.append(("bold names **name**", "\n".join(f"**{n}**\n{BODY}" for n in names)))
    rows.append(("heading marks ## name", "\n".join(f"## {n}\n{BODY}" for n in names)))
    rows.append(("heading marks ## [name]", "\n".join(f"## [{n}]\n{BODY}" for n in names)))
    rows.append(("plain names on their own line (name)", "\n".join(f"{n}\n{BODY}" for n in names)))
    rows.append(("fenced block around correct reply", "```\n" + good(layout) + "\n```"))
    rows.append(("fence with language tag", "```text\n" + good(layout) + "\n```"))
    rows.append(("marker with trailing colon [name]:", "\n".join(f"[{n}]:\n{BODY}" for n in names)))
    rows.append(("marker with capital letter [Name]", "\n".join(f"[{n.capitalize()}]\n{BODY}" for n in names)))
    rows.append(("marker with spaces inside [ name ]", "\n".join(f"[ {n} ]\n{BODY}" for n in names)))
    if any("_" in n for n in names):  # only differs from the correct form when a name holds "_"
        rows.append(("marker with a hyphenated name [a-b]", "\n".join(f"[{n.replace('_', '-')}]\n{BODY}" for n in names)))
        rows.append(("marker with spaced name [a b]", "\n".join(f"[{n.replace('_', ' ')}]\n{BODY}" for n in names)))
    rows.append(("indented markers (still alone on the line)", "\n".join(f"   [{n}]\n{BODY}" for n in names)))
    rows.append(("marker followed by text on the same line", "\n".join(f"[{n}] {BODY}" for n in names)))
    rows.append(("missing last section", good(layout[:-1])))
    rows.append(("missing first section", good(layout[1:])))
    rows.append(("sections in swapped order", good([layout[1], layout[0]] + list(layout[2:]))))
    rows.append(("repeated section", good(layout) + f"\n[{first}]\n{BODY}"))
    rows.append(("unknown extra section at end", good(layout) + f"\n[extra]\n{BODY}"))
    rows.append(("unknown extra section at start", f"[intro]\n{BODY}\n" + good(layout)))
    rows.append(("empty last section", good(layout[:-1]) + f"\n[{layout[-1]}]\n"))
    rows.append(("empty middle section", "\n".join(
        (f"[{n}]\n" if i == 1 else f"[{n}]\n{BODY}") for i, n in enumerate(names))))
    rows.append(("closing line after the last section (counts as its text)", good(layout) + "\nHope this helps."))
    rows.append(("not text (None)", None))
    return rows


def refusal(reply, layout):
    try:
        return check.refusal_reason(reply, {}, {}, "en", layout)
    except Exception as exc:  # slot fill with empty outputs may raise; report it
        return f"error:{type(exc).__name__}"


def main():
    print(f"release check module: {check.__file__}")
    print("SECTIONS step 1:", S1)
    print("step2_layout(layers):", S2_ONE)
    print("step2_layout(layers,broilers,kienyeji):", S2_ALL)
    print("marker regex:", check._MARKER.pattern)
    print("system text step 1 holds a bracketed marker ([space] or [money]):",
          any(f"[{n}]" in client.AI_INSTRUCTIONS for n in S1))
    print("system text step 2 holds a bracketed marker:",
          any(f"[{n}]" in client.STEP2_INSTRUCTIONS for n in S2_ALL))
    print("system text step 2 holds any internal section name (money_meaning, comparison, roadmap_*):",
          any(n in client.STEP2_INSTRUCTIONS for n in S2_ALL if "_" in n or n == "comparison"))
    print("system text step 1 uses the plain words 'space' and 'money' only as prose:",
          "the space and the money sections" in client.AI_INSTRUCTIONS)
    print("'[' in step 1 / step 2 system text:", "[" in client.AI_INSTRUCTIONS, "[" in client.STEP2_INSTRUCTIONS)
    # The user message the real path sends, built offline from the T-062 made-up fixtures.
    spike = os.environ.get("SPIKE_DIR", "/home/user/spike-011")
    sys.path.insert(0, spike)
    try:
        import run_spike  # noqa: E402  (only its prepare(); no request is made)
        from fixtures import FIXTURES
        names = list(FIXTURES)
        found = 0
        for fx in names:
            for step in (1, 2):
                for lang in ("en", "sw"):
                    prep = run_spike.prepare({"step": step, "fixture": fx, "lang": lang})
                    msg = repr(client.build_request(prep["inputs"], lang, prep["slots"]))
                    lay = S1 if step == 1 else prep["check_layout"]
                    found += sum(1 for n in lay if f"[{n}]" in msg or n in msg)
        print(f"user message (repr of request), {len(names)} fixtures x 2 steps x 2 languages: "
              f"section-name hits = {found}")
    except Exception as exc:  # report, do not hide
        print("user-message scan not run:", type(exc).__name__, exc)
    for label, layout in (("STEP 1", S1), ("STEP 2 (layers only)", S2_ONE), ("STEP 2 (all three bird types)", S2_ALL)):
        print(f"\n=== {label}: layout {layout}")
        print(f"{'case':<62} {'layout step':<30} refusal_reason")
        for name, reply in variants(layout, label):
            try:
                check.parse(reply, layout)
                step = "PASS"
            except check.Unparsed as exc:
                step = f"{exc} ({exc.reason})"
            print(f"{name:<62} {step:<30} {refusal(reply, layout)}")
    print("\n=== slot braces (after a well-formed layout; step 1)")
    for name, body in (("known slot {birds}", "Room for {birds} birds."),
                       ("unknown slot {chickens}", "Room for {chickens} birds."),
                       ("formatted slot {birds:d}", "Room for {birds:d} birds."),
                       ("positional slot {}", "Room for {} birds."),
                       ("broken brace {birds", "Room for {birds birds.")):
        reply = f"[space]\n{body}\n[money]\n{BODY}"
        try:
            check.parse(reply, S1)
            step = "PASS"
        except check.Unparsed as exc:
            step = f"{exc} ({exc.reason})"
        print(f"{name:<62} {step}")
    # a step 1 shaped reply sent to step 2 and the reverse (wrong-step layout)
    print("\n=== wrong layout for the step")
    for name, reply, layout in (("step 1 reply read as step 2", good(S1), S2_ONE),
                                ("step 2 reply read as step 1", good(S2_ONE), S1)):
        try:
            check.parse(reply, layout)
            step = "PASS"
        except check.Unparsed as exc:
            step = f"{exc} ({exc.reason})"
        print(f"{name:<62} {step}")


main()
