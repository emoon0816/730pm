import json, os

a = json.load(open('/home/admin/newspaper/data.json.bak-1230-tech', encoding='utf-8'))
b = json.load(open('/home/admin/newspaper/data.json', encoding='utf-8'))
print("date:", b["date"], b["weekday"], b["issue"])
for x, y in zip(a["tabs"], b["tabs"]):
    print(x["id"], "unchanged" if x == y else "CHANGED")
for tid in ("tech", "science", "ent"):
    tab = [t for t in b["tabs"] if t["id"] == tid][0]
    for g in tab["groups"]:
        print(tid, g["name"], len(g["items"]))
        for it in g["items"]:
            assert it["t"] and it["d"] and "u" in it, it
            print("   -", len(it["t"]), it["u"][:80])
print("top keys same:", list(a.keys()) == list(b.keys()))
print("bytes:", os.path.getsize('/home/admin/newspaper/data.json'))
