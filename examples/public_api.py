"""Read-only public API example for Core v1.1.0; no credentials."""
import argparse
import json
import ssl
import sys
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler, HTTPSHandler

MAX_RESPONSE = 1024 * 1024
PATHS = {"live": "/api/health/live", "ready": "/api/health/ready",
         "posts": "/api/content/v1/posts"}

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def origin(value):
    parsed = urlsplit(value)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
        or parsed.password is not None or parsed.path not in ("", "/")
        or parsed.query or parsed.fragment or any(ord(c) <= 32 or ord(c) == 127 for c in value)):
        raise ValueError("Use an explicit HTTPS origin without credentials, path or query")
    return value.rstrip("/")

def summarize(kind, data):
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object")
    if kind in ("live", "ready"):
        expected = "ok" if kind == "live" else "ready"
        if data.get("status") != expected:
            raise ValueError("Unexpected health status")
        return {"status": expected}
    if kind != "posts" or not isinstance(data.get("posts"), list) or not isinstance(data.get("pagination"), dict):
        raise ValueError("Unexpected posts envelope")
    count = len(data["posts"])
    if count > 5:
        raise ValueError("Response exceeds requested page size")
    page = data["pagination"].get("page")
    if type(page) is not int or page != 1:
        raise ValueError("Unexpected pagination")
    return {"postsOnPage": count, "page": page}

def fetch(base, kind, locale):
    base = origin(base)
    if kind not in PATHS or locale not in ("en", "ar"):
        raise ValueError("Unsupported request")
    url = base + PATHS[kind]
    if kind == "posts":
        url += "?" + urlencode({"page": 1, "limit": 5, "locale": locale})
    opener = build_opener(NoRedirect(), HTTPSHandler(context=ssl.create_default_context()))
    request = Request(url, headers={"Accept": "application/json", "Accept-Language": locale}, method="GET")
    with opener.open(request, timeout=10) as response:
        if response.status != 200 or response.headers.get_content_type() != "application/json":
            raise ValueError("Expected successful JSON response")
        data = response.read(MAX_RESPONSE + 1)
    if len(data) > MAX_RESPONSE:
        raise ValueError("Response too large")
    return summarize(kind, json.loads(data))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--origin", required=True)
    parser.add_argument("kind", choices=PATHS)
    parser.add_argument("--locale", choices=("en", "ar"), default="en")
    args = parser.parse_args()
    try:
        print(json.dumps(fetch(args.origin, args.kind, args.locale)))
    except (ValueError, OSError) as error:
        # Do not print remote response bodies or URLs that may contain sensitive data.
        print(f"API example failed ({type(error).__name__})", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
