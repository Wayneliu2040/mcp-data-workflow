#!/usr/bin/env python3
import time, os, pyarrow.parquet as pq

DATA_DIR = os.getenv('DATA_DIR','/data')

print('analysis-server starting')

while True:
    data = os.path.join(DATA_DIR, 'data.parquet')
    if os.path.exists(data):
        try:
            df = pq.read_table(data).to_pandas()
            desc = df.describe(include='all')
            out = os.path.join(DATA_DIR, 'summary.txt')
            with open(out, 'w', encoding='utf-8') as f:
                f.write(str(desc))
            print('summary written ->', out)
            os.rename(data, data+'.done')
        except Exception as e:
            print('analysis error', e)
    time.sleep(2)
