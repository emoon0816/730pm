# -*- coding: utf-8 -*-
import json, os, shutil

trivia = {
 "id": "trivia",
 "name": "冷知识",
 "groups": [
  {
   "name": "今天两条",
   "items": [
    {
     "t": "一八九五年今天，十部片子，最长四十九秒，电影就这么开张了",
     "d": "一八九五年十二月二十八日，巴黎卡普辛大道大咖啡馆的印度厅，卢米埃尔兄弟头一回卖票放电影。来了四十来人，有买票的，也有受邀亲友。十部短片，最长四十九秒，最短三十八秒。半年多前他们办过一场不卖票的演示，所以这晚不算世界首映，却被后来的人认作电影这门生意的生日。",
     "u": "https://en.wikipedia.org/wiki/Auguste_and_Louis_Lumi%C3%A8re"
    },
    {
     "t": "一六一二年今天，他在木星边上记下一颗星，那是海王星",
     "d": "一六一二年十二月二十八日夜，伽利略在木星附近画星图，把一颗星点记在纸上，当成不动的那一种。两百三十多年后，人们算出海王星的位置，回头翻他的画，才发现那晚他记下的正是它。那天海王星刚转成逆行，走得极慢，他手里那架望远镜看不出来。二〇〇九年有研究翻他笔记，说他后来其实察觉那颗星挪过地方，只是没往新行星上想。",
     "u": "https://en.wikipedia.org/wiki/Neptune"
    },
    {
     "t": "一九一八年今天，女监里当选议员的第一位女人，出狱后没去坐那个位子",
     "d": "一九一八年十二月二十八日，英国大选点票，康斯坦丝·马克维奇在都柏林圣帕特里克选区当选，成了英国下议院头一位女议员。那天她人在霍洛威女监：前年复活节起义后被判死刑，因是女子改判终身。她代表新芬党，规矩是不进英国议会，出来也没去宣誓。第二年她当上爱尔兰劳动部长，是欧洲第二位女性阁员。",
     "u": "https://en.wikipedia.org/wiki/Constance_Markievicz"
    }
   ]
  },
  {
   "name": "每天四件小事",
   "items": [
    {
     "t": "典故 · 噬脐莫及",
     "d": "《左传·庄公六年》：楚文王伐申，路过邓国。邓祁侯说是外甥，留他设宴。三位外甥请求趁早杀掉楚文王，邓侯不肯，说「人将不食吾余」。三甥说：若不早图，后君噬齐——齐通脐，人咬不到自己的肚脐。后来楚两度伐邓，庄公十六年灭邓。",
     "u": "https://zh.wikisource.org/wiki/%E6%98%A5%E7%A7%8B%E5%B7%A6%E6%B0%8F%E5%82%B3/%E8%8E%8A%E5%85%AC"
    },
    {
     "t": "生僻字 · 捃（jùn）",
     "d": "读 jùn，去声。拾取、收集，异体作「攈」「攟」。捃拾：拾取，收集。捃摭：搜集摘取，也指搜罗材料打击人；《史记》说诸子「往往捃摭春秋之文以著书」。造句：他把散在旧报上的诗一首首捃拾起来，订成薄薄一册。",
     "u": "https://www.zdic.net/hans/%E6%8D%83"
    },
    {
     "t": "罕见成语 · 郢书燕说（yǐng shū yān shuō）",
     "d": "读 yǐng shū yān shuō。郢人夜里给燕相写信，烛火不亮，对举烛的人说了声「举烛」，顺手把这俩字写进信里。燕相却解成「崇尚光明、任用贤能」，燕王大喜，照此治国。比喻穿凿附会、曲解原意。造句：他随口一句，被读出三层深意，全是郢书燕说。",
     "u": "https://www.zdic.net/hans/%E9%83%A2%E4%B9%A6%E7%87%95%E8%AF%B4"
    },
    {
     "t": "哲学概念 · 莫利纽克斯问题（Molyneux's problem）",
     "d": "这是什么：先天盲人靠手摸能分辨球和方块，复明后只用眼看，能立刻认出来吗？故事：一六八八年莫利纽克斯写信问洛克，洛克答不能；二〇一一年对五位复明者的测试，头几天也几乎全靠猜，练过才到八九成。一句能用的：看得见不等于认得，眼和手之间也得现学。",
     "u": "https://plato.stanford.edu/entries/molyneux-problem/"
    }
   ]
  }
 ]
}

for gi, g in enumerate(trivia["groups"]):
    for it in g["items"]:
        print(gi, len(it["d"]), it["t"])

path = "/home/admin/newspaper/data.json"
d = json.load(open(path, encoding="utf-8"))
idx = [i for i, t in enumerate(d["tabs"]) if t.get("id") == "trivia"]
assert len(idx) == 1, idx
bak = "/home/admin/newspaper/data.json.bak-1228-trivia"
if not os.path.exists(bak):
    shutil.copy2(path, bak)
d["tabs"][idx[0]] = trivia
with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("written")
