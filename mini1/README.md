# Flask + SQL + AJAX 학습 로드맵 프로젝트

파이썬(Flask), SQLite, 순수 JS(fetch 기반 AJAX)로 5단계 학습 프로젝트를 구성합니다.

## 단계 개요
1) 메모·할일 CRUD 미니앱 — 기본 CRUD와 AJAX
2) 재고·상품 관리 — 조인, 집계, 서버 필터링
3) 가계부·지출 통계 — 기간 검색, 차트용 API
4) 출석 관리 — 규칙 처리, 월 집계
5) 일정 + 날씨 연동 — 외부 API 병합과 캐시

## 빠른 시작
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/init_db.py   # 스키마 생성
python app/app.py           # 서버 실행 (http://127.0.0.1:5000)
```

## 폴더 구조
```
/docs               문서(설계, 스키마, API 명세, 운영 가이드 등)
/app                Flask 앱, 모델, 서비스, 정적파일
/scripts            DB 초기화, 시드 스크립트
```

## 라이선스
MIT
