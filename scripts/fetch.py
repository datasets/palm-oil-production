"""Download FAO's crops and livestock bulk file and keep the rows this dataset uses.
    python3 scripts/fetch.py        (standard library only)

The bulk file is about 34 MB zipped and 545 MB of CSV, so only the rows for our items are kept, unchanged, in
archive/faostat-extract.csv. archive/sources.json records the download's address, size, checksum and date.
"""
import csv, datetime, hashlib, io, json, os, pathlib, tempfile, time, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip"
KEEP = json.loads((ROOT / "scripts" / "items.json").read_text())["keep"]  # [[item code, element code], ...]
keep = {tuple(k) for k in KEEP}

tmp = pathlib.Path(tempfile.mkdtemp()) / "faostat.zip"
for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        with zipfile.ZipFile(tmp):  # a cut-off download is not a zip: try again
            break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
digest = hashlib.sha256(tmp.read_bytes()).hexdigest()
with zipfile.ZipFile(tmp) as z:
    names = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
    if len(names) != 1:
        raise SystemExit(f"fetch: expected one data file in the zip, found {names}")
    info = z.getinfo(names[0])
    reader = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding="utf-8", newline=""))
    head = next(reader)
    i, e = head.index("Item Code"), head.index("Element Code")
    n = 0
    with open(ROOT / "archive" / "faostat-extract.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        for row in reader:
            if (row[i], row[e]) in keep:
                w.writerow(row)
                n += 1
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "faostat-extract.csv", "url": URL, "zipBytes": tmp.stat().st_size, "zipSha256": digest,
                   "fileDate": "%04d-%02d-%02d" % info.date_time[:3], "rowsKept": n, "itemElementCodes": KEEP}]}
(ROOT / "archive" / "sources.json").write_text(json.dumps(meta, indent=1) + "\n")
os.remove(tmp)
print(f"kept {n} rows from a file dated {meta['files'][0]['fileDate']}")
