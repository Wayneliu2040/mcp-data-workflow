import os
from dotenv import load_dotenv
load_dotenv()

SERVERS = {
    "scraper": ["python", "servers/scraper-server/server.py"],
    "transform": ["python", "servers/transform-server/server.py"],
    "mysql": ["python", "servers/mysql-server/server.py"],
    "mongodb": ["python", "servers/mongodb-server/server.py"],
    "analysis": ["python", "servers/analysis-server/server.py"],
    "viz": ["python", "servers/viz-server/server.py"],
}

DATA_DIR = os.getenv("DATA_DIR", "/data")
MYSQL_URI = os.getenv("MYSQL_URI")
MONGO_URI = os.getenv("MONGO_URI")
