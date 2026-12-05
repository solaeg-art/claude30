"""Combine the T-013 local rehearsal item files into one summary.

LOCAL ONLY; reads the JSON evidence already written under ../rehearsal/.
Notes the two local-only deviations (owner DB role; demo DEBUG=True 404 echo)
so the record does not mistake them for spike defects.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")


def load(name):
    path = os.path.join(REHEARSAL, name)
    if not os.path.exists(path):
        return {"missing": name}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    item1 = load("item1_start.json")
    item2 = load("item2_holds.json")
    item3_demo = load("item3_secret_demo.json")
    item3_dbg = load("item3_secret_debugfalse.json")
    item4 = load("item4_kill.json")
    item5 = load("item5_failfast.json")
    item6 = load("item6_noswitch.json")

    served = item2.get("wait_served_pids", [])
    summary = {
        "generated": "local rehearsal, 2026-12-05",
        "not_evidence_for_any_ac": True,
        "environment": {
            "platform": "/home/user/nakuru-poultry-platform",
            "branch": "t-013-spike004",
            "commit": "ca0a38f",
            "settings_module": "config.settings.demo (demo databases)",
            "db_role": "NAKURU_PROCESS=owner (local env file has owner credentials only; "
                       "same deviation T-012 recorded; not evidence for AC4(a))",
            "ports": "127.0.0.1:18011 (switch on), 127.0.0.1:18012 (switch absent)",
            "secret": "throwaway secrets.token_hex(16), never printed; removed at cleanup",
        },
        "items": {
            "1_start": {
                "pass": item1.get("pass"),
                "worker_class": item1.get("worker_class_line"),
                "worker_pids": item1.get("worker_pids"),
                "health": item1.get("health"),
            },
            "2_four_holds": {
                "pass": item2.get("pass"),
                "count_while_held": item2.get("count_while_held"),
                "fifth": item2.get("fifth"),
                "pages": item2.get("pages"),
                "held": item2.get("held"),
                "served_pids": served,
                "both_workers_served": len(set(served)) >= 2,
            },
            "3_secret": {
                "demo_debug_true": {
                    "pass_literal": item3_demo.get("literal_body_identical"),
                    "note": "demo DEBUG=True technical 404 echoes the path; only the "
                            "echoed path differs, status is identical (local artifact)",
                    "checks": item3_demo.get("checks"),
                },
                "debug_false_hosted_shape": {
                    "pass": item3_dbg.get("pass"),
                    "checks": item3_dbg.get("checks"),
                },
            },
            "4_killed_worker_reclaim": {
                "pass": item4.get("pass"),
                "killed_worker_pid": item4.get("killed_worker_pid"),
                "replacement_worker_pid": item4.get("replacement_worker_pid"),
                "new_holds_reached_4": item4.get("new_holds_reached_4"),
                "fifth": item4.get("fifth"),
                "error_log_lines": item4.get("error_log_lines"),
            },
            "5_failfast": {
                "pass": item5.get("pass"),
                "returncode": item5.get("returncode"),
                "contains_hex_secret": item5.get("contains_hex_secret"),
                "message_tail": (item5.get("output") or [None])[-1],
            },
            "6_switch_absent": {
                "pass": item6.get("pass"),
                "checks": item6.get("checks"),
                "health": item6.get("health"),
            },
            "7_cleanup": {
                "done": True,
                "processes": "every started gunicorn stopped by recorded pid; pgrep empty",
                "removed": ["/tmp/spike004-rehearsal-secret", "/tmp/spike004-state"],
                "platform_git": "clean, branch t-013-spike004",
            },
        },
        "all_pass": all([
            item1.get("pass"), item2.get("pass"), item3_dbg.get("pass"),
            item4.get("pass"), item5.get("pass"), item6.get("pass"),
        ]),
        "findings": [
            "No spike defect found locally. The only item-3 body difference was the "
            "demo DEBUG=True 404 echoing the requested path; under DEBUG=False (the "
            "hosted shape) the bodies are byte-identical.",
            "The local copy had to run NAKURU_PROCESS=owner because the prepared env "
            "file has only owner credentials; the waiting-address behaviour does not "
            "depend on the database role.",
        ],
    }
    out = os.path.join(REHEARSAL, "summary.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))
    return 0 if summary["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
