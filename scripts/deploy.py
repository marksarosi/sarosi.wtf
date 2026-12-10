# Deploy site/ to the sarosi.wtf Netlify site using the file-digest API.
# Usage: python3 scripts/deploy.py   (from the repo root)
# Needs a Netlify personal access token: NETLIFY_AUTH_TOKEN, or injected by a proxy.
import hashlib, json, os, time, urllib.request, urllib.error
SITE = os.environ.get('NETLIFY_SITE_ID', '81850f8a-35a5-4e2b-9b68-2cdba4742c9f')  # Netlify site "sarosi-home"
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
API = 'https://api.netlify.com/api/v1'
H = {'Authorization': 'Bearer ' + os.environ.get('NETLIFY_AUTH_TOKEN', 'proxy-injected')}
def call(method, url, body=None, ctype='application/json'):
    data = json.dumps(body).encode() if isinstance(body, dict) else body
    req = urllib.request.Request(url, data=data, method=method, headers={**H, 'Content-Type': ctype})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read() or b'null')
    except urllib.error.HTTPError as e:
        raise SystemExit(f'{method} {url} -> {e.code}: {e.read()[:300].decode(errors="replace")}')
files = {}
for d, _, fs in os.walk(ROOT):
    for f in fs:
        if f.startswith('.'): continue
        p = os.path.join(d, f); files['/' + os.path.relpath(p, ROOT)] = (p, hashlib.sha1(open(p, 'rb').read()).hexdigest())
dep = call('POST', f'{API}/sites/{SITE}/deploys', {'files': {k: v[1] for k, v in files.items()}})
need = set(dep.get('required', [])); print('deploy', dep['id'], 'uploading', len(need), 'of', len(files), 'files')
for rel, (p, sha) in files.items():
    if sha in need: call('PUT', f"{API}/deploys/{dep['id']}/files{rel}", open(p, 'rb').read(), 'application/octet-stream')
for _ in range(30):
    s = call('GET', f"{API}/deploys/{dep['id']}")
    if s['state'] in ('ready', 'error'): break
    time.sleep(2)
print('state', s['state'], s.get('error_message') or '')
