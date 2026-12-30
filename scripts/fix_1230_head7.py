import json

P = "data.json"
d = json.load(open(P, encoding="utf-8"))
h = [t for t in d["tabs"] if t["id"] == "head"][0]["groups"][0]["items"]
h[0]["d"] = h[0]["d"].replace("。谷歌没有说明被窃代码的范围，也没有说明攻击是否仍在继续。", "。")
h[4]["d"] = h[4]["d"].replace("，是一股「与人类截然不同的力量」", "")
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
d = json.load(open(P, encoding="utf-8"))
h = [t for t in d["tabs"] if t["id"] == "head"][0]["groups"][0]["items"]
for it in h:
    print(len(it["d"]), it["t"][:40])
print("lead", len(d["lead"]["body"]))
print("oil", d["oil"])
print("politics n", len([t for t in d["tabs"] if t["id"] == "politics"][0]["groups"][0]["items"]))
