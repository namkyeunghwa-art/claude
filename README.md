# 네이버 검색광고 운영 스크립트

네이버 검색광고 API로 여러 광고주 계정을 조회·관리하고, 파워링크 순위를 기록하는 스크립트 모음.

## 구성 (`nr/`)
- `nr_api.py` — 검색광고 API 클라이언트 (HMAC 서명). 키는 `nr/accounts.json` 에서만 읽음.
- `rank4.py` — 디노블·르매리 주요 3개 키워드 PC/MO 파워링크 순위 (매시간 기록용)
- `rank_lm8.py` — 르매리 11개 키워드 PC/MO 순위 (11·13·18시 기록용)
- `mbc*.py` — MBC 중구·둔산·서구점 캠페인/그룹/키워드 조회, ON/OFF 정리
- `iv*.py`, `multi*.py` — 아이보리·업체별 노출/매출 추이 리포트·차트
- `ss*.py` — 스토어스토리 쇼핑광고 성과 점검
- `cg_cpc_scan.py` — 창고 평균 CPC 기준 입찰 점검

## 설정
`nr/accounts.example.json` 을 `nr/accounts.json` 으로 복사하고 계정별 키를 넣는다.
`accounts.json` 은 `.gitignore` 로 커밋에서 제외된다. 키 값은 절대 커밋하지 않는다.
