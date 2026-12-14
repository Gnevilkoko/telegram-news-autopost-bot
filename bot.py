#!/usr/bin/env python3
"""Auto-post fresh news to a Telegram channel. Standard library only.

Env vars:
  NEWS_API_KEY   key from https://news.scan-dish.tech/cabinet (free 24h trial)
  TG_BOT_TOKEN   token from @BotFather
  TG_CHAT_ID     @your_channel or numeric chat id (bot must be an admin)
  NEWS_PARAMS    query string for /api/v1/news, e.g. "country=KZ&topic=economy&dedup=true"
  STATE_FILE     where seen links are stored (default: state.json)
  MAX_POSTS      max posts per run (default: 5)
"""
import html, json, os, sys, time, urllib.parse, urllib.request

API = "https://news.scan-dish.tech/api/v1/news"
key = os.environ["NEWS_API_KEY"]
token = os.environ["TG_BOT_TOKEN"]
chat = os.environ["TG_CHAT_ID"]
params = os.environ.get("NEWS_PARAMS", "lang=ru&dedup=true")
state_file = os.environ.get("STATE_FILE", "state.json")
max_posts = int(os.environ.get("MAX_POSTS", "5"))


def get_news():
    q = dict(urllib.parse.parse_qsl(params))
    q.setdefault("limit", "30")
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(q), headers={"X-Api-Key": key})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["items"]


def send(item):
    title = html.escape(item.get("title") or "")
    text = f"<b>{title}</b>"
    if item.get("summary"):
        text += "\n\n" + html.escape(item["summary"])
    src = (item.get("source") or {}).get("title")
    text += f'\n\n<a href="{html.escape(item["url"])}">{html.escape(src or "Источник")}</a>'
    tags = item.get("hashtags") or []
    if tags:
        text += "\n" + " ".join("#" + t.lstrip("#") for t in tags[:4])
    body = urllib.parse.urlencode({"chat_id": chat, "text": text, "parse_mode": "HTML"}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", body, timeout=30).read()


def main():
    try:
        seen = json.load(open(state_file))
    except (OSError, ValueError):
        seen = None  # first run: remember current news, don't flood the channel
    items = get_news()
    if seen is None:
        json.dump([i["url"] for i in items], open(state_file, "w"))
        print(f"first run: stored {len(items)} links, nothing posted")
        return
    known = set(seen)
    fresh = [i for i in reversed(items) if i["url"] not in known][-max_posts:]
    for i in fresh:
        send(i)
        seen.append(i["url"])
        time.sleep(3)
    json.dump(seen[-2000:], open(state_file, "w"))
    print(f"posted {len(fresh)}")


if __name__ == "__main__":
    sys.exit(main())
