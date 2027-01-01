#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json

PATH = "/home/admin/newspaper/data.json"
with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

trace_and_liu = [
    {
        "t": "单独查了陶昕然：今天没有新剧新综艺官宣，她参与发起的民族人文纪录片刚在优酷、腾讯上线",
        "d": "今天没查到陶昕然的新剧定档或新综艺官宣。她 12 月 27 日发微博说，自己想做的一部民族人文纪录片做了近三年，12 月 28 日优酷全网首播、12 月 30 日腾讯视频上线。待播剧方面，她特别出演的 18 集剧《瓦猫》12 月 1 日在云南石屏开机，倪妮、窦骁领衔；2026 年 4 月她参加的《乘风2026》已播完。",
        "u": "https://www.sina.cn/news/detail/5380728193812495.html"
    },
    {
        "t": "单独查了刘琳：今天没有新剧新综艺官宣，新片《规则弄》刚开机，待播《她们的秘密》《峨眉》",
        "d": "今天没查到刘琳的新剧定档或新综艺官宣。她 12 月 28 日在苏州出席院线电影《规则弄》开机，演既是保护者也是施暴者的亡母方秀丽；该片由徐艺真主演，讲脱口秀演员回老宅接受催眠、困入怪谈空间追查母亲死因。待播剧有闫妮、刘琳、秦海璐领衔的《她们的秘密》（入选腾讯 2027 片单，暂定 2027 年 4 月）和 10 月 18 日官宣全阵容的古装剧《峨眉》（她特别出演）。",
        "u": "https://www.sina.cn/news/detail/5381449381577475.html"
    }
]

for tab in data["tabs"]:
    if tab.get("id") == "ent":
        for g in tab["groups"]:
            if g["name"] == "内娱":
                g["items"] = g["items"][:2] + trace_and_liu

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("patched")
