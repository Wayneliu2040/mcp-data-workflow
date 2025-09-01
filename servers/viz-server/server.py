#!/usr/bin/env python3
import time, os, matplotlib.pyplot as plt, pyarrow.parquet as pq

DATA_DIR = os.getenv('DATA_DIR','/data')

print('viz-server starting')

while True:
    agg = os.path.join(DATA_DIR, 'agg.parquet')
    if os.path.exists(agg):
        try:
            df = pq.read_table(agg).to_pandas()
            out = os.path.join(DATA_DIR, 'plot.png')
            plt.figure()
            df.plot(x='category', y='amount', kind='bar')
            plt.tight_layout()
            plt.savefig(out, dpi=150)
            print('plot written ->', out)
            os.rename(agg, agg+'.viz')
        except Exception as e:
            print('viz error', e)
    time.sleep(2)
