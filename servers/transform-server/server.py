#!/usr/bin/env python3
import time, os, pandas as pd, pyarrow as pa, pyarrow.parquet as pq

DATA_DIR = os.getenv('DATA_DIR', '/data')
INPUT_CSV = os.path.join(DATA_DIR, 'input.csv')
OUT_PARQUET = os.path.join(DATA_DIR, 'data.parquet')
OUT_AGG = os.path.join(DATA_DIR, 'agg.parquet')

print('transform-server starting, watching', INPUT_CSV)

while True:
    if os.path.exists(INPUT_CSV):
        try:
            df = pd.read_csv(INPUT_CSV)
            table = pa.Table.from_pandas(df)
            pq.write_table(table, OUT_PARQUET)
            g = df.drop_duplicates().dropna().groupby('category')['amount'].sum().reset_index()
            pq.write_table(pa.Table.from_pandas(g), OUT_AGG)
            print('transform ok ->', OUT_AGG)
        except Exception as e:
            print('transform error', e)
    time.sleep(1)
