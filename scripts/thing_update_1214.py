import json, io

p = "/home/admin/newspaper/data.json"
with io.open(p, encoding="utf-8") as f:
    d = json.load(f)

thing = {
    "title": "一头火炉一头板凳，剃头匠挑着走街",
    "kicker": "他不吆喝，拿一把铁镊子喊人",
    "body": [
        "冬天早上，胡同里嗡的一声长响，不是知了，是剃头匠来了。他肩上一根扁担，两头各挂一件家什：一头是红漆小方凳，凳腿之间塞着三个抽屉，装着刀、剪、篦子、围布；另一头是个木圆笼，笼里蹲一具炭炉，炉上坐一盆水，水面一直温着。歇后语「剃头挑子一头热」，说的就是这副担子——热只热一头，凉的那头才是给人坐的。",
        "这担子最初不是做生意的行头，是官差的装备。1645年清廷下剃发令，限旬日剃完，多尔衮命包衣三旗的剃头匠在正阳门、东四这些要路口搭棚，见留发的就按着剃。挑子上竖的那根旗杆、顶上那只刁斗，挂的是剃发圣旨的替身，象征衙门特权。等剃发成了习俗，官办才慢慢转成私营，河北宝坻一带的农民挑着它进城谋生；从清初到民国初年，北京城里干这行的多是宝坻人，祖师爷供的是罗祖。",
        "他不吆喝。手里那把「唤头」，是一根三十多厘米长的铁条对折成的叉子，两尖相对，另配一根十五厘米的铁棍。左手捏住叉柄，右手把铁棍从两片中间往尖上飞快一挑，铁片颤起来，嗡嗡的余音能传出半条街。这响器还有规矩：过庙不鸣，怕惊了神；过桥不鸣，怕惊了龙王；遇见同行也不鸣，生意有个先来后到。挑子停稳，先舀热水把头发泡软，刀在杆头那条鐾刀布上来回蹭几下，才肯落到头皮上。",
        "挑子也分几种：走街串巷的下街挑子，守在后门桥、银锭桥的桥头挑子，还有用席子搭起来的剃头棚。手上功夫讲究「十六绝」——梳、编、剃、刮、捏、拿、捶、按、掏、剪、剔、染、接、活、舒、补，剃完头还替你掏耳朵、捏肩、正骨，客人躺在腿上就睡过去，老画里管这叫「剃头放睡」。手艺好坏一眼能看出来：刀要快，手要稳，一整套下来脸上摸不到半根茬。",
        "民国以后男人剪了辫子，留起分头、背头，理发店一间间开起来，剃头匠改口叫理发师，担子搁下就再没挑起来。如今能见到的整副挑子多半在博物馆的玻璃柜里，首都博物馆就藏着一副；街头还有拎着布包给老人理发的，铜盆和炭炉早就不带了，唤头也只剩个说法。"
    ],
    "facts": [
        {"k": "起家", "v": "1645年剃发令，原本是官办"},
        {"k": "两端", "v": "一头炭炉铜盆，一头红漆坐凳"},
        {"k": "响器", "v": "唤头，铁条一挑嗡嗡作响"},
        {"k": "规矩", "v": "过庙、过桥、遇同行不鸣"},
        {"k": "后来", "v": "剪辫后改称理发师，进了博物馆"}
    ],
    "u": "https://xinwen.bjd.com.cn/content/s62568559e4b0a555c6b534d0.html"
}

found = False
for t in d["tabs"]:
    if t.get("id") == "thing":
        t["thing"] = thing
        t["name"] = "每日识物"
        found = True
if not found:
    raise SystemExit("thing tab not found")

with io.open(p, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)

# self-check
with io.open(p, encoding="utf-8") as f:
    d2 = json.load(f)
th = [t for t in d2["tabs"] if t.get("id") == "thing"][0]
print("date:", d2["date"], d2["weekday"], d2["issue"])
print("tabs:", [t["id"] for t in d2["tabs"]])
print("title:", th["thing"]["title"], len(th["thing"]["title"]))
print("kicker:", th["thing"]["kicker"], len(th["thing"]["kicker"]))
for i, b in enumerate(th["thing"]["body"], 1):
    print("p%d" % i, len(b))
print("facts:", len(th["thing"]["facts"]))
print("u:", th["thing"]["u"])
print("keys:", list(th.keys()))
