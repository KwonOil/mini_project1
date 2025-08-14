# app/db.py
# 목적: DB 유틸 모듈. 현재는 app.py에서 직접 사용하므로 향후 분리 용도.

from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("app.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
