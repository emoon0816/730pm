import json, io

p = "/home/admin/newspaper/data.json"
with io.open(p, encoding="utf-8") as f:
    d = json.load(f)

thing = {
    "title": "划火柴那声嗤响，靠的是盒侧那层磷皮",
    "kicker": "药头不碰磷，颠一整盒也不会自燃",
    "body": [
        "火柴头上没有磷。真正管点火的磷，刮在火柴盒侧面那条粗糙的褐色磷面上——红磷、三硫化二锑和细玻璃粉，掺胶刷上去；药头里装的是氯酸钾、硫磺和二氧化锰。两样东西分开放，平时怎么颠、怎么挤都不会自己烧起来。只有拿药头贴着那条磷面快划，摩擦生热，微量红磷转成极活泼的白磷，先烧起来，再把药头点着。早年的黄磷火柴正好相反，磷就在头上，一碰就着。",
        "1844年，瑞典化学家帕施把磷从火柴头上挪到盒侧，拿到安全火柴的专利。真正把它做成生意的是延雪平的一对兄弟：1855年，伦德斯特伦兄弟带着货去巴黎世博会，得了奖，领奖的理由是厂里工人不再得磷毒性颌骨坏死。此前白磷火柴便宜好使，可一受热就自燃，做火柴的工人吸进磷蒸气，下巴烂穿。安全火柴起初太贵，直到1868年红磷降价、机器上场，才铺开到全世界。",
        "做火柴是从一根山杨木开始的。山杨木、椴木质软、纹理顺直，锯断、剥皮、旋成薄片，再切成一排排细梗，一根山杨木能出三十七万根梗。梗头先蘸石蜡，火焰才好从药头传到木梗；再蘸药浆——氯酸钾、硫磺、淀粉、玻璃粉调成的稠糊，烘干、理齐、装盒。盒子另用薄木片旋切、糊成，外侧刷磷浆、晾透。泊头火柴厂的老账说，这一整套细算有四十道工序。",
        "好坏一划就知道。旧行业标准 QB 2140-1995 定了硬杠：药头自燃点不低于160℃，一盒里会爆炸、溅火星或滴熔渣的火柴不得超过一支，盒侧的磷面也不能一刮就掉。挑的时候看三处：梗白净顺直、没有木节；药头饱满圆整、不歪不秃；磷面颜色匀、指头一抹不掉粉。划下去是轻轻一声「嗤」，先起一小团蓝火，再转黄，不噼啪炸。",
        "中国这边，1912年沧州泊镇永华火柴公司动工，次年开工，后来成了亚洲最大的泊头火柴厂。打火机普及以后，厂子一年不如一年，2006年最后一批产品出厂，2010年宣布破产，2012年设备拍卖，正好一百年；2009年，泊头火柴制作技艺列进了河北省级非遗。厂子没了，讲究还留在那几道工序里：木梗、排梗、蘸药、刷磷，纸盒侧面一道褐色糙面，刮一下还是那股硫磺味。"
    ],
    "facts": [
        {"k": "原理", "v": "红磷刮在盒侧，药头里没有磷"},
        {"k": "发明", "v": "1844年帕施，磷挪到盒侧"},
        {"k": "木料", "v": "山杨木，一根出三十七万根"},
        {"k": "标准", "v": "药头自燃点不低于160℃"},
        {"k": "老厂", "v": "1912年泊头，2012年拍卖"}
    ],
    "u": "https://zh.wikipedia.org/zh-hans/%E7%81%AB%E6%9F%B4"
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

with io.open(p, encoding="utf-8") as f:
    d2 = json.load(f)
th = [t for t in d2["tabs"] if t.get("id") == "thing"][0]
print("date:", d2["date"], d2["weekday"], d2["issue"])
print("tabs:", len(d2["tabs"]), [t["id"] for t in d2["tabs"]])
print("title:", th["thing"]["title"], len(th["thing"]["title"]))
print("kicker:", th["thing"]["kicker"], len(th["thing"]["kicker"]))
for i, b in enumerate(th["thing"]["body"], 1):
    print("p%d" % i, len(b))
print("facts:", len(th["thing"]["facts"]), [len(x["v"]) for x in th["thing"]["facts"]])
print("u:", th["thing"]["u"])
print("keys:", list(th.keys()))
