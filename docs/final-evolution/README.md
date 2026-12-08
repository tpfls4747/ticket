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
