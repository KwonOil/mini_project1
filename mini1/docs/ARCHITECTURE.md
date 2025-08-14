# 아키텍처 개요

- 단일 Flask 앱.
- SQLite 파일 DB (`/app/app.db`).
- 계층:
  - `app/models`: SQL 쿼리와 데이터 접근 함수.
  - `app/services`: 외부 API 연동과 도메인 규칙 처리.
  - `app/static/js`: AJAX 요청 스크립트.
  - `app/templates`: 필요 시 Jinja 템플릿.

성능 기준:
- 목록 API는 limit/offset 지원.
- 필터 컬럼에 인덱스 추가.
