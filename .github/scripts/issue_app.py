"""The app id of a problem report: its "### App" section (issue form .github/ISSUE_TEMPLATE/bug.yml)
matched against catalog.json, by name ("Rouges-FTP", "FTP") or id ("ftp"); "launcher" for the
launcher. Reads the issue text from BODY and prints the id, or nothing.
"""

import json
import os
import re


def app_id(body, catalog):
    m = re.search(r"^### App\s*\n+(.+?)\s*$", body or "", re.M)
    if not m:
        return ""
    words = re.sub(r"\bv?\d+(\.\d+)+\b", "", m.group(1)).strip().lower()
    words = re.sub(r"^rouges[-\s]?", "", words).strip()
    if words in ("launcher", "rougeslauncher"):
        return "launcher"
    for app in catalog.get("apps", []):
        if words in (app["id"].lower(), app.get("name", "").lower()) or words in [p.lower() for p in app.get("previous_ids", [])]:
            return app["id"]
    return ""


if __name__ == "__main__":
    with open("catalog.json", encoding="utf-8") as f:
        print(app_id(os.environ.get("BODY", ""), json.load(f)))
