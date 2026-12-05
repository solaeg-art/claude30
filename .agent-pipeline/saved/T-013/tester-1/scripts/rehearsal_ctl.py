"""Local rehearsal control for T-013 (tester pass 1).

LOCAL ONLY. Never touches the platform git tree and never contacts a
non-local address. Started from a small launcher because the shell cannot
`cd`; gunicorn is started with the platform as its working directory so the
switch line's relative `--config spike004/gunicorn_spike.py` resolves exactly
as on the server (/app).

The throwaway secret is generated here (secrets.token_hex(16) = 32 hex
characters = 128 bits), written only to /tmp/spike004-rehearsal-secret with
mode 0600, and never printed. It is removed by the cleanup command.

Commands:
    start-switch     start on 127.0.0.1:18011 with the exact switch line
    start-noswitch   start on 127.0.0.1:18012 with no GUNICORN_CMD_ARGS
    failfast         start with the switch line but no --env SPIKE004_SECRET
    status           show master/worker pids and health
    stop             kill every process this launcher recorded (by pid)
    cleanup          remove the throwaway secret file and /tmp/spike004-state

Local deviation, recorded in the task record: the prepared env file has only
NAKURU_DB_OWNER_* credentials, so the local copy runs NAKURU_PROCESS=owner
(as T-012 recorded) instead of web; the waiting-address behaviour does not
depend on the database role.
"""
import json
import os
import secrets
import signal
import subprocess
import sys
import time
import urllib.request

PLATFORM = "/home/user/nakuru-poultry-platform"
HERE = os.path.dirname(os.path.abspath(__file__))
REHEARSAL = os.path.join(os.path.dirname(HERE), "rehearsal")
GUNICORN = "/home/user/.venvs/nakuru/bin/gunicorn"
SECRET_FILE = "/tmp/spike004-rehearsal-secret"
STATE_DIR = "/tmp/spike004-state"
ENV_FILE = "/home/user/nakuru-ci.env"
SWITCH_CFG = "spike004/gunicorn_spike.py"
PORT_SWITCH = 18011
PORT_NOSWITCH = 18012
ACCESS_FORMAT = "%(p)s %(t)s \"%(r)s\" %(s)s %(b)s %(L)s"


def _ensure_dirs():
    os.makedirs(REHEARSAL, exist_ok=True)


def _base_env(settings_module="config.settings.demo"):
    env = dict(os.environ)
    # Never inherit a switch from the outer shell.
    env.pop("GUNICORN_CMD_ARGS", None)
    env["NAKURU_PROCESS"] = "owner"  # local env file has owner credentials only
    env["DJANGO_SETTINGS_MODULE"] = settings_module
    env["NAKURU_ENV_FILE"] = ENV_FILE
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PATH"] = "/home/user/.venvs/nakuru/bin:" + env.get("PATH", "")
    if settings_module == "config.settings.staging":
        # DEBUG=False like the hosted copy; use the demo databases (owner role)
        # so no real or staging copy is touched.
        env["NAKURU_DB_NAME"] = "nakuru_demo"
        env["NAKURU_LEDGER_DB"] = "nakuru_demo_ledger"
        env["NAKURU_LEDGER_COPY_DB"] = "nakuru_demo_ledger_copy"
    return env


def _switch_line(secret):
    return (
        "--threads 8 --timeout 120 "
        f"--config {SWITCH_CFG} --env SPIKE004_SECRET={secret}"
    )


def _pidfile(mode):
    return os.path.join(REHEARSAL, f"gunicorn-{mode}.pid")


def _logpaths(mode):
    return {
        "error": os.path.join(REHEARSAL, f"gunicorn-{mode}-error.log"),
        "access": os.path.join(REHEARSAL, f"gunicorn-{mode}-access.log"),
        "launcher": os.path.join(REHEARSAL, f"gunicorn-{mode}-launcher.log"),
    }


def _meta_path(mode):
    return os.path.join(REHEARSAL, f"server-{mode}.json")


def _read_pid(pidfile):
    try:
        with open(pidfile) as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return None


def _children(pid):
    """Direct child pids and their cmdlines, from /proc (no ps dependency)."""
    out = []
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            with open(f"/proc/{name}/stat") as f:
                stat = f.read()
            ppid = int(stat.rsplit(")", 1)[1].split()[1])
        except (OSError, ValueError, IndexError):
            continue
        if ppid != pid:
            continue
        try:
            with open(f"/proc/{name}/cmdline", "rb") as f:
                cmd = f.read().replace(b"\x00", b" ").decode("utf-8", "replace").strip()
        except OSError:
            cmd = ""
        out.append({"pid": int(name), "cmd": cmd})
    return sorted(out, key=lambda item: item["pid"])


def _get(port, path, timeout=5.0):
    started = time.monotonic()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=timeout) as resp:
            body = resp.read()
            return {"status": resp.status, "body_len": len(body),
                    "elapsed_s": round(time.monotonic() - started, 3)}
    except urllib.error.HTTPError as exc:
        return {"status": exc.code, "body_len": len(exc.read()),
                "elapsed_s": round(time.monotonic() - started, 3)}
    except Exception as exc:  # noqa: BLE001 - rehearsal diagnostic
        return {"status": None, "error": f"{type(exc).__name__}: {exc}",
                "elapsed_s": round(time.monotonic() - started, 3)}


def _wait_health(port, timeout=25.0):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        last = _get(port, "/health/", timeout=2.0)
        if last.get("status") == 200:
            return last
        time.sleep(0.25)
    return last


def start(mode, settings_module="config.settings.demo", label=None):
    _ensure_dirs()
    label = label or mode
    for stale in (f"gunicorn-{label}.pid",):
        path = os.path.join(REHEARSAL, stale)
        if os.path.exists(path):
            os.unlink(path)
    logs = _logpaths(label)
    # Fresh logs so the access-log pid scan is unambiguous.
    for path in logs.values():
        with open(path, "w"):
            pass

    env = _base_env(settings_module)
    if mode in ("switch", "switch-nodebug"):
        secret = secrets.token_hex(16)
        with open(SECRET_FILE, "w") as f:
            f.write(secret)
        os.chmod(SECRET_FILE, 0o600)
        env["GUNICORN_CMD_ARGS"] = _switch_line(secret)
        port = PORT_SWITCH
    elif mode == "noswitch":
        port = PORT_NOSWITCH
    else:
        raise SystemExit("mode must be switch, switch-nodebug or noswitch")

    pidfile = _pidfile(label)
    args = [
        GUNICORN, "config.wsgi",
        "--bind", f"127.0.0.1:{port}",
        "--workers", "2",
        "--pid", pidfile,
        "--error-logfile", logs["error"],
        "--access-logfile", logs["access"],
        "--access-logformat", ACCESS_FORMAT,
        "--capture-output",
    ]
    with open(logs["launcher"], "ab") as launcher:
        proc = subprocess.Popen(
            args, cwd=PLATFORM, env=env,
            stdin=subprocess.DEVNULL, stdout=launcher, stderr=launcher,
            start_new_session=True, close_fds=True,
        )

    # Wait for the master pid file, then for health.
    master = None
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        master = _read_pid(pidfile)
        if master:
            break
        if proc.poll() is not None:
            break
        time.sleep(0.1)
    health = _wait_health(port) if master else {"status": None, "error": "no pid file"}
    workers = _children(master) if master else []
    meta = {
        "mode": mode,
        "label": label,
        "settings_module": settings_module,
        "bind": f"127.0.0.1:{port}",
        "master_pid": master,
        "launcher_pid": proc.pid,
        "worker_pids": [w["pid"] for w in workers],
        "workers": workers,
        "health": health,
        "pidfile": pidfile,
        "logs": logs,
        "secret_file": SECRET_FILE if mode in ("switch", "switch-nodebug") else None,
        "gunicorn_exit": proc.poll(),
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    with open(_meta_path(label), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    print(json.dumps({k: meta[k] for k in (
        "mode", "bind", "master_pid", "worker_pids", "health", "gunicorn_exit")}, indent=2))
    return 0 if (meta["master_pid"] and health.get("status") == 200) else 1


def failfast():
    _ensure_dirs()
    logs = _logpaths("failfast")
    env = _base_env()
    # The switch line, but deliberately without --env SPIKE004_SECRET.
    env["GUNICORN_CMD_ARGS"] = "--threads 8 --timeout 120 --config " + SWITCH_CFG
    args = [
        GUNICORN, "config.wsgi",
        "--bind", f"127.0.0.1:{PORT_SWITCH}",
        "--workers", "2",
    ]
    result = subprocess.run(args, cwd=PLATFORM, env=env, capture_output=True,
                            text=True, timeout=30)
    text = (result.stdout or "") + (result.stderr or "")
    with open(logs["error"], "w", encoding="utf-8") as f:
        f.write(text)
    # The message must show no secret (there is none in this configuration).
    payload = {
        "returncode": result.returncode,
        "output": text.strip().splitlines()[-6:],
        "contains_hex_secret": bool(__import__("re").search(r"[0-9a-f]{32,}", text)),
        "pass": result.returncode != 0 and "SPIKE-004" in text,
    }
    with open(os.path.join(REHEARSAL, "item5_failfast.json"), "w",
              encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print(json.dumps(payload, indent=2))
    return 0 if payload["pass"] else 1


def status():
    out = {}
    for mode in ("switch", "noswitch", "switch-nodebug"):
        meta_path = _meta_path(mode)
        if not os.path.exists(meta_path):
            out[mode] = None
            continue
        with open(meta_path, encoding="utf-8") as f:
            meta = json.load(f)
        master = meta.get("master_pid")
        alive = False
        if master:
            try:
                os.kill(master, 0)
                alive = True
            except OSError:
                alive = False
        port = int(meta["bind"].rsplit(":", 1)[1])
        out[mode] = {
            "master_pid": master, "master_alive": alive,
            "worker_pids": [w["pid"] for w in _children(master)] if master else [],
            "health": _get(port, "/health/"),
        }
    print(json.dumps(out, indent=2))
    return 0


def _kill(pid, sig=signal.SIGTERM):
    try:
        os.kill(pid, sig)
        return True
    except ProcessLookupError:
        return False


def stop():
    _ensure_dirs()
    stopped = {}
    for mode in ("switch", "noswitch", "failfast", "switch-nodebug"):
        meta_path = _meta_path(mode)
        pidfile = _pidfile(mode)
        pids = set()
        if os.path.exists(meta_path):
            with open(meta_path, encoding="utf-8") as f:
                meta = json.load(f)
            if meta.get("master_pid"):
                pids.add(meta["master_pid"])
        pid = _read_pid(pidfile)
        if pid:
            pids.add(pid)
        killed = []
        # Kill children first, then the master (recorded pids only).
        for parent in list(pids):
            for child in _children(parent):
                pids.add(child["pid"])
        for pid in sorted(pids, reverse=True):
            if _kill(pid):
                killed.append(pid)
        time.sleep(0.5)
        for pid in list(pids):
            try:
                os.kill(pid, 0)
                _kill(pid, signal.SIGKILL)
            except OSError:
                pass
        for path in (pidfile,):
            if os.path.exists(path):
                os.unlink(path)
        stopped[mode] = killed
    print(json.dumps(stopped, indent=2))
    return 0


def cleanup():
    removed = []
    if os.path.exists(SECRET_FILE):
        os.unlink(SECRET_FILE)
        removed.append(SECRET_FILE)
    if os.path.isdir(STATE_DIR):
        for name in os.listdir(STATE_DIR):
            try:
                os.unlink(os.path.join(STATE_DIR, name))
            except OSError:
                pass
        os.rmdir(STATE_DIR)
        removed.append(STATE_DIR)
    print(json.dumps({"removed": removed}, indent=2))
    return 0


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: rehearsal_ctl.py start-switch|start-noswitch|failfast|status|stop|cleanup")
    cmd = sys.argv[1]
    if cmd == "start-switch":
        return start("switch")
    if cmd == "start-switch-nodebug":
        return start("switch-nodebug", settings_module="config.settings.staging",
                     label="switch-nodebug")
    if cmd == "start-noswitch":
        return start("noswitch")
    if cmd == "start-noswitch-nodebug":
        return start("noswitch", settings_module="config.settings.staging",
                     label="noswitch")
    if cmd == "failfast":
        return failfast()
    if cmd == "status":
        return status()
    if cmd == "stop":
        return stop()
    if cmd == "cleanup":
        return cleanup()
    raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    sys.exit(main())
