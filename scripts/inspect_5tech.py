import json
d = json.load(open('/home/admin/newspaper/data.json'))
print(d['date'], d['weekday'], d['issue'])
for tab in d['tabs']:
    print('TAB', tab['id'], tab['name'], 'groups:', [(g['name'], len(g['items'])) for g in tab['groups']])
    if tab['id'] in ('tech', 'science', 'ent'):
        for g in tab['groups']:
            print('  GROUP', g['name'])
            for it in g['items']:
                print('   -', it.get('t'))
                print('     keys:', list(it.keys()))
                print('     u:', it.get('u'))
