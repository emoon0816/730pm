import json

PATH = '/home/admin/newspaper/data.json'

today_group = [
    {
        "t": "一九七〇年今天，人类第一次在另一颗行星上落地，落地就翻了",
        "d": "1970年12月15日，苏联金星7号在金星表面软着陆，是第一个在别的行星上着陆并传回数据的探测器。它落地时约每小时59公里，砸翻了，天线歪掉，信号弱得几乎听不见。几周后翻录音带，才发现它又断断续续传了23分钟。金星表面约475℃、九十多个大气压，它就这么躺着报完了最后的数据。",
        "u": "https://en.wikipedia.org/wiki/Venera_7",
    },
    {
        "t": "美国权利法案凑够票那天，另外两条还差着两百年",
        "d": "1791年12月15日，弗吉尼亚批准国会两年前送出的修正案，凑够四分之三的州，《权利法案》当天生效。当初一共提了12条，第一条管众议院席位怎么按人口分，从没批准；第二条管议员涨薪，搁到1992年才成第27条修正案。从提出到生效，中间隔了两百零三年。",
        "u": "https://www.archives.gov/milestone-documents/bill-of-rights",
    },
]

four = [
    {
        "t": "典故 · 萧规曹随",
        "d": "《史记·曹相国世家》：曹参代萧何做相国，一切照旧。惠帝嫌他不管事，他反问你比高帝如何、我比萧何如何，都不如，那就照着办。后世称萧规曹随，指沿袭前人的成法。造句：新经理上任三个月，基本是萧规曹随，流程一个字没改。",
        "u": "https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_(%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC)/%E5%8D%B7054",
    },
    {
        "t": "生僻字 · 彀（gòu）",
        "d": "读 gòu，去声。本义是拉满弓，《说文》释为「张弩也」；也指箭能射到的范围，引申为圈套、牢笼；通「够」。彀中：箭程之内，喻圈套；入彀：进到箭程里，喻被网罗、中选。造句：他自以为算得精明，其实早进了人家的彀中。",
        "u": "https://www.zdic.net/hans/%E5%BD%80",
    },
    {
        "t": "罕见成语 · 不舞之鹤（bù wǔ zhī hè）",
        "d": "读 bù wǔ zhī hè。不舞蹈的鹤，比喻名不副实的人，也讥人无能。《世说新语·排调》说羊祜有只鹤善舞，向客人夸口，客人一来看，它缩着翅膀不肯动，由此得名。造句：简历写得漂亮，上手一交活，原来是不舞之鹤。",
        "u": "https://zdic.net/hans/%E4%B8%8D%E8%88%9E%E4%B9%8B%E9%B9%A4",
    },
    {
        "t": "哲学概念 · 所罗门悖论（Solomon's paradox）",
        "d": "这是什么：给别人出主意头头是道，轮到自己就糊涂。故事：2014年格罗斯曼和克罗斯让693人评判别人的感情难题，再评判自己的，前者明显更清醒；改用第三人称说自己，差距就小了。一句能用的：先把自己换成「他」，再想一遍。",
        "u": "https://en.wikipedia.org/wiki/Solomon%27s_paradox",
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
