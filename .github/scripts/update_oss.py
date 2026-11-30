#!/usr/bin/env python3
"""Rewrite the Open source section of README.md from live GitHub PR data.

Lists the profile owner's pull requests to repos they do not own, merged
first then open, newest first. Closed-unmerged PRs are omitted. Only the
text between the OSS-LIST markers is touched; the rest of the README is
left byte-for-byte identical.
"""
import json
import os
import re
import urllib.parse
import urllib.request

USER = "areebaf29"
START = "<!-- OSS-LIST:START -->"
END = "<!-- OSS-LIST:END -->"
STATES = {"merged": "6f42c1", "open": "2da44e"}


def fetch_prs():
    q = urllib.parse.quote("author:%s type:pr -user:%s" % (USER, USER))
    url = ("https://api.github.com/search/issues?q=%s"
           "&sort=created&order=desc&per_page=100" % q)
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "oss-readme-updater"}
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer %s" % token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["items"]


def bullet(item):
    pr = item.get("pull_request", {})
    state = "merged" if pr.get("merged_at") else "open"
    if item.get("state") == "closed" and state != "merged":
        return None
    repo = item["repository_url"].rsplit("/repos/", 1)[-1]
    title = item["title"].strip()
    if len(title) > 80:
        title = title[:77].rstrip() + "..."
    return ("- ![%s](https://img.shields.io/badge/-%s-%s?style=flat-square) "
            "[%s #%s](%s): %s"
            % (state, state, STATES[state], repo, item["number"],
               item["html_url"], title))


def main():
    ranked = []
    for item in fetch_prs():
        b = bullet(item)
        if b:
            ranked.append((0 if item.get("pull_request", {}).get("merged_at")
                           else 1, b))
    ranked.sort(key=lambda t: t[0])  # merged first; search already orders desc
    bullets = [b for _, b in ranked]
    block = START + "\n" + "\n".join(bullets) + "\n" + END
    path = "README.md"
    text = open(path, encoding="utf-8").read()
    if START not in text or END not in text:
        raise SystemExit("markers not found in README.md")
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), block, text,
                 flags=re.S)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        print("README.md updated")
    else:
        print("README.md already current")


if __name__ == "__main__":
    main()
