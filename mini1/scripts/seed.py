# scripts/seed.py
# 목적: 샘플 데이터 입력.
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("..").resolve() / "app" / "app.db"

def main():
    with sqlite3.connect(DB_PATH) as db:
        db.execute("INSERT INTO notes(title, content) VALUES(?,?)", ("샘플", "내용"))
        db.execute("INSERT INTO categories(name) VALUES(?)", ("전자기기",))
        db.execute("INSERT INTO products(name, price, category_id) VALUES(?,?,?)", ("노트북", 1200000, 1))
        db.execute("INSERT INTO stock_moves(product_id, qty, reason) VALUES(?,?,?)", (1, 50, "초기입고"))
        db.execute("INSERT INTO txn(amount, type, category, memo, occurred_at) VALUES(?,?,?,?,date('now'))", (50000,'OUT','식비','점심',))
        db.execute("INSERT INTO members(name) VALUES(?)", ("홍길동",))
        db.execute("INSERT INTO attendance(member_id, date, status) VALUES(?,?,?)", (1, "2025-08-01", "P"))
        db.execute("INSERT INTO events(title, start_at, end_at, city) VALUES(?,?,?,?)", ("회의", "2025-08-15 10:00", "2025-08-15 11:00", "Seoul"))
    print("seeded.")

if __name__ == "__main__":
    main()
