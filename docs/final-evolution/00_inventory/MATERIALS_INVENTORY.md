# 자료 목록 (2026-12-08 기준)

✅ 있음 · ⏳ 받아야 함 · ⚠️ 확인 필요

## 1. 포트폴리오 결과물

| 자료 | 위치 | 상태 |
|---|---|---|
| v1 10장 + 화면 10개 | `original/`, 루트 HTML, Claude Design 아티팩트 → `archive/pre-validation-baseline-2026-12-08/v1-claude-design-source/` | ✅ |
| 16장 STEP 4C-2A | `dist/ticket-exchange-portfolio.html` (`c388c07e…`) | ✅ |
| **16장 STEP 4C-2B** | `archive/pre-validation-baseline-2026-12-08/full-16p/ticket-exchange-portfolio.html` (`89869c97…`) | ✅ 이번에 백업 |
| **8장 핵심본 STEP 4C-2B** | `archive/pre-validation-baseline-2026-12-08/core-8p/seat-swap-curated.html` (`0d77b123…`) | ✅ 이번에 백업 |
| PDF 제출본 | — | ⏳ STEP 4C-2A 문서에 "PDF 제작은 STEP 4C-2B"라고 되어 있음. 만들었다면 아래 경로로 |

## 2. 편집 원본 (소스)

| 자료 | 위치 | 상태 |
|---|---|---|
| 16장 소스 (STEP 4C-2A까지) | `src/` (`bundle.json`, `pages/`, `components/`, `root/`, `loader/`, `vendor/`) | ✅ |
| 빌드 도구 | `tools/build.py` (`src/` → `dist/ticket-exchange-portfolio.html`) | ✅ |
| 단계별 수정 스크립트 (2C~4C-2A) | `tools/authoring/*.py`, `*.js` | ✅ |
| **STEP 4C-2B 변경분 (반응형 · 8장 · 보기 전환)** | 저장소 어디에도 없음. 빌드 결과물(HTML)만 있음 | ⏳ |

### STEP 4C-2B 원본을 올릴 때 필요한 파일

이 저장소의 기존 규칙(단계마다 `docs/STEPxx_*.md` + `tools/authoring/apply_*.py` + `verify/results-xx/`)에 맞춘 경로입니다. 실제 파일 이름이 다르면 그대로 올리고 이 표만 고치면 됩니다.

| 필요한 것 | 권장 경로 |
|---|---|
| 4C-2B가 반영된 16장 소스 (`src/root/template.html`의 목차·보기 전환·반응형 스크립트 포함) | `src/` (기존 경로에 커밋) |
| 8장 핵심본 소스 (페이지 8개 + 루트 템플릿 + 번들 정의) | `src-curated/` 또는 `src/curated/` (`bundle.json` 포함) |
| 4C-2B 적용 스크립트 | `tools/authoring/apply_responsive_4c2b.py`, `tools/authoring/apply_curated_4c2b.py` (예시 이름) |
| 8장을 만드는 빌드 명령 | `tools/build.py` 옵션 또는 `tools/build_curated.py` → `dist/seat-swap-curated.html` |
| 4C-2B 변경 기록 | `docs/STEP4C2B_RESPONSIVE_CURATED.md` (예시 이름) |
| 4C-2B 검증 결과 | `verify/results-4c2b/` |
| PDF | `dist/pdf/` |

원본을 찾지 못하면 `tools/extract.py`로 4C-2B 번들에서 소스를 다시 뽑는 방법이 있습니다 (STEP 2A에서 쓴 방식, `docs/EXTRACTION.md`). 다만 이렇게 뽑은 결과는 원래 작업 파일과 똑같다는 보장이 없으므로, 진행하려면 별도 승인을 받습니다.

## 3. 자동 점검

| 자료 | 위치 | 상태 |
|---|---|---|
| 점검 스크립트 | `tools/test_*.cjs`, `tools/check_*.cjs`, `tools/check_research_4c2a.py`, `tools/verify_render.cjs`, `tools/text_audit.cjs` | ✅ |
| STEP 2A~4C-2A 결과 | `verify/results-*/` | ✅ |
| **2026-12-08 재실행 결과 (4C-2B·4C-2A)** | `docs/final-evolution/evidence/2026-12-08_step05a-automated-checks/` | ✅ 이번에 추가 |
| 4C-2B 당시 실행 결과 (8장 08의 "실패 0" 근거) | — | ⏳ 있으면 `verify/results-4c2b/` |

## 4. 기획·리서치 문서 (ChatGPT Work)

| 단계 | 권장 경로 | 상태 |
|---|---|---|
| STEP 01 Final Project Audit | `docs/final-evolution/step01_project-audit/STEP01_Final_Project_Audit.md` | ⏳ |
| STEP 02 Research & Evidence | `docs/final-evolution/step02_research-evidence/STEP02_Research_Evidence.md` | ⏳ |
| STEP 03 Service Planning & UX Strategy | `docs/final-evolution/step03_service-planning/STEP03_Service_Planning_UX_Strategy.md` | ⏳ |
| STEP 04A User Validation Preparation | `docs/final-evolution/step04a_validation-prep/STEP04A_User_Validation_Prep.md` (인터뷰 가이드, 테스트 시나리오, 모집 기준 포함) | ⏳ |

ChatGPT Work의 문서는 이 세션에서 열 수 없습니다. Markdown(또는 .docx/.pdf)으로 내보내 업로드하면 위 경로에 정리합니다. 올리기 전 [PRIVACY.md](PRIVACY.md) 기준으로 개인정보를 확인합니다.

## 5. 리서치 원자료

| 자료 | 위치 | 상태 |
|---|---|---|
| X 교환글 분류표 (21건) | `Seat-Swap-X-Research.xlsx` (`main`부터 공개) | ⚠️ X 계정 핸들 포함 → [PRIVACY.md](PRIVACY.md) |
| Nemotron 가상 시나리오 8개 | 저장소에 없음 (`docs/KNOWN_ISSUES.md` C-7) | ⏳ 공개해도 되는 형태라면 `docs/final-evolution/step02_research-evidence/ai-simulation/` |
| NOL 약관·공연별 안내 원문 | 없음 (C-1, C-2) | ⏳ 공개 문서의 출처 링크와 발췌만 |
| 인터뷰·사용성 테스트 결과 | 아직 진행 전 | 원본은 **저장소 밖**. 익명화 요약만 `docs/final-evolution/step04b_validation-results/` |

---

## STEP 05B 갱신 (2026-12-08)

위 표는 STEP 05A 기준입니다. 이후 바뀐 점만 적습니다. 전체 색인은 [SOURCE_INDEX.md](../SOURCE_INDEX.md)에 있습니다.

| 자료 | 변화 |
|---|---|
| STEP 02 | ✅ 일부 받음 → `step02_research-evidence/STEP02_Research_and_Problem_Definition.md`, `Seat-Swap-Direct-Quote-Kit.md`, `data/*_public.xlsx`, `assets/Seat-Swap-Research-Chart.png`. 파일명은 받은 이름을 따름 (위 표의 `STEP02_Research_Evidence.md` 대신) |
| STEP 01 · 03 · 04A | ⏳ 여전히 받지 못함 (통합 ZIP이 업로드되지 않음) |
| ADD-01 캡처 JPG, AS-IS/TO-BE·플로우·상태 다이어그램, 그래프 PNG 원본 | ⏳ 받지 못함 |
| X 교환글 분류표 | ✅ 공개용 익명본 추가: `step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx`. 루트 원본은 그대로 (처리 방법은 사용자 결정) |
| 사용자 검증 질문 10개 | ✅ 증거 매트릭스 익명본의 「사용자 검증 질문」 시트 |
| 4C-2B 편집 원본 | ❌ 다시 찾았지만 없음. 복원 가능성 분석은 `step05b_handoff-refinement/02_…` |

### 후속 갱신 (2026-12-08): STEP 01~04A 묶음

| 자료 | 변화 |
|---|---|
| STEP 01 최종 감사 | ✅ 받음 · **내부 참조만** (요약: `step05b_handoff-refinement/06_…` 3-1절) |
| STEP 03 서비스 기획, 정책·기능 명세 엑셀 | ✅ 받음 · **내부 참조만** (3-2절) |
| STEP 04A 모집 안내, 진행안, 검증 기록 양식(빈 양식) | ✅ 받음 · **내부 참조만** (3-3절) · 사용자 검증 **미실시** |
| AS-IS/TO-BE, 핵심 플로우, 상태 전이 다이어그램 | ✅ 받음 · **공개** `step03_service-planning/assets/` |
| ADD-01 캡처 JPG | ✅ 받음 · **비공개** (별도 검토 전 공개 안 함) |
| 그래프 원본 PNG | ✅ 받음 · 내부. 공개본은 기존 것 유지 |
| STEP 02 문서 3개 | 묶음 안의 파일이 기존과 같음 → 기존 공개 익명본 유지 |
| 4C-2B·8장 HTML 편집 원본 | ❌ 묶음에 없음 · 복원 보류 |
