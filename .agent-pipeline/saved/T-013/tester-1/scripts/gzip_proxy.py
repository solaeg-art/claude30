"""Local gzip proxy for the T-013 hosted-script dry-run.

LOCAL ONLY: listens on 127.0.0.1:18012 and forwards to the rehearsal copy on
127.0.0.1:18011, compressing response bodies when the client sends
`Accept-Encoding: gzip` (as Caddy does on the hosted copy, F-9). This proves
the timing/load/burst clients decode gzip before checking the SPIKE-004
markers.

It is a stand-in for the hosted front door only; it is never used on the
hosted copy.
"""
import gzip
import http.client
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BACKEND = ("127.0.0.1", 18011)
LISTEN = ("127.0.0.1", 18012)
HOP_HEADERS = {"host", "connection", "accept-encoding", "content-length",
               "transfer-encoding"}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def _proxy(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        headers = {k: v for k, v in self.headers.items()
                   if k.lower() not in HOP_HEADERS}
        conn = http.client.HTTPConnection(*BACKEND, timeout=180)
        try:
            conn.request(self.command, self.path, body=body, headers=headers)
            resp = conn.getresponse()
            raw = resp.read()
            status = resp.status
            resp_headers = resp.getheaders()
        except Exception as exc:  # noqa: BLE001 - backend may be starting
            raw = f"proxy backend error: {type(exc).__name__}\n".encode()
            status = 502
            resp_headers = [("Content-Type", "text/plain; charset=utf-8")]
        finally:
            conn.close()
        accepts_gzip = "gzip" in (self.headers.get("Accept-Encoding", "") or "").lower()
        encoding = None
        if accepts_gzip and raw:
            raw = gzip.compress(raw)
            encoding = "gzip"
        self.send_response(status)
        for key, value in resp_headers:
            if key.lower() in ("content-length", "content-encoding",
                               "transfer-encoding", "connection"):
                continue
            self.send_header(key, value)
        if encoding:
            self.send_header("Content-Encoding", encoding)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(raw)

    do_GET = _proxy
    do_POST = _proxy
    do_HEAD = _proxy


def serve():
    server = ThreadingHTTPServer(LISTEN, Handler)
    server.daemon_threads = True
    print(f"gzip proxy ready on {LISTEN[0]}:{LISTEN[1]} -> {BACKEND[0]}:{BACKEND[1]}",
          flush=True)
    server.serve_forever()


if __name__ == "__main__":
    try:
        serve()
    except KeyboardInterrupt:
        sys.exit(0)
