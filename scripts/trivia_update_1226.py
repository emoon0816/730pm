# -*- coding: utf-8 -*-
import json, io, shutil

trivia = {
 "id": "trivia",
 "name": "冷知识",
 "groups": [
  {
   "name": "今天两条",
   "items": [
    {
     "t": "二〇〇四年今天，断层裂开一千多公里，七小时后浪到了非洲",
     "d": "二〇〇四年今天早上七点五十九分，苏门答腊岛西面海底发生九点一级地震，断层裂开一千多公里。海啸先扑印尼，两小时后到泰国和斯里兰卡，七小时后到了索马里，非洲东岸也死人。浪在深海里不到一米，靠岸能立起九米。十五个国家，二十二万七千八百九十九人死或失踪，一百七十万人没了家。",
     "u": "https://www.noaa.gov/node/10971"
    },
    {
     "t": "一八九八年今天，他们报出「镭」，名字是拉丁文的「光线」",
     "d": "一八九八年今天，居里夫妇向法国科学院递了一份报告：沥青铀矿里还有一种新元素，射线强得吓人。皮埃尔估它比铀强一百万倍，名字叫镭，拉丁文里是「光线」。半年前他们刚报过钋。那会儿他们拿不出纯镭，又熬了四年，煮掉几吨矿渣，才从里面剔出十分之一克氯化镭。皮埃尔写下「镭」字的草稿本，如今还带放射性，调阅得按特别手续。",
     "u": "https://www.historytoday.com/archive/curies-discover-radium"
    },
    {
     "t": "一九六六年今天，洛杉矶开出第一个宽扎节，非洲大陆倒少见",
     "d": "一九六六年今天，洛杉矶的黑人社区头一回过宽扎节，从十二月二十六号过到一月一号。起意的人叫卡伦加，选在瓦茨骚乱之后，想给美国黑人一个不是宗教的节。名字来自斯瓦希里语 matunda ya kwanza，意思是头一批果子。七天一天守一条原则，桌上点七支蜡烛，黑的放中间。有意思的是，非洲大陆上基本没人直接过这个节。",
     "u": "https://en.wikipedia.org/wiki/Kwanzaa"
    }
   ]
  },
  {
   "name": "每天四件小事",
   "items": [
    {
     "t": "典故 · 管宁割席",
     "d": "《世说新语·德行》：管宁、华歆在园里锄菜，见地上一片金子，管宁挥锄跟碰见瓦石一样，华歆捡起来又扔掉。两人又同席读书，有乘轩戴冕的人从门前过，管宁照读，华歆放下书出去看。管宁把席子割开，分开坐：「子非吾友也。」",
     "u": "https://zh.wikisource.org/wiki/世說新語/德行"
    },
    {
     "t": "生僻字 · 耒（lěi）",
     "d": "读 lěi，上声。古代翻土的农具，形如木叉，上有曲柄，下接犁头，是犁的前身；《说文》：「耒，手耕曲木也。」耒耜：古代耕地农具，耒是木柄，耜是铲头。耒耨：犁锄一类农具，也指耕作。造句：老人扶着耒耜下地，一垄一垄慢慢走。",
     "u": "https://www.zdic.net/hans/%E8%80%92"
    },
    {
     "t": "罕见成语 · 象齿焚身（xiàng chǐ fén shēn）",
     "d": "读 xiàng chǐ fén shēn。象因长着值钱的牙而被捕杀，比喻人因财多招祸。《左传·襄公二十四年》：「象有齿以焚其身，贿也。」焚是毁掉，不是真被火烧。近义：怀璧其罪。造句：他囤着几箱旧料不肯出手，倒像应了象齿焚身那句老话。",
     "u": "https://www.zdic.net/hans/%E8%B1%A1%E9%BD%92%E7%84%9A%E8%BA%AB"
    },
    {
     "t": "哲学概念 · 纽科姆悖论（Newcomb's problem）",
     "d": "这是什么：一只不透明盒子里或空或有一百万，由能准确预测你选的预言者事先放好；旁边透明盒子有一千块。你只能选前者，或两只都拿。故事：有人进场前赌咒只拿一只，站到桌前却想，盒子早定好了，多拿一只不亏，于是伸了两只手。一句能用的：难的常不是选项，是你信哪一套账。",
     "u": "https://en.wikipedia.org/wiki/Newcomb%27s_problem"
    }
   ]
  }
 ]
}

for g in trivia["groups"]:
    for it in g["items"]:
        print(len(it["d"]), it["t"])

path = "/home/admin/newspaper/data.json"
d = json.load(open(path, encoding="utf-8"))
idx = [i for i, t in enumerate(d["tabs"]) if t.get("id") == "trivia"]
assert len(idx) == 1, idx
import os
if not os.path.exists("/home/admin/newspaper/data.json.bak-1226-trivia"):
    shutil.copy2(path, "/home/admin/newspaper/data.json.bak-1226-trivia")
d["tabs"][idx[0]] = trivia
with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
print("written")
