import psycopg2
import os 
from dotenv import load_dotenv
load_dotenv()

def get_conn():
    conn = psycopg2.connect(
            host='localhost',
            port=5433,
            user=os.getenv('POSTGRES_USER'),
            password=os.getenv('POSTGRES_PASSWORD'),
            dbname=os.getenv('POSTGRES_DB')
            )
    return conn

