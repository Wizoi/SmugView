#!/usr/bin/env python3
"""App Store listing through the App Store Connect API (used by .github/workflows/ios-store-listing.yml).

  asc_listing.py inspect   prints the app, its versions and their states, the en-US text lengths and the screenshot sets. Changes nothing.
  asc_listing.py apply     writes iosApp/store/en-US/*.txt (description, keywords, promotional text on the editable version; name and subtitle on
                           the app info) and replaces the screenshots with iosApp/store/screenshots/{iphone,ipad}/*.jpg.

Environment: ASC_KEY_ID, ASC_ISSUER_ID, ASC_KEY_P8 (base64 of the .p8), BUNDLE_ID (default com.smugview.app), VERSION_STRING (optional),
IPHONE_TYPE and IPAD_TYPE (screenshot display types), TEXT_ONLY=1 (skip the screenshots). Secrets are never printed.
"""
import base64, hashlib, json, os, sys, time, urllib.error, urllib.request
import jwt  # PyJWT + cryptography

API = "https://api.appstoreconnect.apple.com"
KEY_ID, ISSUER = os.environ["ASC_KEY_ID"], os.environ["ASC_ISSUER_ID"]
KEY = base64.b64decode(os.environ["ASC_KEY_P8"]).decode()
BUNDLE = os.environ.get("BUNDLE_ID", "com.smugview.app")
EDITABLE = {"PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED", "METADATA_REJECTED", "INVALID_BINARY"}
STORE = "iosApp/store/"


def token():
    now = int(time.time())
    return jwt.encode({"iss": ISSUER, "iat": now, "exp": now + 900, "aud": "appstoreconnect-v1"}, KEY, algorithm="ES256", headers={"kid": KEY_ID})


def call(method, path, body=None, url=None, headers=None, data=None, ok404=False):
    req = urllib.request.Request(url or API + path, method=method)
    req.add_header("Authorization", "Bearer " + token())
    if body is not None:
        data = json.dumps(body).encode()
        req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, data=data, timeout=120) as r:
            raw = r.read()
            return json.loads(raw) if raw and r.headers.get("Content-Type", "").startswith("application/json") else {}
    except urllib.error.HTTPError as e:
        text = e.read().decode(errors="replace")[:1500]
        if ok404 and e.code == 404:
            return {}
        print(f"::error title=ASC {method} {path} -> {e.code}::{text}")
        raise SystemExit(1)


def items(path):
    return call("GET", path).get("data", [])


def read(name):
    return open(STORE + "en-US/" + name, encoding="utf-8").read().strip()


def app_id():
    d = items(f"/v1/apps?filter[bundleId]={BUNDLE}")
    if not d:
        raise SystemExit("::error::no app with bundle id " + BUNDLE)
    return d[0]["id"]


def builds(aid):
    r = call("GET", f"/v1/builds?filter[app]={aid}&sort=-uploadedDate&limit=10&include=preReleaseVersion")
    pre = {i["id"]: i["attributes"]["version"] for i in r.get("included", []) if i["type"] == "preReleaseVersions"}
    for b in r.get("data", []):
        a = b["attributes"]
        pid = ((b.get("relationships", {}).get("preReleaseVersion") or {}).get("data") or {}).get("id")
        print("build", pre.get(pid), "(" + str(a["version"]) + ")", a["processingState"], "uploaded", a.get("uploadedDate"), "expired" if a.get("expired") else "")


def inspect(aid):
    print("app", aid)
    builds(aid)
    for v in items(f"/v1/apps/{aid}/appStoreVersions?limit=20"):
        a = v["attributes"]
        print("version", a["versionString"], a["platform"], a["appStoreState"], v["id"])
        b = call("GET", f"/v1/appStoreVersions/{v['id']}/build", ok404=True).get("data")
        print("  build:", (b or {}).get("attributes", {}).get("version"), (b or {}).get("attributes", {}).get("processingState"))
        for loc in items(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations"):
            la = loc["attributes"]
            print("  loc", la["locale"], {k: len(la.get(k) or "") for k in ("description", "keywords", "promotionalText", "whatsNew")}, "keywords:", la.get("keywords"), "| promo:", la.get("promotionalText"), "| whatsNew:", (la.get("whatsNew") or "")[:80])
            for s in items(f"/v1/appStoreVersionLocalizations/{loc['id']}/appScreenshotSets"):
                shots = items(f"/v1/appScreenshotSets/{s['id']}/appScreenshots")
                dims = [(x["attributes"].get("imageAsset") or {}).get("width") for x in shots]
                print("    set", s["attributes"]["screenshotDisplayType"], len(shots), "shots, widths", dims)
    for info in items(f"/v1/apps/{aid}/appInfos"):
        print("appInfo", info["id"], info["attributes"].get("appStoreState"), info["attributes"].get("state"))
        for loc in items(f"/v1/appInfos/{info['id']}/appInfoLocalizations"):
            la = loc["attributes"]
            print("  loc", la["locale"], "name:", la.get("name"), "| subtitle:", la.get("subtitle"))


def upload_screenshot(set_id, path):
    data = open(path, "rb").read()
    made = call("POST", "/v1/appScreenshots", {"data": {"type": "appScreenshots", "attributes": {"fileName": os.path.basename(path), "fileSize": len(data)},
                "relationships": {"appScreenshotSet": {"data": {"type": "appScreenshotSets", "id": set_id}}}}})["data"]
    for op in made["attributes"]["uploadOperations"]:
        chunk = data[op["offset"]: op["offset"] + op["length"]]
        hdrs = {h["name"]: h["value"] for h in op["requestHeaders"]}
        req = urllib.request.Request(op["url"], data=chunk, method=op["method"], headers=hdrs)
        urllib.request.urlopen(req, timeout=300).read()
    call("PATCH", f"/v1/appScreenshots/{made['id']}", {"data": {"type": "appScreenshots", "id": made["id"],
         "attributes": {"uploaded": True, "sourceFileChecksum": hashlib.md5(data).hexdigest()}}})
    return made["id"]


def replace_screenshots(loc_id, display_type, folder):
    files = sorted(f for f in os.listdir(folder) if f.endswith((".jpg", ".png")))
    sets = {s["attributes"]["screenshotDisplayType"]: s for s in items(f"/v1/appStoreVersionLocalizations/{loc_id}/appScreenshotSets")}
    s = sets.get(display_type)
    if s is None:
        s = call("POST", "/v1/appScreenshotSets", {"data": {"type": "appScreenshotSets", "attributes": {"screenshotDisplayType": display_type},
                 "relationships": {"appStoreVersionLocalization": {"data": {"type": "appStoreVersionLocalizations", "id": loc_id}}}}})["data"]
    for old in items(f"/v1/appScreenshotSets/{s['id']}/appScreenshots"):
        call("DELETE", f"/v1/appScreenshots/{old['id']}")
    ids = []
    for f in files:
        ids.append(upload_screenshot(s["id"], os.path.join(folder, f)))
        print("  uploaded", display_type, f)
    call("PATCH", f"/v1/appScreenshotSets/{s['id']}/relationships/appScreenshots", {"data": [{"type": "appScreenshots", "id": i} for i in ids]})
    for i in ids:  # wait until Apple has processed them
        for _ in range(30):
            st = call("GET", f"/v1/appScreenshots/{i}")["data"]["attributes"].get("assetDeliveryState", {}).get("state")
            if st in ("COMPLETE", "FAILED"):
                break
            time.sleep(4)
        print("   ", i, st)


def apply(aid):
    want = os.environ.get("VERSION_STRING", "")
    versions = [v for v in items(f"/v1/apps/{aid}/appStoreVersions?limit=20") if v["attributes"]["platform"] == "IOS"]
    cand = [v for v in versions if v["attributes"]["appStoreState"] in EDITABLE and (not want or v["attributes"]["versionString"] == want)]
    if not cand:
        print("::error title=no editable version::", [(v["attributes"]["versionString"], v["attributes"]["appStoreState"]) for v in versions])
        raise SystemExit(1)
    v = cand[0]
    print("editing version", v["attributes"]["versionString"], v["attributes"]["appStoreState"])
    loc = next(l for l in items(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations") if l["attributes"]["locale"] == "en-US")
    call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": loc["id"], "attributes": {
        "description": read("description.txt"), "keywords": read("keywords.txt"), "promotionalText": read("promotional_text.txt")}}})
    print("text written (description, keywords, promotional text)")
    infos = items(f"/v1/apps/{aid}/appInfos")
    info = next((i for i in infos if i["attributes"].get("appStoreState") in EDITABLE), infos[0])
    iloc = next(l for l in items(f"/v1/appInfos/{info['id']}/appInfoLocalizations") if l["attributes"]["locale"] == "en-US")
    call("PATCH", f"/v1/appInfoLocalizations/{iloc['id']}", {"data": {"type": "appInfoLocalizations", "id": iloc["id"], "attributes": {
        "name": read("name.txt"), "subtitle": read("subtitle.txt")}}})
    print("name and subtitle written")
    if os.environ.get("TEXT_ONLY") == "1":
        return
    replace_screenshots(loc["id"], os.environ["IPHONE_TYPE"], STORE + "screenshots/iphone")
    replace_screenshots(loc["id"], os.environ["IPAD_TYPE"], STORE + "screenshots/ipad")


def attach(aid):
    """Attaches the newest processed (VALID) build of VERSION_STRING to that editable version. Does not submit anything."""
    want = os.environ["VERSION_STRING"]
    v = next((x for x in items(f"/v1/apps/{aid}/appStoreVersions?limit=20")
              if x["attributes"]["versionString"] == want and x["attributes"]["appStoreState"] in EDITABLE), None)
    if v is None:
        raise SystemExit(f"::error::no editable version {want}")
    r = call("GET", f"/v1/builds?filter[app]={aid}&filter[preReleaseVersion.version]={want}&sort=-uploadedDate&limit=10")
    ok = [b for b in r.get("data", []) if b["attributes"]["processingState"] == "VALID" and not b["attributes"].get("expired")]
    print("builds for", want, [(b["attributes"]["version"], b["attributes"]["processingState"]) for b in r.get("data", [])])
    if not ok:
        raise SystemExit("::error title=no processed build yet::wait for Apple to finish processing, then run again")
    b = ok[0]
    call("PATCH", f"/v1/appStoreVersions/{v['id']}/relationships/build", {"data": {"type": "builds", "id": b["id"]}})
    print("attached build", b["attributes"]["version"], "to version", want)


def testers(aid):
    """Removes every tester from the EXTERNAL TestFlight groups and turns their public links off. Internal groups are left alone.
    The groups themselves stay (empty), so they can be filled again later. Tester emails are never printed, only counts."""
    for g in items(f"/v1/apps/{aid}/betaGroups?limit=50"):
        a = g["attributes"]
        if a.get("isInternalGroup"):
            print("internal group kept:", a["name"])
            continue
        if a.get("publicLinkEnabled"):
            call("PATCH", f"/v1/betaGroups/{g['id']}", {"data": {"type": "betaGroups", "id": g["id"], "attributes": {"publicLinkEnabled": False}}})
            print("public link turned off:", a["name"])
        removed, seen = 0, set()
        while True:
            batch = items(f"/v1/betaGroups/{g['id']}/betaTesters?limit=50")
            if not batch or {t["id"] for t in batch} <= seen:  # empty, or the delete did not take (stop rather than loop)
                break
            seen |= {t["id"] for t in batch}
            call("DELETE", f"/v1/betaGroups/{g['id']}/relationships/betaTesters", {"data": [{"type": "betaTesters", "id": t["id"]} for t in batch]})
            removed += len(batch)
        print("external group emptied:", a["name"], "testers removed:", removed)


def submit(aid):
    """Submits the editable version VERSION_STRING for App Review, with the build already attached (see attach). Writes What's New from
    iosApp/store/en-US/whats_new.txt when that file exists. Refuses when no build is attached."""
    want = os.environ["VERSION_STRING"]
    v = next((x for x in items(f"/v1/apps/{aid}/appStoreVersions?limit=20")
              if x["attributes"]["versionString"] == want and x["attributes"]["appStoreState"] in EDITABLE), None)
    if v is None:
        raise SystemExit(f"::error::no editable version {want}")
    b = call("GET", f"/v1/appStoreVersions/{v['id']}/build", ok404=True).get("data")
    if not b:
        raise SystemExit(f"::error title=no build::version {want} has no build attached; run attach first")
    print("version", want, v["attributes"]["appStoreState"], "build", b["attributes"]["version"], "release type", v["attributes"].get("releaseType"))
    if b["attributes"].get("usesNonExemptEncryption") is None:
        # Info.plist says ITSAppUsesNonExemptEncryption = false (only the OS's HTTPS); a build that still asks gets the same answer here.
        call("PATCH", f"/v1/builds/{b['id']}", {"data": {"type": "builds", "id": b["id"], "attributes": {"usesNonExemptEncryption": False}}})
        print("export compliance answered: no non-exempt encryption")
    if os.path.exists(STORE + "en-US/whats_new.txt"):
        loc = next(l for l in items(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations") if l["attributes"]["locale"] == "en-US")
        call("PATCH", f"/v1/appStoreVersionLocalizations/{loc['id']}", {"data": {"type": "appStoreVersionLocalizations", "id": loc["id"],
             "attributes": {"whatsNew": read("whats_new.txt")}}})
        print("what's new written")
    open_subs = items(f"/v1/reviewSubmissions?filter[app]={aid}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW&limit=5")
    sub = open_subs[0] if open_subs else call("POST", "/v1/reviewSubmissions", {"data": {"type": "reviewSubmissions", "attributes": {"platform": "IOS"},
                                                "relationships": {"app": {"data": {"type": "apps", "id": aid}}}}})["data"]
    present = {((i.get("relationships", {}).get("appStoreVersion") or {}).get("data") or {}).get("id")
               for i in items(f"/v1/reviewSubmissions/{sub['id']}/items?include=appStoreVersion")}
    if v["id"] not in present:
        call("POST", "/v1/reviewSubmissionItems", {"data": {"type": "reviewSubmissionItems", "relationships": {
            "reviewSubmission": {"data": {"type": "reviewSubmissions", "id": sub["id"]}},
            "appStoreVersion": {"data": {"type": "appStoreVersions", "id": v["id"]}}}}})
    done = call("PATCH", f"/v1/reviewSubmissions/{sub['id']}", {"data": {"type": "reviewSubmissions", "id": sub["id"], "attributes": {"submitted": True}}})
    print("::notice title=Submitted for App Review::version", want, "build", b["attributes"]["version"], "state", done["data"]["attributes"].get("state"))


if __name__ == "__main__":
    # MODE may name several steps, comma separated, run in order (e.g. testers,submit).
    modes = (sys.argv[1] if len(sys.argv) > 1 else "inspect").split(",")
    aid = app_id()
    for mode in modes:
        print("==", mode)
        {"inspect": inspect, "apply": apply, "attach": attach, "testers": testers, "submit": submit}[mode.strip()](aid)
