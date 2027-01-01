#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json

new = json.load(open('/home/admin/newspaper/data.json', encoding='utf-8'))
old = json.load(open('/home/admin/newspaper/data.json.bak-0101-tech-sci-ent', encoding='utf-8'))

print('date:', new['date'], new['weekday'], new['issue'])
assert new['date'] == old['date'] and new['weekday'] == old['weekday'] and new['issue'] == old['issue']
print('top-level keys equal:', list(new.keys()) == list(old.keys()))

for a, b in zip(new['tabs'], old['tabs']):
    assert a['id'] == b['id']
    if a['id'] in ('tech', 'science', 'ent'):
        print('== changed tab', a['id'], a['name'])
        for g in a['groups']:
            print('  group', g['name'], len(g['items']))
            for it in g['items']:
                assert set(it.keys()) == {'t', 'd', 'u'}, it.keys()
                assert it['t'] and it['d'] and it['u'].startswith('http')
                print('   -', len(it['d']), it['t'][:36], '|', it['u'][:60])
    else:
        assert a == b, 'unexpected change in ' + a['id']
print('other tabs untouched OK, count:', len(new['tabs']))
print('file size:', __import__('os').path.getsize('/home/admin/newspaper/data.json'))
