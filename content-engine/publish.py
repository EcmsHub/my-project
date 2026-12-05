#!/usr/bin/env python3
"""Send approved EcomsHub posts to the Make webhook that publishes them.

Reads post documents (JSON files exported from the Content Studio board),
builds one payload per platform and POSTs it to Make.

  MAKE_WEBHOOK_URL=https://hook.eu1.make.com/... \
  python publish.py --platform linkedin posts/*.json
  python publish.py --platform instagram --dry-run posts/*.json

A post document carries:
  date, title, status ("approved" is the only status that publishes),
  caption (Instagram), linkedin (LinkedIn text),
  ig: {"type": "image" | "carousel" | "reel" | "none", "media": [https urls]}
  li: {"image": https url or ""}

Prints one JSON line per post with what was sent and Make's reply.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request


def ig_payload(post: dict) -> dict | None:
    ig = post.get("ig") or {}
    kind, media = ig.get("type", "none"), ig.get("media") or []
    if kind == "none" or not media or not post.get("caption"):
        return None
    payload = {"test": False, "post_id": post["_id"], "date": post.get("date"), "platform": "instagram",
               "type": kind, "title": post.get("title", ""), "caption": post["caption"],
               "image_url": "", "video_url": "", "carousel_files": [], "linkedin_text": ""}
    if kind == "image":
        payload["image_url"] = media[0]
    elif kind == "carousel":
        payload["carousel_files"] = [{"media_type": "IMAGE", "image_url": u} for u in media[:10]]
    elif kind == "reel":
        payload["video_url"] = media[0]
    return payload


def li_payload(post: dict) -> dict | None:
    text = post.get("linkedin")
    if not text:
        return None
    image = (post.get("li") or {}).get("image") or ""
    payload = {"test": False, "post_id": post["_id"], "date": post.get("date"), "platform": "linkedin",
               "type": "image" if image else "text", "title": post.get("title", ""), "caption": "",
               "linkedin_text": text, "video_url": "", "carousel_files": []}
    if image:  # the text-only route fires when image_url is absent, so leave the key out
        payload["image_url"] = image
    return payload


def send(url: str, payload: dict) -> str:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return f"{r.status} {r.read().decode()[:200]}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", choices=["instagram", "linkedin"], required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    url = os.environ.get("MAKE_WEBHOOK_URL", "")
    if not a.dry_run and not url.startswith("https://hook."):
        print("MAKE_WEBHOOK_URL is not set", file=sys.stderr)
        return 2
    for f in a.files:
        post = json.load(open(f, encoding="utf-8"))
        post.setdefault("_id", os.path.splitext(os.path.basename(f))[0])
        if post.get("status") != "approved":
            print(json.dumps({"post": post["_id"], "skipped": f"status is {post.get('status')}"}))
            continue
        payload = ig_payload(post) if a.platform == "instagram" else li_payload(post)
        if not payload:
            print(json.dumps({"post": post["_id"], "skipped": f"nothing to publish on {a.platform}"}))
            continue
        result = "dry run" if a.dry_run else send(url, payload)
        print(json.dumps({"post": post["_id"], "platform": a.platform, "type": payload["type"], "make": result}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
