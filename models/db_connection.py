# models/db_connection.py
import pymysql
from flask import g
from config import DB_CONFIG

def get_db():
    """
    Return a pymysql connection stored in flask.g for the request.
    Call close_db() at the end of the request.
    """
    if "db" not in g:
        g.db = pymysql.connect(
            host=DB_CONFIG["host"],
            port=DB_CONFIG["port"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"],
            charset=DB_CONFIG.get("charset", "utf8mb4"),
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )
    return g.db

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()
