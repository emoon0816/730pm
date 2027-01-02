import json, os, glob, sys

base = '/home/admin/newspaper/issues'
files = sorted(glob.glob(base + '/*'))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 18
for f in files[-n:]:
    try:
        d = json.load(open(f))
    except Exception as e:
        print(os.path.basename(f), 'ERR', e)
        continue
    if isinstance(d, dict):
        for t in d.get('tabs', []):
            if t.get('id') == 'thing':
                print(os.path.basename(f), d.get('date'), '|', t['thing'].get('title'), '|', t['thing'].get('kicker'))
