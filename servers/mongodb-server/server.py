#!/usr/bin/env python3
import time, os
from pymongo import MongoClient, UpdateOne
import pyarrow.parquet as pq

MONGO_URI = os.getenv('MONGO_URI')
client = MongoClient(MONGO_URI)
DATA_DIR = os.getenv('DATA_DIR','/data')

print('mongodb-server starting')

while True:
    agg = os.path.join(DATA_DIR, 'agg.parquet')
    if os.path.exists(agg):
        try:
            df = pq.read_table(agg).to_pandas()
            ops = [UpdateOne({'category': r['category']}, {'$set': {'category': r['category'], 'amount': float(r['amount'])}}, upsert=True) for _, r in df.iterrows()]
            client['analytics']['sales_agg'].bulk_write(ops, ordered=False)
            print('wrote agg to mongodb')
            os.rename(agg, agg+'.mongo')
        except Exception as e:
            print('mongo error', e)
    time.sleep(2)
