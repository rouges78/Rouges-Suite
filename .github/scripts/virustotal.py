"""VirusTotal scan of the files of one release of this repository.

    python3 .github/scripts/virustotal.py <tag>

For each asset of the release: the report VirusTotal already has for its SHA-256, otherwise the file
is uploaded and its analysis awaited. The release text gets a "VirusTotal" section with the result
and the link of every report (replaced on a new run); with more than ALARM engines flagging a file, an
issue is opened, so the developer hears of a false positive before the users do.

VT_API_KEY is a free VirusTotal key (public API: 4 requests a minute, hence the pauses). GH_TOKEN and
GITHUB_REPOSITORY are given by the workflow; the gh command line does the GitHub side.
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid

API = "https://www.virustotal.com/api/v3"
KEY = os.environ.get("VT_API_KEY", "")
REPO = os.environ.get("GITHUB_REPOSITORY", "rouges78/Rouges-Suite")
ALARM = 2  # more engines than this flagging a file open an issue
PAUSE = 16  # seconds between calls: the public API allows 4 a minute
BEGIN, END = "<!-- virustotal -->", "<!-- /virustotal -->"


def vt(method, path, body=None, headers=None, url=None):
    """One VirusTotal call: the JSON answer, or None for 404."""
    time.sleep(PAUSE)
    req = urllib.request.Request(url or API + path, data=body, method=method, headers={"x-apikey": KEY, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def upload(path, name):
    """Uploads a file (through an upload address above 32 MB) and returns the analysis id."""
    boundary = uuid.uuid4().hex
    with open(path, "rb") as f:
        data = f.read()
    body = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode() + data + f"\r\n--{boundary}--\r\n".encode()
    url = vt("GET", "/files/upload_url")["data"] if len(data) > 32_000_000 else None
    answer = vt("POST", "/files", body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}, url)
    return answer["data"]["id"]


def stats(path, name, sha256):
    """The engine counts of the file's report: {"malicious": n, "suspicious": n, ...}."""
    known = vt("GET", f"/files/{sha256}")
    if known:
        return known["data"]["attributes"]["last_analysis_stats"]
    analysis = upload(path, name)
    for _ in range(40):  # up to about 20 minutes
        a = vt("GET", f"/analyses/{analysis}")["data"]["attributes"]
        if a["status"] == "completed":
            return a["stats"]
        time.sleep(15)
    raise RuntimeError(f"{name}: the analysis did not finish")


def gh(*args):
    return subprocess.run(["gh", *args, "--repo", REPO], check=True, capture_output=True, text=True).stdout


def main():
    tag = sys.argv[1]
    if not KEY:
        print("VT_API_KEY is not set: nothing scanned (Settings > Secrets and variables > Actions).")
        return
    release = json.loads(gh("release", "view", tag, "--json", "assets,body,url"))
    rows, alarms = [], []
    with tempfile.TemporaryDirectory() as tmp:
        gh("release", "download", tag, "--dir", tmp)
        for asset in release["assets"]:
            name = asset["name"]
            path = os.path.join(tmp, name)
            with open(path, "rb") as f:
                sha256 = hashlib.sha256(f.read()).hexdigest()
            s = stats(path, name, sha256)
            flagged = s.get("malicious", 0) + s.get("suspicious", 0)
            total = sum(v for k, v in s.items() if k in ("malicious", "suspicious", "undetected", "harmless"))
            link = f"https://www.virustotal.com/gui/file/{sha256}"
            rows.append(f"| [{name}]({link}) | {flagged} / {total} | `{sha256}` |")
            print(f"{name}: {flagged}/{total} {link}")
            if s.get("malicious", 0) > ALARM:
                alarms.append(f"- [{name}]({link}): {s.get('malicious', 0)} engines say malicious, {s.get('suspicious', 0)} suspicious")

    section = "\n".join([BEGIN, "### VirusTotal", "", "| File | Engines flagging it | SHA-256 |", "|---|--:|---|", *rows, END])
    body = release["body"] or ""
    if BEGIN in body and END in body:
        body = body[: body.index(BEGIN)] + section + body[body.index(END) + len(END) :]
    else:
        body = body.rstrip() + "\n\n" + section
    gh("release", "edit", tag, "--notes", body)

    title = f"VirusTotal: {tag} flagged"
    already = json.loads(gh("issue", "list", "--state", "open", "--search", f'"{title}" in:title', "--json", "title"))
    if alarms and not any(i["title"] == title for i in already):
        text = "\n".join(
            [f"VirusTotal flags files of [{tag}]({release['url']}):", "", *alarms, "",
             "Likely a false positive of an unsigned build: check the reports, then ask the vendors to review them."]
        )
        gh("issue", "create", "--title", title, "--body", text)


if __name__ == "__main__":
    main()
