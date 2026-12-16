import json

PATH = '/home/admin/newspaper/data.json'

today_group = [
    {
        "t": "一九二〇年今天，黄土埋掉一个村子，挪威的峡湾也晃了",
        "d": "1920年12月16日晚七点零五分，宁夏海原一带发生约7.9级地震，极震区烈度到最高的十二度。震中一带的黄土滑坡把西吉县苏家河村整个埋掉，河道被堵，有的改了道。后来核定的死亡人数在二十五万八千到二十七万三千之间，余震拖了三年。挪威西部的两个湖、三个峡湾，水面也跟着晃了一阵。",
        "u": "https://en.wikipedia.org/wiki/Haiyuan_earthquake",
    },
    {
        "t": "被出版社拒过几回的兔子，她自己掏钱印了二百五十本",
        "d": "1901年12月16日，被好几家出版社拒绝后，比阿特丽克斯·波特决定自己出钱印《彼得兔的故事》，第一批二百五十本。她坚持做小开本、配黑白插图，说「小兔子买不起六先令一本的书」。书在亲友间送了一轮，两周内就卖到要加印；第二年，沃恩出版社才接手，改印彩色版。",
        "u": "https://www.vam.ac.uk/articles/peter-rabbit-the-tale-of-the-tale",
    },
]

four = [
    {
        "t": "典故 · 佝偻承蜩",
        "d": "《庄子·达生》：孔子在林中见驼背老人用竿粘蝉，像随手捡起来一样。老人说自己练了五六个月，竿头叠两颗丸子不掉才少失手，叠到五颗就像捡；身子像树桩，手臂像枯枝，眼里只有蝉翼。孔子回头对弟子说：用志不分，乃凝于神。造句：他把手机搁到隔壁，才看进去两页书。",
        "u": "https://zh.wikisource.org/wiki/%E8%8E%8A%E5%AD%90/%E9%81%94%E7%94%9F",
    },
    {
        "t": "生僻字 · 醵（jù）",
        "d": "读 jù，去声。本义是大家凑钱一起喝酒，《说文》释为「会饮酒也」，《礼记》注说「合钱饮酒为醵」；引申为聚集、凑钱。醵金：众人凑钱，如「醵金为敛」；醵资：凑集资金。造句：老同事凑了份醵金，给退休的老张买了张按摩椅。",
        "u": "https://www.zdic.net/hans/%E9%86%B5",
    },
    {
        "t": "罕见成语 · 青蝇吊客（qīng yíng diào kè）",
        "d": "读 qīng yíng diào kè。死后只有青蝇来吊唁，比喻生前没有知心朋友。《三国志·吴书·虞翻传》裴松之注引《虞翻别传》，虞翻被流放交州，说自己生无可与语，死以青蝇为吊客。造句：他终身不肯逢迎，晚年门前冷落，几乎应了青蝇吊客四字。",
        "u": "https://www.zdic.net/hans/%E9%9D%92%E8%9D%87%E5%90%8A%E5%AE%A2",
    },
    {
        "t": "哲学概念 · 林迪效应（Lindy effect）",
        "d": "这是什么：不会过期的东西，已经活了多久，预期还能再活多久也差不多。故事：名字来自纽约的 Lindy 熟食店，演员们在那儿聊哪档节目撑得住；1964年戈尔茨曼写下「林迪定律」，塔勒布后来说：一本印了四十年的书，还能再印四十年。一句能用的：挑老书、老店、老办法，先看它撑了多少年。",
        "u": "https://en.wikipedia.org/wiki/Lindy_effect",
    },
]

for it in today_group:
    print('today', len(it['d']), len(it['t']))
for it in four:
    print('four', len(it['d']), it['t'])

assert all(100 <= len(x['d']) <= 200 for x in today_group), 'today len'
assert all(100 <= len(x['d']) <= 140 for x in four), 'four len'

data = json.load(open(PATH, encoding='utf-8'))
trivia = [t for t in data['tabs'] if t['id'] == 'trivia']
assert len(trivia) == 1
groups = trivia[0]['groups']
assert len(groups) == 2
groups[0]['name'] = '今天两条'
groups[0]['items'] = today_group
groups[1]['name'] = '每天四件小事'
groups[1]['items'] = four

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print('written; date=', data['date'], data['weekday'])
