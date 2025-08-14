# app/app.py
# 목적: 학습 로드맵 샘플 서버. 1단계 Notes CRUD를 동작으로 포함.
# 주의: 교육용 기본구성입니다. 실제 배포 전 보안/구조 개선 필요.

from flask import Flask, request, jsonify, render_template
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("app.db")

def get_db():
    """SQLite 연결을 열고 Row를 dict처럼 다루기 위한 row_factory를 설정합니다."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

app = Flask(__name__)

@app.get("/")
def index():
    """간단한 인덱스 페이지: Notes 예제를 위한 목록 화면."""
    return render_template("index.html")


# ------------------ 1단계: Notes CRUD ------------------
@app.get("/api/notes")
def list_notes():
    """노트 목록을 생성일 역순으로 반환합니다."""
    with get_db() as db:
        rows = db.execute(
            "SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])

@app.post("/api/notes")
def create_note():
    """요청 본문에서 title, content를 받아 노트를 생성합니다."""
    data = request.get_json(force=True, silent=True) or {}
    title = data.get("title")
    content = data.get("content")
    if not title or not content:
        return jsonify({"error":"title, content는 필수"}), 400
    with get_db() as db:
        db.execute("INSERT INTO notes(title, content) VALUES(?, ?)", (title, content))
    return "", 201

@app.put("/api/notes/<int:note_id>")
def update_note(note_id: int):
    """지정 ID 노트의 title, content를 부분 수정합니다."""
    data = request.get_json(force=True, silent=True) or {}
    fields = []
    values = []
    for k in ("title","content"):
        if k in data:
            fields.append(f"{k}=?")
            values.append(data[k])
    if not fields:
        return jsonify({"error":"수정할 필드가 없음"}), 400
    values.append(note_id)
    with get_db() as db:
        cur = db.execute(f"UPDATE notes SET {', '.join(fields)} WHERE id=?", values)
        if cur.rowcount == 0:
            return jsonify({"error":"존재하지 않는 ID"}), 404
    return "", 204

@app.delete("/api/notes/<int:note_id>")
def delete_note(note_id: int):
    """노트를 삭제합니다."""
    with get_db() as db:
        cur = db.execute("DELETE FROM notes WHERE id=?", (note_id,))
        if cur.rowcount == 0:
            return jsonify({"error":"존재하지 않는 ID"}), 404
    return "", 204


# ------------------ TODO: 이후 단계 엔드포인트 확장 ------------------
# - /api/products, /api/stock_moves
# - /api/txn, /api/summary
# - /api/members, /api/attendance, /api/attendance/summary
# - /api/events (+ 날씨 서비스 결합)

if __name__ == "__main__":
    # 개발용 서버 실행
    app.run(debug=True)
