"""Announce one article to subscribers through Buttondown.

    python notify.py <article>            creates a DRAFT only (nothing is sent)
    python notify.py <article> --send     queues it to send to all confirmed subscribers now

Each article is announced once: sent articles are recorded in notified.txt and refused a second time.
Private articles are always refused.
The API key comes from the BUTTONDOWN_API_KEY environment variable or from a file named
.buttondown_key next to this script (the file is gitignored; never commit a key).
"""
import json, os, re, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).parent
SITE_URL = "https://yhou30-lgtm.github.io/my-cite/"


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\s*\n(.*?)\n---\s*\n", text, re.S)
    meta = {}
    for line in (m.group(1).splitlines() if m else []):
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta


def main():
    args = [a for a in sys.argv[1:] if a != "--send"]
    send = "--send" in sys.argv[1:]
    if len(args) != 1:
        sys.exit("Usage: python notify.py <article-file-name-without-.md> [--send]")
    slug = args[0]
    ledger = ROOT / "notified.txt"
    done = set(ledger.read_text(encoding="utf-8").split()) if ledger.exists() else set()
    if send and slug in done:
        sys.exit(f"{slug} was already announced (listed in notified.txt). Not sending again.")
    path = ROOT / "posts" / f"{slug}.md"
    if not path.exists():
        sys.exit(f"No article at {path}")
    meta = front_matter(path)
    if meta.get("visibility", "").lower() == "private":
        sys.exit("That article is private. Not creating an email.")
    key = os.environ.get("BUTTONDOWN_API_KEY") or (
        (ROOT / ".buttondown_key").read_text().strip() if (ROOT / ".buttondown_key").exists() else "")
    if not key:
        sys.exit("No API key. Set BUTTONDOWN_API_KEY or put the key in site/.buttondown_key")
    title = meta.get("title", slug)
    link = f"{SITE_URL}posts/{slug}/"
    body = f"{meta.get('summary', '')}\n\n[Read the article]({link})\n"
    req = urllib.request.Request(
        "https://api.buttondown.com/v1/emails",
        data=json.dumps({"subject": title, "body": body, "status": "about_to_send" if send else "draft"}).encode(),
        headers={"Authorization": f"Token {key}", "Content-Type": "application/json",
                 "X-Buttondown-Live-Dangerously": "true"})
    try:
        with urllib.request.urlopen(req) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Buttondown refused the request ({e.code}): {e.read().decode()[:400]}")
    if send:
        with open(ledger, "a", encoding="utf-8") as f:
            f.write(slug + "\n")
        print(f"Queued to send: {data.get('subject')} (status: {data.get('status')}). Buttondown sends it within a few minutes.")
    else:
        print(f"Draft created: {data.get('subject')} (status: {data.get('status')}). Review and send it in the Buttondown dashboard.")


if __name__ == "__main__":
    main()
