"""Tells Bing/Yandex etc. about all URLs (free IndexNow protocol). Runs in CI after deploy."""
import json, urllib.request, sys
p = json.load(open("dist/indexnow.json"))
if "YOUR-" in p["host"] or "YOUR-" in p["keyLocation"]:
    sys.exit("config.json domain not set; skipping")
urls = p.pop("urlList")
for i in range(0, len(urls), 9000):
    body = dict(p, urlList=urls[i:i+9000])
    req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try: print(urllib.request.urlopen(req, timeout=30).status)
    except Exception as e: print("ping failed (non-fatal):", e)
