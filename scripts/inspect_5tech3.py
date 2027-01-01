import json, glob, os
for f in sorted(glob.glob('/home/admin/newspaper/data.json.bak-1231-*')) + sorted(glob.glob('/home/admin/newspaper/data.json.bak-0101-*')):
    try:
        d = json.load(open(f, encoding='utf-8'))
        print(os.path.basename(f), '|', d['date'], d['weekday'], d['issue'])
    except Exception as e:
        print(f, 'ERR', e)
