# Pre-Validation Baseline 백업 (2026-12-08)

STEP 05A에서 만든 **읽기 전용 백업**입니다. 이 폴더 안의 파일은 수정하지 않습니다.

| 버전 | 파일 | 출처 | 상태 |
|---|---|---|---|
| **v2 · 8장 핵심본** | `core-8p/seat-swap-curated.html` | 사용자 업로드 `seat-swap-curated.html` (2026-12-08) | **사용자 테스트 기준 버전 (Baseline v2)** |
| v2 · 16장 전체본 | (없음) | 8장 안의 링크가 `ticket-exchange-portfolio.html`을 가리킴 | ⚠️ 미확보. 받으면 `full-16p/`에 추가 |
| v1 · 10장 | `portfolio-10p_bundle.html` | 저장소 루트 `티켓 교환 UX UI 포트폴리오.html` (커밋 `62f1d26`) | 이전 버전, 참고용 |
| v1 · 디자인 원본 | `design-source/` | Claude Design 아티팩트 「티켓 교환 UX/UI 포트폴리오」 version `1794969229-24f3` (2026-11-18) | v1의 편집 소스. 파일별 sha256이 아티팩트 서버 값과 일치 |
| 리서치 | `Seat-Swap-X-Research.xlsx` | 저장소 루트 (커밋 `434a39a`) | X 교환글 21건 분류 |

스크린샷:
- `screenshots/P01–P10.png`: v1 10장
- `core-8p/screenshots/C01–C08.png`: v2 8장. `qa_*.png`는 QA 중 캡처한 화면(교환 완료, 연석 완료, 모바일 레이아웃)

무결성 확인:

```bash
sha256sum -c SHA256SUMS
```

## 원본 위치 (변경하지 않음)
- 저장소 루트의 원본 2개 파일, `main` 브랜치: 그대로 둠
- Claude Design 아티팩트: 읽기만 함, 다시 게시하지 않음
- 업로드한 8장 원본: 복사만 함 (sha256 `0d77b123…`)
