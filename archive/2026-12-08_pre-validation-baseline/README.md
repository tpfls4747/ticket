# Pre-Validation Baseline 백업 (2026-12-08)

STEP 05A에서 만든 **읽기 전용 백업**입니다. 이 폴더 안의 파일은 수정하지 않습니다.
사용자 인터뷰·사용성 테스트는 이 버전을 기준(Baseline v1.0)으로 진행합니다.

| 항목 | 출처 | 비고 |
|---|---|---|
| `portfolio-10p_bundle.html` | 저장소 루트 `티켓 교환 UX UI 포트폴리오.html` (커밋 `62f1d26`) | 원본과 sha256 동일 |
| `Seat-Swap-X-Research.xlsx` | 저장소 루트 (커밋 `434a39a`) | X 교환글 21건 분류 |
| `design-source/` | Claude Design 아티팩트 「티켓 교환 UX/UI 포트폴리오」 version `1794969229-24f3` (2026-11-18 수정) | 화면 10개 + 포트폴리오 10장 + `canvas.json`. 각 파일 sha256이 아티팩트 서버 값과 일치 |
| `screenshots/P01–P10.png` | 번들 HTML을 Chromium으로 렌더링 (축소본) | QA 참고용 |

무결성 확인:

```bash
sha256sum -c SHA256SUMS
```

## 원본 위치 (변경하지 않음)
- 저장소 루트의 원본 2개 파일: 그대로 둠
- Claude Design 아티팩트: 읽기만 함, 다시 게시하지 않음
- `main` 브랜치: 건드리지 않음

## 8장 핵심본 / 16장 전체본
저장소, Claude 아티팩트, Google Drive 어디에서도 찾지 못했습니다.
확인된 버전은 **10장 포트폴리오 + 인터랙티브 화면 10개**뿐입니다.
8장·16장 파일이 따로 있으면 `core-8p/`, `full-16p/` 폴더를 만들어 추가합니다.
