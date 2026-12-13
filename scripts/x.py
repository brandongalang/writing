#!/usr/bin/env python3
"""Maintain x/posts.csv and the Markdown files built from it. Standard library only.

  python3 scripts/x.py metrics EXPORT.csv ...   update metrics from Typefully or X analytics CSV exports
  python3 scripts/x.py archive TWITTER.zip      add full post text from an X data archive
  python3 scripts/x.py render                   rebuild x/YYYY-MM.md and x/top-posts.md

The archive holds private data (messages, email, ad data). Only original public posts are read
from it. Never commit the archive or the raw exports.
"""
import argparse, csv, html, json, os, re, zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

X = Path(__file__).resolve().parent.parent / "x"
CSV = X / "posts.csv"
METRICS = ["impressions", "likes", "replies", "reposts", "quotes", "bookmarks",
           "profile_visits", "link_clicks", "new_follows", "engagements"]
COLS = ["id", "created_at", "kind", "url", "text", "text_complete", "quoted_url", "has_media"] + METRICS + ["metrics_as_of"]
TYPEFULLY = {"impressions": "impression_count", "likes": "like_count", "replies": "reply_count",
             "reposts": "retweet_count", "quotes": "quote_count", "bookmarks": "bookmark_count",
             "profile_visits": "user_profile_clicks", "link_clicks": "url_link_clicks",
             "engagements": "total_engagements"}
NATIVE = {"impressions": "Impressions", "likes": "Likes", "replies": "Replies", "reposts": "Reposts",
          "bookmarks": "Bookmarks", "profile_visits": "Profile visits", "link_clicks": "URL Clicks",
          "new_follows": "New follows", "engagements": "Engagements"}
PROMO = re.compile(r"subscribe to (my|the|our)\b.*newsletter|leverageloops\.substack\.com/?(subscribe)?\s*$", re.I | re.S)


def load():
    with CSV.open(encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def save(rows):
    ordered = sorted(rows.values(), key=lambda r: (r["created_at"], int(r["id"])), reverse=True)
    with CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(ordered)


def num(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def metrics(files):
    """Counts only grow over a post's life, so the larger value wins. X's own export covers a date
    window, and this rule stops a short window from replacing a lifetime total."""
    rows, touched, unknown = load(), set(), set()
    for name in files:
        as_of = datetime.fromtimestamp(os.path.getmtime(name)).strftime("%Y-%m-%d")
        with open(name, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                pid, fields = (r["tweet_id"], TYPEFULLY) if "tweet_id" in r else (r["Post id"], NATIVE)
                if pid not in rows:
                    if not (r.get("text") or r.get("Post text") or "").startswith("@"):
                        unknown.add(pid)
                    continue
                for ours, theirs in fields.items():
                    v, old = num(r.get(theirs)), num(rows[pid][ours])
                    if v is not None and (old is None or v > old):
                        rows[pid][ours] = v
                rows[pid]["metrics_as_of"] = max(rows[pid]["metrics_as_of"], as_of)
                touched.add(pid)
    save(rows)
    print(f"updated {len(touched)} posts")
    if unknown:
        print(f"{len(unknown)} posts are not in posts.csv. Use the archive command to add new posts.")


def read_js(z, pattern):
    for n in sorted(z.namelist()):
        if re.search(pattern, n):
            yield from json.loads(re.sub(r"^\s*window\.[^=]+=\s*", "", z.read(n).decode("utf-8")))


def archive(path):
    rows = load()
    with zipfile.ZipFile(path) as z:
        tweets = [t["tweet"] for t in read_js(z, r"data/tweets(-part\d+)?\.js$")]
        notes = [n["noteTweet"] for n in read_js(z, r"data/note-tweet(-part\d+)?\.js$")]
        account = next(read_js(z, r"data/account\.js$"))["account"]
        gone = {t["tweet"]["tweet_id"] for t in read_js(z, r"data/deleted-tweet-headers\.js$")}
        titles = {a["article"]["id"]: a["article"]["title"] for a in read_js(z, r"data/article\.js$")}
    me, handle = account["accountId"], account["username"]
    squash = lambda s: re.sub(r"\W+", "", re.sub(r"https://t\.co/\w+", "", s))[:80]
    by_start = defaultdict(list)
    for n in notes:
        body = html.unescape(n["core"]["text"])
        by_start[squash(body)].append((n["createdAt"], body, n["core"].get("urls") or []))
    by_id = {t["id_str"]: t for t in tweets}
    for t in tweets:  # an edited post appears once per version; keep the last one
        edit = (t.get("edit_info") or {}).get("edit") or {}
        gone.update(i for i in (edit.get("editControlInitial") or {}).get("editTweetIds", []) if int(i) < int(t["id_str"]))

    def own_thread(t):
        """True for an original post, or a follow-up whose whole chain leads back to one."""
        while t and (t.get("in_reply_to_user_id_str") or me) == me:
            if not t.get("in_reply_to_status_id_str"):
                return True
            t = by_id.get(t["in_reply_to_status_id_str"])
        return False

    added = completed = 0
    for t in tweets:
        pid, text = t["id_str"], html.unescape(t["full_text"])
        if text.startswith(("RT @", "@")) or not own_thread(t) or (pid in gone and pid not in rows):
            continue
        if pid in rows and rows[pid]["text_complete"] == "true":
            continue
        created = datetime.strptime(t["created_at"], "%a %b %d %H:%M:%S %z %Y").astimezone(timezone.utc)
        ents, quoted, kind = t.get("entities") or {}, "", "post"
        complete = not re.search(r"…\s*https://t\.co/\w+\s*$", text)
        urls = list(ents.get("urls") or [])
        gap = lambda n: abs((datetime.fromisoformat(n[0].replace("Z", "+00:00")) - created).total_seconds())
        near = min(by_start.get(squash(text), []), key=gap, default=None)
        if near and gap(near) < 300:
            text, complete = near[1], True
            urls += [{"url": u.get("shortUrl"), "expanded_url": u.get("expandedUrl")} for u in near[2]]
        for u in urls:
            short, long = u.get("url"), u.get("expanded_url") or ""
            if not short:
                continue
            if re.search(r"(x|twitter)\.com/\w+/status/\d+", long) and text.rstrip().endswith(short):
                quoted, long = long, ""
            art = re.search(r"/i/article/(\d+)", long)
            if art and text.strip() == short:
                long, kind = titles.get(art[1], long), "article"
            text = text.replace(short, long)
        for m in ents.get("media") or []:
            text = text.replace(m["url"], "")
        text = text.strip()
        if pid in rows:
            if complete:
                rows[pid].update(text=text, text_complete="true")
                completed += 1
        else:
            reply = bool(t.get("in_reply_to_status_id_str"))
            rows[pid] = {**dict.fromkeys(COLS, ""),
                "id": pid, "created_at": created.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "kind": ("promo" if PROMO.search(text) else "thread") if reply else kind,
                "url": f"https://x.com/{handle}/status/{pid}", "text": text, "text_complete": str(complete).lower(),
                "quoted_url": quoted, "has_media": str(bool(ents.get("media"))).lower(),
                "likes": num(t.get("favorite_count")), "reposts": num(t.get("retweet_count")),
                "metrics_as_of": datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")}
            added += 1
    save(rows)
    print(f"added {added} posts, completed the text of {completed}")


def block(r, level="##"):
    bits = [r["created_at"][:10]]
    for m in ("impressions", "likes", "bookmarks", "new_follows"):
        if num(r[m]):
            bits.append(f"{num(r[m]):,} {m.replace('_', ' ')}")
    fence = chr(96) * 3
    out = [f"{level} {' · '.join(bits)}", "", r["url"], "", fence + "text", r["text"].replace(fence, "'''"), fence, ""]
    notes = []
    if r["kind"] == "article":
        notes.append("X Article. The newsletter edition is in newsletters/.")
    if r["text_complete"] != "true":
        notes.append("Text is cut short. The full post is at the link.")
    if r["quoted_url"]:
        notes.append(f"Quotes {r['quoted_url']}")
    if r["has_media"] == "true":
        notes.append("Has an image or video.")
    if r["kind"] == "thread":
        notes.append("Part of a thread.")
    return "\n".join(out + ([" ".join(notes), ""] if notes else []))


def render():
    rows = [r for r in load().values() if r["kind"] != "promo"]
    for old in X.glob("20??-??.md"):
        old.unlink()
    months = defaultdict(list)
    for r in rows:
        months[r["created_at"][:7]].append(r)
    for m, rs in months.items():
        rs.sort(key=lambda r: (r["created_at"], int(r["id"])), reverse=True)
        title = datetime.strptime(m, "%Y-%m").strftime("%B %Y")
        (X / f"{m}.md").write_text(f"# X posts, {title}\n\n{len(rs)} posts, newest first.\n\n" + "\n".join(map(block, rs)), encoding="utf-8")
    out = ["# Top X posts", "",
           "The 25 best posts by impressions, bookmarks and new follows. Impressions show reach, bookmarks show "
           "usefulness, and new follows show who wanted more. Full text is below the tables. All posts are in "
           "[posts.csv](posts.csv).", ""]
    union = {}
    for m in ("impressions", "bookmarks", "new_follows"):
        best = sorted((r for r in rows if num(r[m])), key=lambda r: num(r[m]), reverse=True)[:25]
        label = m.replace("_", " ")
        out += [f"## By {label}", "", f"| {label.capitalize()} | Date | Post |", "|---:|---|---|"]
        for r in best:
            union[r["id"]] = r
            first = re.sub(r"\s+", " ", r["text"]).replace("|", "/").replace("[", "(").replace("]", ")")[:100]
            out.append(f"| {num(r[m]):,} | {r['created_at'][:10]} | [{first or '(link or media only)'}]({r['url']}) |")
        out.append("")
    out += ["## Full text", ""]
    out += [block(r, "###") for r in sorted(union.values(), key=lambda r: num(r["impressions"]) or 0, reverse=True)]
    (X / "top-posts.md").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)} posts in {len(months)} months")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("metrics").add_argument("files", nargs="+")
    s.add_parser("archive").add_argument("zip")
    s.add_parser("render")
    a = p.parse_args()
    if a.cmd == "metrics":
        metrics(a.files)
    elif a.cmd == "archive":
        archive(a.zip)
    render()
