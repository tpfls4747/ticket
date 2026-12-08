# SOURCE INDEX · 자료 출처와 공개 여부

STEP 05B 기준 (2026-12-08) · 브랜치 `claude/seat-swap-final-evolution`

**공개** = 이 저장소에 있음(공개 저장소) · **내부** = 저장소 밖에만 보관(사용자 PC·드라이브, 작업 공간의 `private/`는 gitignore) · **미수령** = 아직 받지 못함

## 1. 포트폴리오 결과물

| 자료 | 위치 | 공개 | 비고 |
|---|---|---|---|
| Baseline v2 · 8장 핵심본 (4C-2B) | `archive/pre-validation-baseline-2026-12-08/core-8p/seat-swap-curated.html` | 공개 | sha256 `0d77b123…`. 사용자 테스트 기준. 바꾸지 않음 |
| Baseline v2 · 16장 전체본 (4C-2B) | `archive/pre-validation-baseline-2026-12-08/full-16p/ticket-exchange-portfolio.html` | 공개 | sha256 `89869c97…` |
| 스크린샷 (8장 C01–C08, 16장 F01–F16) | 같은 폴더의 `screenshots/` | 공개 | |
| v1 원본 (10장) | `original/` (great-clarke 계열), `archive/…/v1-claude-design-source/` | 공개 | |
| 4C-2A 소스와 빌드 | `src/`, `tools/`, `dist/ticket-exchange-portfolio.html` | 공개 | 16장 4C-2B의 바탕 |
| **4C-2B·8장 편집 원본** | 없음 | — | 복원 분석: [02 문서](step05b_handoff-refinement/02_SOURCE_SEARCH_AND_RESTORATION_RISK.md) |

## 2. 리서치 근거

| 자료 | 공개본 | 원본 | 비고 |
|---|---|---|---|
| X 교환글 분류표 (21건) | [`step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx`](step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx) | 저장소 루트 `Seat-Swap-X-Research.xlsx` (⚠️ 핸들·URL 포함, 히스토리에 공개 상태) | [03 문서](step05b_handoff-refinement/03_PRIVACY_AND_HISTORY_EXPOSURE.md) |
| 증거 매트릭스 (인용 → 화면, 출처, 결정, 검증 질문, 정량) | [`…/data/Seat-Swap-Research-Evidence-Matrix_public.xlsx`](step02_research-evidence/data/Seat-Swap-Research-Evidence-Matrix_public.xlsx) | 내부 | 원문 링크 23개는 내부 원본에만 |
| **직접 인용 자료 (8개)** | [`step02_research-evidence/Seat-Swap-Direct-Quote-Kit.md`](step02_research-evidence/Seat-Swap-Direct-Quote-Kit.md) | 내부 (같은 내용) | 공개 게시글 발췌. 인터뷰 발언 아님 |
| STEP 02 리서치와 문제 정의 | [`step02_research-evidence/STEP02_Research_and_Problem_Definition.md`](step02_research-evidence/STEP02_Research_and_Problem_Definition.md) | 내부 | 공개본에서 개인 계정 정보가 담긴 링크 2개 제거 |
| 조건 빈도 그래프 | [`step02_research-evidence/assets/Seat-Swap-Research-Chart.png`](step02_research-evidence/assets/Seat-Swap-Research-Chart.png) | 미수령 (원본 PNG) | 채팅의 webp를 바꾼 대체본 |
| ADD-01 익명 캡처 JPG | — | 미수령 | 받으면 익명 처리 확인 후 공개 여부 결정 |
| X 원문 게시글 | — | 외부 (12/08 재열람 0/21) | 11/18 열람 기록이 근거 |
| 번개장터 보충 사례 2건 | — | 외부 | 21건 집계 제외 |
| NOL 티켓 이용정책 | STEP 02 문서의 공개 링크 | 외부 | 취소 마감·수수료 차이만 확인. 교환 허용은 확인 필요 |
| Nemotron 가상 시나리오 8개 | — | 없음 | 설계 점검용. 사용자 근거 아님 (`docs/KNOWN_ISSUES.md` C-7) |

## 3. 기획·검증 문서

| 자료 | 위치 | 상태 |
|---|---|---|
| STEP 01 최종 프로젝트 감사 | `step01_project-audit/` | 미수령 |
| STEP 02 리서치·근거 | `step02_research-evidence/` | ✅ 일부 (위 2절) |
| STEP 03 서비스 기획·UX 전략 | `step03_service-planning/` | 미수령 |
| STEP 04A 사용자 검증 준비 | `step04a_validation-prep/` | 미수령. 질문 10개는 증거 매트릭스 「사용자 검증 질문」 시트에 있음 |
| AS-IS/TO-BE, 플로우, 상태 다이어그램 | `step03_service-planning/assets/` (예정) | 미수령 |
| STEP 05A 진단·QA·관찰 가이드 | [`step05a_pre-validation-audit/`](step05a_pre-validation-audit/) | ✅ |
| STEP 05B 통합·계획 | [`step05b_handoff-refinement/`](step05b_handoff-refinement/) | ✅ |
| 자동 점검 결과 | [`evidence/2026-12-08_step05a-automated-checks/`](evidence/2026-12-08_step05a-automated-checks/) | ✅ |
| STEP 2A~4C-2A 작업 기록 | `docs/*.md` (기존, 수정 안 함) | ✅ |
| 사용자 인터뷰·사용성 테스트 결과 | `step04b_validation-results/` (예정, 익명 요약만) | **미실시** |

## 4. 후속 갱신 (2026-12-08): STEP 01~04A 묶음

위 표의 「미수령」 중 다음이 채워졌습니다. 위 표는 그때 기록으로 두고, 지금 상태는 이 표를 따릅니다.

| 자료 | 공개 | 위치 |
|---|---|---|
| STEP 01 최종 감사 | 내부 | 저장소 밖 (요약: [06 문서](step05b_handoff-refinement/06_STEP01-04A_HANDOFF_LINKAGE.md)) |
| STEP 03 서비스 기획 · 정책·기능 명세 엑셀 | 내부 | 저장소 밖 (요약: 06 문서) |
| STEP 04A 모집 안내 · 진행안 · 검증 기록 양식 | 내부 | 저장소 밖 (요약: 06 문서) · 검증 **미실시** |
| AS-IS/TO-BE · 핵심 플로우 · 상태 전이 | **공개** | [`step03_service-planning/assets/`](step03_service-planning/assets/) |
| ADD-01 캡처 JPG | 내부 | 저장소 밖 (공개 전 별도 검토) |
| 그래프 원본 PNG | 내부 | 저장소 밖 (공개본은 기존 대체본 유지) |
| 4C-2B·8장 편집 원본 | — | 여전히 없음 |

## 5. 제출물 초안 (2026-12-08)

| 자료 | 공개 | 위치 |
|---|---|---|
| 1장 PDF 초안 (X-17 + 양방향 비교 화면) | 공개 | [`step06_submission-drafts/Seat-Swap_1p_draft.pdf`](step06_submission-drafts/Seat-Swap_1p_draft.pdf) |
| 3장 PDF 초안 (1쪽 X-04) | 공개 | [`step06_submission-drafts/Seat-Swap_3p_draft.pdf`](step06_submission-drafts/Seat-Swap_3p_draft.pdf) |
| 양방향 비교 화면 캡처 | 공개 | `step06_submission-drafts/assets/` (기준 8장 HTML 06장에서 캡처, 모의 데이터) |

## 6. 웹 포트폴리오 V3 (2026-12-08)

| 자료 | 공개 | 위치 |
|---|---|---|
| V3 핵심 8장 · 전체 16장 HTML | 공개 | [`v3/`](../../v3/) (기준본에서 빌드, 기준본은 수정 안 함) |
| V3 빌드·점검 스크립트 | 공개 | [`tools/v3/`](../../tools/v3/) · [`tools/test_story_4c2b.cjs`](../../tools/test_story_4c2b.cjs) |
| 변경 기록 · 비교 화면 · QA 결과 | 공개 | [`step07_v3/`](step07_v3/) |
| Q6 개선안 | 공개 | [`step07_v3/Q6_DEFAULTS_VS_COPY.md`](step07_v3/Q6_DEFAULTS_VS_COPY.md) |
| 인용 원문 출처 (X 21건 분류표, ADD-01 캡처) | 내부 | 저장소 밖. V3에는 발췌 문장과 글 ID만 |
