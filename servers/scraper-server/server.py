#!/usr/bin/env python3
import time, hashlib, requests, os

DATA_DIR = os.getenv('DATA_DIR', '/data')
WATCH_FILE = os.path.join(DATA_DIR, 'scraper.trigger')

print('scraper-server starting, watching', WATCH_FILE)

while True:
    if os.path.exists(WATCH_FILE):
        with open(WATCH_FILE, 'r') as f:
            url = f.read().strip()
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            h = hashlib.sha256(url.encode()).hexdigest()[:10]
            out = os.path.join(DATA_DIR, f'raw_{int(time.time())}_{h}.txt')
            with open(out, 'w', encoding='utf-8') as f:
                f.write(r.text)
            print('scraped', url, '->', out)
        except Exception as e:
            print('scrape error', e)
        os.remove(WATCH_FILE)
    time.sleep(1)
