"""Run a tester-1 hosted script with the Origin/Referer headers the hosted
HTTPS copy's CSRF check needs. The tester-1 scripts are not modified.

Usage:
    python run_hosted_script.py <script.py> [script args...]

The wrapper loads the script as a module, patches its imported
hosted_common.Session.request to add Origin (and Referer for non-GET), then
calls the script's main().
"""
import importlib.util
import sys

_orig = {}


def _patch(module):
    C = getattr(module, "C", None)
    if C is None or not hasattr(C, "Session"):
        raise SystemExit("script does not expose its hosted_common module as C")
    if "request" in _orig:
        return
    _orig["request"] = C.Session.request

    def request(self, method, path, data=None, headers=None,
                follow_redirects=None, timeout=None):
        hdrs = dict(headers or {})
        hdrs.setdefault("Origin", self.base)
        if method.upper() not in ("GET", "HEAD", "OPTIONS"):
            hdrs.setdefault("Referer", path if path.startswith("http") else self.base + path)
        return _orig["request"](self, method, path, data=data, headers=hdrs,
                                follow_redirects=follow_redirects, timeout=timeout)

    C.Session.request = request


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: run_hosted_script.py <script.py> [args...]")
    script = sys.argv[1]
    script_args = sys.argv[2:]
    spec = importlib.util.spec_from_file_location("hosted_script", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _patch(module)
    sys.argv = [script] + script_args
    try:
        rc = module.main()
    except SystemExit as exc:
        rc = exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
    raise SystemExit(rc)


if __name__ == "__main__":
    main()
