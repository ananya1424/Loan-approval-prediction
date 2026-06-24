import urllib.request, sys
try:
    resp = urllib.request.urlopen('http://127.0.0.1:5000/', timeout=5)
    body = resp.read().decode('utf-8', errors='ignore')
    print('Status:', resp.getcode())
    print('Length:', len(body))
    print('\nPreview:\n')
    print(body[:500])
except Exception as e:
    print('Error:', e)
    sys.exit(1)