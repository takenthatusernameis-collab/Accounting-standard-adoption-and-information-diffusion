import csv, json, hashlib, subprocess, os

os.chdir("/home/runner/work/Accounting-standard-adoption-and-information-diffusion/Accounting-standard-adoption-and-information-diffusion")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def parse_panel(path):
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        rows = list(r)
        cols = r.fieldnames
    return rows, cols

print("=== campaign_state.json ===")
with open("research/campaign_state.json") as f:
    cs = json.load(f)
print(json.dumps(cs, indent=2))

print("\n=== panel_v1.2.csv ===")
rows12, cols12 = parse_panel("research/panel_v1.2.csv")
print("rows:", len(rows12), "cols:", len(cols12))
print("sha256:", sha256("research/panel_v1.2.csv"))
if rows12:
    print("columns:", cols12)
    tc = [r.get("timing_cohort","") for r in rows12]
    print("distinct non-empty timing_cohort:", len(set(x for x in tc if x)))
    print("in_registered_panel true:", sum(1 for r in rows12 if r.get("in_registered_panel")=="true"))
    ta = [r.get("T_A","") for r in rows12]
    print("non-empty T_A:", sum(1 for x in ta if x), "empty:", sum(1 for x in ta if not x))
    fr = [r.get("filing_route","") for r in rows12]
    from collections import Counter
    print("filing_route values:", Counter(fr))
    pv = [r.get("price_venue_set","") for r in rows12]
    print("price_venue_set values:", Counter(pv))

print("\n=== panel_v1.1.csv ===")
rows11, cols11 = parse_panel("research/panel_v1.1.csv")
print("rows:", len(rows11), "cols:", len(cols11))
print("sha256:", sha256("research/panel_v1.1.csv"))
if rows11:
    print("in_registered_panel true:", sum(1 for r in rows11 if r.get("in_registered_panel")=="true"))
    ta = [r.get("T_A","") for r in rows11]
    print("non-empty T_A:", sum(1 for x in ta if x), "empty:", sum(1 for x in ta if not x))

print("\n=== source_ledger.csv ===")
with open("research/source_ledger.csv", newline="") as f:
    r = csv.DictReader(f)
    srows = list(r)
print("data rows:", len(srows))
print("sha256:", sha256("research/source_ledger.csv"))
# numeric max source_id
def sid_num(s):
    import re
    m = re.search(r"(\d+)", s or "")
    return int(m.group(1)) if m else -1
ids = [r.get("source_id","") for r in srows]
print("max numeric source_id:", max(ids, key=sid_num), "->", sid_num(max(ids, key=sid_num)))
print("string sort max:", max(ids))

print("\n=== experiment_ledger.csv ===")
with open("research/experiment_ledger.csv", newline="") as f:
    content = f.read()
# csv parse
import io
rdr = csv.reader(io.StringIO(content))
records = list(rdr)
print("csv records incl header:", len(records))
# count non-blank E-records
erows = [row for row in records if row and row[0].startswith("E-")]
print("non-blank E-records:", len(erows))
# find E-3243 anomaly
for i,row in enumerate(records):
    if row and row[0]=="E-3243":
        print("E-3243 at csv record index", i)
# last sequential E-row in file order
print("last E-row in file order:", erows[-1][0] if erows else None)
print("sha256:", sha256("research/experiment_ledger.csv"))

print("\n=== decision_log.md ===")
with open("research/decision_log.md") as f:
    dlines = f.readlines()
print("physical lines:", len(dlines))
for i,l in enumerate(dlines, 1):
    if "Formal close (Session 3275)" in l:
        print("Formal close (Session 3275) at line", i)
    if l.strip().startswith("D-151") or "## D-151" in l:
        print("D-151 ref at line", i, ":", l.strip()[:80])

print("\n=== results.md (first 5 lines) ===")
with open("research/results.md") as f:
    for i,l in enumerate(f):
        if i<5: print(l.rstrip())