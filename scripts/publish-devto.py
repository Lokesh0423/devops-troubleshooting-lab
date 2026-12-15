import json
import os
import pathlib
import sys
import urllib.request
import urllib.error

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

opener = urllib.request.build_opener(NoRedirect())
key = os.environ.get("DEVTO_API_KEY")
if not key:
    sys.exit("DEVTO_API_KEY is missing")

def api(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request("https://dev.to/api/" + path, data=data,
        headers={"api-key": key, "Accept": "application/vnd.forem.api-v1+json",
                 "Content-Type": "application/json", "User-Agent": "DevOpsArticlePublisher/1.0"})
    try:
        with opener.open(req, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        sys.exit(f"DEV API returned HTTP {exc.code}; stopped without retrying")
    except (OSError, ValueError):
        sys.exit("DEV API request or response failed; stopped without retrying")

def normalize(title):
    return " ".join(title.casefold().split())

existing = set()
page = 1
while True:
    batch = api(f"articles/me/all?page={page}&per_page=30")
    if not isinstance(batch, list):
        sys.exit("Unexpected article list; refusing to publish")
    if not batch:
        break
    for item in batch:
        existing.add(normalize(item["title"]))
    page += 1
    if page > 1000:
        sys.exit("Pagination limit reached; refusing to publish")

for path in sorted(pathlib.Path("articles/devto").glob("*.json")):
    article = json.loads(path.read_text(encoding="utf-8"))
    title = article["title"]
    if normalize(title) in existing:
        print("Skipping existing title:", title)
        continue
    if not article["body_markdown"].strip() or not 1 <= len(article["tags"]) <= 4:
        sys.exit("Invalid article payload")
    result = api("articles", {"article": {"title": title, "body_markdown": article["body_markdown"],
                 "tags": article["tags"], "published": True}})
    if not result.get("id") or not result.get("url") or result.get("published") is False:
        sys.exit("Publication response not confirmed; inspect account before retrying")
    print("Published:", result["url"])
    break
else:
    print("No unpublished article in queue")
