"""Download FAO's "Temperature change on land" bulk file into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes archive/temperature-change.zip as downloaded (about 3.5 MB; 65 MB of CSV inside) and
archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://bulks-faostat.fao.org/production/Environment_Temperature_change_E_All_Data_(Normalized).zip"

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(5 * attempt)
if body[:2] != b"PK":
    raise SystemExit(f"fetch: {URL}: not a zip file")
(ARCHIVE / "temperature-change.zip").write_bytes(body)
print(f"{URL}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "temperature-change.zip", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
