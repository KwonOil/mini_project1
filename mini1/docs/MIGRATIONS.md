# 마이그레이션 가이드

- 초기 스키마는 `scripts/init_db.py`로 생성.
- 스키마 변경 시:
  1) `docs/MIGRATIONS.md`에 변경 내역 추가
  2) 새로운 SQL 스크립트를 작성해 `scripts/init_db.py`에 반영 또는 별도 실행
