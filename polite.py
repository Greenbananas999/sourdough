"""Keeps tools inside each service's rate limits, even across separate runs.

Record a service's limits in workspace/limits.json before calling it:

  {"weather": {"limits": [{"calls": 60, "seconds": 60}, {"calls": 1000, "seconds": 86400}],
               "source": "https://example.com/docs/limits", "checked": "2027-01-15"}}

Then, in a tool:

  import polite
  reply = polite.request("weather", "https://api.example.com/today", headers={...})
  reply.json()

With a service's own library, call polite.wait("weather") before each call it makes.
"""
import json
import os
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent / "workspace"
LIMITS = WORKSPACE / "limits.json"
USAGE = WORKSPACE / "data" / ".usage"
SHARE = 0.9        # stay a little under every limit
SLICES = 60        # how finely each time window is counted
LONGEST_WAIT = 60  # seconds; for anything longer, stop and say so


class LimitError(Exception):
    """The limit is used up for now, or hasn't been recorded yet."""


class Reply:
    def __init__(self, status, headers, body):
        self.status, self.headers, self.body = status, headers, body

    def text(self):
        return self.body.decode("utf-8", "replace")

    def json(self):
        return json.loads(self.body)


def _all_limits():
    return json.loads(LIMITS.read_text(encoding="utf-8-sig")) if LIMITS.exists() else {}


def _limits(service):
    limits = _all_limits().get(service, {}).get("limits")
    if not limits:
        raise LimitError(f"No rate limit recorded for '{service}'. Look it up in the service's official "
                         f"documentation and add it to {LIMITS} first.")
    return limits


@contextmanager
def _usage(service):
    """Open the service's call counts, one program at a time."""
    USAGE.mkdir(parents=True, exist_ok=True)
    path, lock = USAGE / f"{service}.json", USAGE / f"{service}.lock"
    while True:
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - lock.stat().st_mtime > 10:  # left behind by a crash
                    lock.unlink()
            except OSError:
                pass
            time.sleep(0.02)
    try:
        try:
            usage = json.loads(path.read_text())
        except (OSError, ValueError):
            usage = {}
        yield usage
        path.write_text(json.dumps(usage))
    finally:
        lock.unlink(missing_ok=True)


def _claim(limits, usage, now):
    """Count one call and return 0, or return how many seconds to wait first."""
    delay = usage.get("blocked_until", 0) - now
    counts = usage.setdefault("counts", {})
    windows = []
    for limit in limits:
        size = limit["seconds"] / SLICES
        current = int(now // size)
        key = f"{limit['calls']}/{limit['seconds']}"
        # The oldest slice is only partly inside the window. Counting all of it errs on the safe side.
        recent = {int(s): n for s, n in counts.get(key, {}).items() if int(s) >= current - SLICES}
        allowed = max(1, int(limit["calls"] * SHARE))
        over = sum(recent.values()) - allowed + 1
        for piece in sorted(recent):
            if over <= 0:
                break
            over -= recent[piece]
            delay = max(delay, (piece + SLICES + 1) * size - now)
        windows.append((key, current, recent))
    if delay > 0:
        return delay
    for key, current, recent in windows:
        recent[current] = recent.get(current, 0) + 1
        counts[key] = recent
    return 0


def wait(service):
    """Wait until the service can be called again, and count the call."""
    limits = _limits(service)
    while True:
        with _usage(service) as usage:
            delay = _claim(limits, usage, time.time())
        if delay <= 0:
            return
        if delay > LONGEST_WAIT:
            ready = time.strftime("%A %I:%M %p", time.localtime(time.time() + delay))
            raise LimitError(f"The limit for '{service}' is used up for now. Try again after {ready}.")
        time.sleep(delay + 0.01)


def pause(service, seconds):
    """Stop every tool from calling the service for a while, such as when it says to slow down."""
    with _usage(service) as usage:
        usage["blocked_until"] = max(usage.get("blocked_until", 0), time.time() + seconds)


def _retry_after(headers, default):
    try:
        return max(0.0, float(headers.get("Retry-After", default)))
    except ValueError:  # a date instead of a number of seconds
        return LONGEST_WAIT


def request(service, url, method="GET", headers=None, body=None, timeout=30):
    """Make one web request within the limits. Raises urllib.error.HTTPError if the service refuses it.

    Reads (GET) are retried a few times when the service is busy. Anything else is never repeated,
    so nothing gets sent twice.
    """
    headers = dict(headers or {})
    if isinstance(body, (dict, list)):
        body = json.dumps(body).encode()
        headers.setdefault("Content-Type", "application/json")
    elif isinstance(body, str):
        body = body.encode()
    for attempt in range(4):
        wait(service)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, body, headers, method=method), timeout=timeout) as r:
                return Reply(r.status, r.headers, r.read())
        except urllib.error.HTTPError as error:
            busy = error.code == 429 or error.code >= 500
            if error.code == 429 or (busy and error.headers.get("Retry-After")):
                pause(service, _retry_after(error.headers, default=30))
            if not busy or method != "GET" or attempt == 3:
                raise
            if error.code != 429:
                time.sleep(2 ** attempt)


def summary():
    lines = []
    for service, entry in _all_limits().items():
        rates = ", ".join(f"{limit['calls']} calls per {limit['seconds']} seconds" for limit in entry["limits"])
        lines.append(f"{service}: {rates} (checked {entry.get('checked', 'unknown')}, {entry.get('source', 'no source')})")
    return "\n".join(lines) or "No services recorded yet."
