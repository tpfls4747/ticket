# Pre-Validation Baseline 백업 (2026-12-08)

STEP 05A에서 만든 **읽기 전용 백업**입니다. 이 폴더의 파일은 수정하지 않습니다.
사용자 인터뷰·사용성 테스트는 아래 **Baseline v2** 기준으로 진행합니다.

| 버전 | 파일 | 출처 | sha256 | 역할 |
|---|---|---|---|---|
| **v2 · 8장 핵심본 (STEP 4C-2B)** | `core-8p/seat-swap-curated.html` | 사용자 업로드 | `0d77b123…` | **Baseline v2 (채용 검토용 · 테스트용)** |
| **v2 · 16장 전체본 (STEP 4C-2B)** | `full-16p/ticket-exchange-portfolio.html` | 사용자 업로드 `ticket-exchange-portfolio_f.html` → 링크가 동작하도록 **원래 파일명으로 저장** | `89869c97…` | **Baseline v2 (부록 A~E 포함)** |
| v2 이전 · 16장 (STEP 4C-2A) | 저장소 `dist/ticket-exchange-portfolio.html` (복사하지 않음) | 브랜치 `claude/great-clarke-h5oo7l` 커밋 `cda51b8` | `c388c07e…` | 4C-2B 직전 빌드, 참고용 |
| v1 · 10장 | 저장소 `original/`, 루트 `티켓 교환 UX UI 포트폴리오.html` (복사하지 않음) | 커밋 `62f1d26` | `cd20d387…` | 최초 프로토타입 |
| v1 · 디자인 원본 | `v1-claude-design-source/` | Claude Design 아티팩트 「티켓 교환 UX/UI 포트폴리오」 version `1794969229-24f3` (2026-11-18) | 파일별 `SHA256SUMS` | v1 편집 소스 (아티팩트 서버 값과 일치) |

> ⚠️ 8장과 16장은 **같은 폴더에 위 파일명 그대로** 두어야 서로의 링크(핵심 보기 ⇄ 전체 보기, `#board-NN` 9개)가 동작합니다. 파일명을 바꾸면 링크가 깨집니다.

스크린샷: `core-8p/screenshots/` (C01–C08, QA 캡처 3장), `full-16p/screenshots/` (F01–F16). 둘 다 Chromium에서 렌더링한 축소본입니다.

`Seat-Swap-X-Research.xlsx`는 X 계정 핸들과 게시글 URL을 포함하고 있어 **이 폴더에 복사하지 않았습니다** (원본은 `main` 브랜치에 이미 있음. `docs/final-evolution/00_inventory/PRIVACY.md` 참고).

무결성 확인:

```bash
sha256sum -c SHA256SUMS
```
