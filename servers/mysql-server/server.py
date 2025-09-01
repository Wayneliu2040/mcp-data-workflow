#!/usr/bin/env python3
import time, os
from sqlalchemy import create_engine, text
import pyarrow.parquet as pq

MYSQL_URI = os.getenv('MYSQL_URI')
engine = create_engine(MYSQL_URI)
DATA_DIR = os.getenv('DATA_DIR','/data')

print('mysql-server starting')

while True:
    agg = os.path.join(DATA_DIR, 'agg.parquet')
    if os.path.exists(agg):
        try:
            df = pq.read_table(agg).to_pandas()
            with engine.begin() as conn:
                conn.execute(text('''CREATE TABLE IF NOT EXISTS sales_agg(category VARCHAR(64) PRIMARY KEY, amount DECIMAL(18,2) NOT NULL)'''))
                for _, row in df.iterrows():
                    conn.execute(text('INSERT INTO sales_agg(category, amount) VALUES(:category, :amount) ON DUPLICATE KEY UPDATE amount=VALUES(amount)'), {'category': row['category'], 'amount': float(row['amount'])})
            print('wrote agg to mysql')
            os.rename(agg, agg+'.written')
        except Exception as e:
            print('mysql error', e)
    time.sleep(2)
