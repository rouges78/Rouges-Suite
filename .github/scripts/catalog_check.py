"""Integrity check of the published catalog, run by .github/workflows/catalog-check.yml.

The launcher refuses a catalog that is not signed, but a signed catalog can still point at a package
that was never uploaded, a screenshot that was deleted or a file of another size: users find out
only when an install fails. This finds out first, on every push and once a day:

- catalog.json.sig is a valid Ed25519 signature by one of the keys in catalog-keys.txt;
- the serial grew, when catalog.json changed since the previous commit;
- every package and launcher is an asset of its release, with the same size (and SHA-256, when
  GitHub reports one);
- every icon and screenshot in assets/ exists, with the same size and SHA-256;
- every file in assets/ is used by the catalog or by README.md.

    python3 .github/scripts/catalog_check.py [previous catalog.json]

Needs PyNaCl. GITHUB_TOKEN, when set, raises the API rate limit. Exits 1 with the list of problems.
"""

import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from nacl.exceptions import BadSignatureError
from nacl.signing import VerifyKey

REPO = os.environ.get("GITHUB_REPOSITORY", "rouges78/Rouges-Suite")
ROOT = Path(__file__).resolve().parents[2]
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
RELEASES = f"https://github.com/{REPO}/releases/download/"


def api(path):
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/{path}", headers={"Accept": "application/vnd.github+json"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def release_assets():
    """{(tag, file name): (size, sha256 or None)} for every release."""
    assets, page = {}, 1
    while True:
        batch = api(f"releases?per_page=100&page={page}")
        for rel in batch:
            for a in rel["assets"]:
                digest = a.get("digest") or ""
                assets[(rel["tag_name"], a["name"])] = (a["size"], digest[7:] if digest.startswith("sha256:") else None)
        if len(batch) < 100:
            return assets
        page += 1


def check_signature(text, problems):
    keys = [l.strip() for l in (ROOT / ".github" / "catalog-keys.txt").read_text().splitlines() if l.strip() and not l.startswith("#")]
    signature = bytes.fromhex((ROOT / "catalog.json.sig").read_text().strip())
    for key in keys:
        try:
            VerifyKey(bytes.fromhex(key)).verify(text, signature)
            return
        except BadSignatureError:
            pass
    problems.append("catalog.json.sig: not a valid signature of catalog.json by any key in .github/catalog-keys.txt")


def files(catalog):
    """Every downloadable file the catalog names, as (where, {url, size, sha256})."""
    if catalog.get("launcher"):
        yield "launcher", catalog["launcher"]
    for r in catalog.get("launcher_releases", []):
        yield f"launcher {r.get('version')}", r
    for app in catalog["apps"]:
        if app.get("package"):
            yield f"{app['id']} package", app["package"]
        if app.get("icon_svg"):
            yield f"{app['id']} icon", app["icon_svg"]
        for i, shot in enumerate(app.get("screenshots", []), 1):
            yield f"{app['id']} screenshot {i}", shot


def main():
    problems = []
    text = (ROOT / "catalog.json").read_bytes()
    catalog = json.loads(text)
    check_signature(text, problems)

    if len(sys.argv) > 1 and Path(sys.argv[1]).is_file():
        previous = Path(sys.argv[1]).read_bytes()
        if previous != text and json.loads(previous).get("serial", 0) >= catalog.get("serial", 0):
            problems.append(f"serial {catalog.get('serial')} did not grow from {json.loads(previous).get('serial')}")

    released = release_assets()
    used = set()
    for where, f in files(catalog):
        url = f.get("url", "")
        if url.startswith(RAW):
            path = urllib.parse.unquote(url[len(RAW):])
            used.add(path)
            local = ROOT / path
            if not local.is_file():
                problems.append(f"{where}: {path} is missing")
                continue
            data = local.read_bytes()
            if len(data) != f.get("size") or hashlib.sha256(data).hexdigest() != f.get("sha256"):
                problems.append(f"{where}: {path} is not the file the catalog describes (size or SHA-256)")
        elif url.startswith(RELEASES):
            tag, _, name = urllib.parse.unquote(url[len(RELEASES):]).partition("/")
            found = released.get((tag, name))
            if not found:
                problems.append(f"{where}: {tag}/{name} is not a release asset")
            elif found[0] != f.get("size"):
                problems.append(f"{where}: {tag}/{name} is {found[0]} bytes, the catalog says {f.get('size')}")
            elif found[1] and found[1] != f.get("sha256"):
                problems.append(f"{where}: {tag}/{name} has a different SHA-256 than the catalog")
        else:
            problems.append(f"{where}: {url} is neither in this repository nor in its releases")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for local in sorted((ROOT / "assets").rglob("*")):
        path = local.relative_to(ROOT).as_posix()
        if local.is_file() and path not in used and path not in readme:
            problems.append(f"{path} is used neither by the catalog nor by README.md")

    count = sum(1 for _ in files(catalog))
    if problems:
        print(f"## Catalog check: {len(problems)} problems\n")
        print("\n".join(f"- {p}" for p in problems))
        sys.exit(1)
    print(f"## Catalog check: all good\n\nSerial {catalog.get('serial')}, {len(catalog['apps'])} apps, {count} files checked.")


if __name__ == "__main__":
    main()
