# 보안 가이드

- 입력 검증: 서버에서 필수 필드 검증.
- JSON만 허용. `Content-Type: application/json` 검사.
- CORS는 개발 단계에서만 완화. 배포 시 도메인 화이트리스트.
- 에러 메시지는 내부 정보 포함 금지.
