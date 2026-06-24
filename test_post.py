import urllib.request, urllib.parse, time, sys

url = 'http://127.0.0.1:5000/predict'

data = {'income':'45000','loan':'20000','credit':'680'}
encoded = urllib.parse.urlencode(data).encode()

# wait for server to be ready
for i in range(15):
    try:
        req = urllib.request.Request(url, data=encoded)
        resp = urllib.request.urlopen(req, timeout=5)
        body = resp.read().decode('utf-8', errors='ignore')
        print('POST successful; response length:', len(body))
        print('--- Response preview ---')
        print(body[:1000])
        sys.exit(0)
    except Exception as e:
        print(f'Attempt {i+1} failed: {e}')
        time.sleep(1)

print('Unable to contact server at', url)
sys.exit(1)