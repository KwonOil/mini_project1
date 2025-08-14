# scripts/init_db.py
# 목적: docs/DB_SCHEMA.sql을 읽어 SQLite 스키마를 초기화.
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("..").resolve() / "app" / "app.db"
SCHEMA_PATH = Path(__file__).with_name("..").resolve().parent / "docs" / "DB_SCHEMA.sql"

def main():
    sql = Path(SCHEMA_PATH).read_text(encoding='utf-8')
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as db:
        db.executescript(sql)
    print(f"initialized: {DB_PATH}")

if __name__ == "__main__":
    main()
