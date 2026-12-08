# STEP 06 제출용 PDF 초안 (1장 · 3장)

2026-12-08 · **초안**입니다. 기준 버전(Baseline v2 HTML)은 바꾸지 않았고, HTML 편집 원본 복원과 저장소 설정·히스토리 변경은 보류 중입니다. **사용자 인터뷰와 사용성 테스트는 아직 하지 않았습니다.** PDF에도 「미실시」로 적었습니다.

## 확정된 배치 (2026-12-08 사용자 결정)

| 제출물 | 대표 근거 |
|---|---|
| **1장 PDF** | **X-17** 「디엠으로 날짜랑 대략적인 좌석 위치 알려주세요」 + **양방향 비교 화면**(핵심본 06장: ① 양방향 조건 확인 ② 교환 전후 비교) + 16/21 + 「제안 → 상대 수락 → 최종 확인 → 교환 완료」 |
| **3장 PDF 1쪽** | **X-04** 「이사가야해요…」 + X-14, 조건 빈도 그래프, 조건 구조화 결정, 기존 방식 비교, 표본 한계 |
| 3장 PDF 2쪽 | X-17 + X-05, 양방향 비교 화면, 방향별 필수 검증 결정과 검토한 대안 |
| 3장 PDF 3쪽 | X-18(한계 포함), 상태 전이 다이어그램, 검증 범위(미실시 / 준비됨 / 확인 필요), 연석 실험(ADD-01 문장만, 캡처 없음) |
| 8장 03 (v3 반영 예정) | X-04를 대표 인용으로 (HTML 수정은 보류, [05 문서](../step05b_handoff-refinement/05_PORTFOLIO_EVOLUTION_PLAN.md) 9절) |

## 파일

| 파일 | 내용 |
|---|---|
| `Seat-Swap_1p_draft.pdf` | 1장 요약 초안 (A4 가로 1쪽) |
| `Seat-Swap_3p_draft.pdf` | 3장 요약 초안 (A4 가로 3쪽) |
| `src/seat-swap-1p.html`, `src/seat-swap-3p.html`, `src/common.css` | PDF 원본 HTML |
| `assets/Seat-Swap-Compare-Screen_8p-06.png` | 양방향 비교 화면. 기준 8장 HTML(`archive/…/core-8p/seat-swap-curated.html`, 수정 안 함)의 06장을 Chromium에서 2배율로 캡처해 두 폰 부분만 자름. 화면 속 공연·좌석은 모의 데이터 |
| `build-pdf.cjs` | PDF 빌드. `node build-pdf.cjs <Noto Sans KR woff2 폴더>` (`npm pack @fontsource/noto-sans-kr@5`, SIL OFL. 폰트 파일은 커밋하지 않음) |

그 밖의 이미지는 공개 자료를 상대 경로로 씁니다: `step02_research-evidence/assets/Seat-Swap-Research-Chart.png`(기존 공개본), `step03_service-planning/assets/Seat-Swap-State-Transitions.png`.

## 빌드 점검 결과

- 쪽수: 1장 1쪽, 3장 3쪽. 페이지 넘침 없음 (빌드 스크립트가 확인).
- PDF 텍스트에서 URL, 계정, `x.com`, `bunjang`, `chatgpt` 검색 → 0건. 문서 속성에 작성자 정보 없음.
- 직접 인용은 모두 **공개 게시글 발췌**로 표기했습니다. 인터뷰 발언처럼 쓰지 않았습니다.

## 제출 전에 채울 것 (초안 표시)

- `[기간 확인 필요]`: 프로젝트 기간과 역할을 확인된 값으로 바꿈 (STEP 01 감사 권고).
- `[공개 링크 확정 전]`: 시연 링크나 제출 경로가 정해지면 넣음. 링크가 없으면 QR을 넣지 않음.
- 「초안 2026-12-08」 표시와 빨간 표기를 지움.
- 사용자 검증을 하면 3장 3쪽 「무엇을 확인했고, 무엇이 남았나」와 1장 「검증 범위」를 실제 참가자 수, 결과, 동의받은 발화로 바꿈. 그 전에는 「미실시」를 유지.
