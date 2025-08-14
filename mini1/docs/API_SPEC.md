# API 명세 (요약)

## Notes (1단계)
- `GET /api/notes` 목록
- `POST /api/notes` 생성 `{title, content}`
- `PUT /api/notes/<id>` 수정 `{title?, content?}`
- `DELETE /api/notes/<id>` 삭제

## Products & Stock (2단계)
- `GET /api/products?category_id=&q=&limit=&offset=`
- `POST /api/products` 생성
- `PUT /api/products/<id>` 수정
- `DELETE /api/products/<id>` 삭제
- `POST /api/stock_moves` 재고 수불 기록

## Finance (3단계)
- `GET /api/txn?start=&end=&type=`
- `POST /api/txn` 생성
- `GET /api/summary?start=&end=` 월별 집계

## Attendance (4단계)
- `POST /api/members`
- `POST /api/attendance` 출결 기록
- `GET /api/attendance/summary?start=&end=` 월 통계

## Events + Weather (5단계)
- `GET /api/events?date=`
- `POST /api/events`
- 서버가 날씨 API를 호출해 병합 JSON 제공(서비스 레이어).
