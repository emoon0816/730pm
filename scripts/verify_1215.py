import json
d=json.load(open('/home/admin/newspaper/data.json'))
b=json.load(open('/home/admin/newspaper/data.json.bak-1215-before'))
old=json.load(open('/home/admin/newspaper/issues/2026-12-14.json'))
print('date',d['date'],d['weekday'],d['issue'])
print('lead:',d['lead']['title'],'|',d['lead']['source'],'|',d['lead']['u'])
print('keys',list(d.keys()))
bt={t['id']:t for t in b['tabs']}; dt={t['id']:t for t in d['tabs']}
for k in bt:
    if k in ('head','politics'): continue
    print('untouched',k, bt[k]==dt[k])
print('oil same', d['oil']==b['oil'], d['oil'])
ht=[t for t in d['tabs'] if t['id']=='head'][0]
pt=[t for t in d['tabs'] if t['id']=='politics'][0]
print('head groups', [g['name'] for g in ht['groups']])
for it in ht['groups'][0]['items']: print(' H:',it['t'],'|',it['u'])
for it in pt['groups'][0]['items']: print(' P:',it['t'],'|',it['u'])
oldts=set()
for t in old['tabs']:
    if t['id'] in ('head','politics'):
        for g in t['groups']:
            for it in g['items']: oldts.add(it['t'])
print('overlap yday:', [it['t'] for g in ht['groups']+pt['groups'] for it in g['items'] if it['t'] in oldts])
print('lead same as yday:', d['lead']['title']==old['lead']['title'])
print('all u present:', all(it.get('u') for g in ht['groups']+pt['groups'] for it in g['items']))
print('u distinct:', len(set(it['u'] for g in ht['groups']+pt['groups'] for it in g['items'])))
