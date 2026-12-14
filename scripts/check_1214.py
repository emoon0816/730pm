import json
a = json.load(open('/home/admin/newspaper/data.json.bak-1214'))
b = json.load(open('/home/admin/newspaper/data.json'))
for k in a:
    if k == 'tabs':
        continue
    if a[k] != b[k]:
        print('DIFF top:', k)
for ta, tb in zip(a['tabs'], b['tabs']):
    if ta != tb:
        print('tab changed:', ta.get('id'))
print('tab order same:', [t['id'] for t in a['tabs']] == [t['id'] for t in b['tabs']])
