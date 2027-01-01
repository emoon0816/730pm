import json
for f in ['data.json', 'data.json.bak-1231-tech-sci-ent', 'data.json.bak-0101-food-today']:
    d = json.load(open('/home/admin/newspaper/' + f))
    print('==', f, d['date'], d['weekday'], d['issue'])
    for tab in d['tabs'][:1]:
        print('  head first title:', tab['groups'][0]['items'][0]['t'][:40])
    for tab in d['tabs']:
        if tab['id'] == 'food':
            print('  food first:', tab['groups'][0]['items'][0]['t'][:50])
        if tab['id'] == 'tech':
            print('  tech first:', tab['groups'][0]['items'][0]['t'][:50])
