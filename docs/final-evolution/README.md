# Seat Swap — 최종 발전 단계 자료 (Final Evolution)

강사 피드백과 추가 사용자 리서치를 반영해 포트폴리오를 최종 발전시키는 단계의 자료입니다.
이 단계의 목적은 시각 디자인보다 **서비스 기획 · 문제 발견 · 사용자 리서치 · UX 설계 역량을 증명**하는 것입니다.

- 기존 `docs/*.md` (STEP 2A~4C-2A 기록)는 그대로 두고, 이 단계의 자료만 이 폴더에 모읍니다.
- 기능·디자인 수정은 사용자 검증 결과가 나온 뒤(STEP 05B 이후) 진행합니다.

## 브랜치

| 브랜치 | 역할 | 이번 단계 처리 |
|---|---|---|
| `main` | 최초 원본 (10장 프로토타입 + X 리서치) | 변경 없음 |
| `claude/great-clarke-h5oo7l` | STEP 2A~4C-2A 작업 (src · tools · verify · dist) | 변경 없음 (보존) |
| `claude/gracious-ritchie-njuftk` | STEP 05A 1차 진단 (v1 10장 → v2 8장) | 변경 없음 (기록으로 보존) |
| **`claude/seat-swap-final-evolution`** | **최종 발전 작업 브랜치** (`great-clarke` 최신 커밋에서 분기) | 백업 · 문서 정리 · QA 추가 |

## 폴더 구성

| 경로 | 내용 | 상태 |
|---|---|---|
| [`00_inventory/MATERIALS_INVENTORY.md`](00_inventory/MATERIALS_INVENTORY.md) | 자료 목록: 무엇이 어디에 있고, 무엇이 빠졌는지 (파일명·경로 포함) | ✅ |
| [`00_inventory/PRIVACY.md`](00_inventory/PRIVACY.md) | 공개 저장소에 올리지 않을 자료 규칙 | ✅ |
| `step01_project-audit/` | STEP 01 Final Project Audit | ⏳ 문서 받아야 함 |
| `step02_research-evidence/` | STEP 02 Research & Evidence | ⏳ 문서 받아야 함 |
| `step03_service-planning/` | STEP 03 Service Planning & UX Strategy | ⏳ 문서 받아야 함 |
| `step04a_validation-prep/` | STEP 04A User Validation Preparation | ⏳ 문서 받아야 함 |
| [`step05a_pre-validation-audit/`](step05a_pre-validation-audit/) | STEP 05A 진단·QA·관찰 기준 | ✅ |
| [`step05b_handoff-refinement/`](step05b_handoff-refinement/) | STEP 05B 자료 통합 · 원본 탐색과 복원 위험 · 개인정보·히스토리 · QA 반영 계획 · 장별 포트폴리오 계획 | ✅ 계획 (기준 버전 변경 없음) |
| [`SOURCE_INDEX.md`](SOURCE_INDEX.md) | 모든 자료의 출처·공개 여부·위치 색인 | ✅ |
| [`evidence/`](evidence/) | 자동 점검 실행 결과 | ✅ 2026-12-08 실행분 |
| `../../archive/pre-validation-baseline-2026-12-08/` | Baseline v2 (8장·16장) 백업 | ✅ |

## 기준 버전 (Baseline v2)

| | 파일 | sha256 |
|---|---|---|
| 8장 핵심본 | `archive/pre-validation-baseline-2026-12-08/core-8p/seat-swap-curated.html` | `0d77b123…` |
| 16장 전체본 | `archive/pre-validation-baseline-2026-12-08/full-16p/ticket-exchange-portfolio.html` | `89869c97…` |

## STEP 05A 문서
1. [진단 보고서](step05a_pre-validation-audit/STEP05A_Pre-Validation_Audit.md): 현황, 백업, QA, 기준 버전, 문제, 계획
2. [관찰 항목 정의 (Q1~Q6)](step05a_pre-validation-audit/OBSERVATION_GUIDE.md): 사용자 검증 때 볼 항목과 기준. 발견된 사실과 가설을 구분
3. [부록: v1(10장) 첫 진단](step05a_pre-validation-audit/appendix_v1-10p_audit.md)

## STEP 05B 문서 (2026-12-08)

> 위 폴더 표의 `step02_research-evidence/`는 STEP 05B에서 **일부 채워졌습니다** (STEP 02 문서, 직접 인용 자료, 익명화 엑셀 2개, 그래프). STEP 01·03·04A는 아직 받지 못했습니다.

1. [개요와 결정 사항](step05b_handoff-refinement/README.md)
2. [자료 통합 결과](step05b_handoff-refinement/01_MATERIALS_INTEGRATION.md)
3. [편집 원본 탐색과 복원 위험](step05b_handoff-refinement/02_SOURCE_SEARCH_AND_RESTORATION_RISK.md): 복원 보류
4. [개인정보와 히스토리 노출](step05b_handoff-refinement/03_PRIVACY_AND_HISTORY_EXPOSURE.md): 히스토리 재작성 보류
5. [QA 반영 계획](step05b_handoff-refinement/04_QA_REFINEMENT_PLAN.md)
6. [포트폴리오 발전 계획 (장별)](step05b_handoff-refinement/05_PORTFOLIO_EVOLUTION_PLAN.md)

### STEP 05B 후속 (2026-12-08)

7. [STEP 01~04A 묶음 연결](step05b_handoff-refinement/06_STEP01-04A_HANDOFF_LINKAGE.md): Internal-Reference는 비공개 참조, 다이어그램 3장 공개(`step03_service-planning/assets/`). STEP 01·03·04A 폴더는 공개 문서 없이 README에 요약 연결만 있습니다.

### STEP 06 초안 (2026-12-08)

8. [제출용 1장·3장 PDF 초안](step06_submission-drafts/README.md): 1장 = X-17 + 양방향 비교 화면, 3장 1쪽 = X-04. 초안 표시와 「기간 확인 필요」·「공개 링크 확정 전」이 남아 있고, 사용자 검증은 미실시로 적었습니다.
9. [1장·3장 디자인 재구성 계획](step06_submission-drafts/DESIGN_REFINEMENT_PLAN.md): 4C-2B 디자인 시스템 재사용. 계획만 있고, 제작은 검증과 v3 이후입니다.

### STEP 07 웹 포트폴리오 V3 (2026-12-08)

10. [V3 변경 기록 · 비교 화면 · QA](step07_v3/README.md): `v3/` 폴더의 8장·16장 HTML. 기준본(`archive/pre-validation-baseline-2026-12-08/`)은 그대로 두고 `tools/v3/build_v3.py`로 다시 만듭니다. 실제 공개글 인용 7건(글 ID·출처·열람일 표시), 기존 방식 비교, 용어 정리, 부록 B 응답 시간 초과. 사용자 검증은 미실시입니다.
11. [Q6 기본값 ↔ 문구 개선안](step07_v3/Q6_DEFAULTS_VS_COPY.md): V3에서 바꾸지 않고 따로 관리. 테스트 T01 뒤 결정합니다.
