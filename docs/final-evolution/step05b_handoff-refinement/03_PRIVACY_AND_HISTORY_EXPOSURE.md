# 03 · 리서치 개인정보와 GitHub 히스토리 노출 범위

STEP 05B · 2026-12-08 · **히스토리 재작성은 하지 않았습니다.** 이번 단계에서는 공개용 익명본을 추가하고 노출 범위를 기록만 했습니다.

## 1. 이번에 한 일

| 할 일 | 결과 |
|---|---|
| X 리서치 엑셀 공개용 익명본 | [`step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx`](../step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx). 글 링크 21개, 제외 후보 URL 16개, 공연명 17종 제거. 자세한 검증은 [01 문서 1절](01_MATERIALS_INTEGRATION.md) |
| 증거 매트릭스 공개용 익명본 | [`…/Seat-Swap-Research-Evidence-Matrix_public.xlsx`](../step02_research-evidence/data/Seat-Swap-Research-Evidence-Matrix_public.xlsx). 원문 링크 23개, 캡처 파일명 제거 |
| STEP 02 문서 | 개인 계정 정보(`account_id=personal`, 파일 ID)가 담긴 내부 자료실 링크 2개 제거 |
| 내부 원본 | 공개 저장소에 올리지 않음. 사용자 보관본이 기준. 작업 공간 사본은 `private/`(gitignore)에만 있음 |
| 저장소 루트의 `Seat-Swap-X-Research.xlsx` | **손대지 않음**. 지우는 커밋을 만들어도 히스토리에는 남기 때문에, 처리 방법은 아래 3절에서 결정 |

## 2. 현재 노출 범위 (조회 기준 2026-12-08)

저장소는 **공개**(`visibility: public`), 포크 0개입니다.

### 노출된 정보

| 파일 | 담긴 식별 정보 |
|---|---|
| `Seat-Swap-X-Research.xlsx` (git 객체 `a1ebced2…`, 모든 브랜치에서 같은 내용) | X 계정 핸들 **고유 29개** (표본 19 + 제외 기록 10), 게시글 URL **37개** (표본 21 + 제외 16), 공연명 17종, 게시일, 분류 메모 |
| 그 밖의 텍스트 파일 | 모든 브랜치에서 핸들·게시글 URL·번개장터 URL을 검색했더니 **0건**. 노출은 이 엑셀 하나에 한정됨 |
| 증거 매트릭스 원본, 번개장터 URL 2개 | 저장소에 올라간 적 없음 |

### 이 파일이 들어 있는 곳

| 브랜치 | 경로 | 들어온 커밋 |
|---|---|---|
| `main` | `Seat-Swap-X-Research.xlsx` | `434a39a` x research |
| `claude/great-clarke-h5oo7l` | 같음 | `434a39a`에서 물려받음 |
| `claude/gracious-ritchie-njuftk` | 같음 + `archive/2026-12-08_pre-validation-baseline/Seat-Swap-X-Research.xlsx` | 사본은 `b6572dd` |
| `claude/seat-swap-final-evolution` | `Seat-Swap-X-Research.xlsx` | `434a39a`에서 물려받음 |

브랜치에서 파일을 지워도 커밋 `434a39a`, `b6572dd` 등을 통해 원본을 계속 내려받을 수 있습니다. GitHub의 커밋 화면이나 raw 주소, 이미 복제한 사람의 로컬 사본에도 남습니다.

### 위험 정도

- 담긴 것은 **공개 게시글**의 계정과 주소입니다. 비공개 대화나 연락처는 아닙니다.
- 다만 「누가 어떤 공연의 표를 교환하려 했는지」를 연구 목적 밖에서 한곳에 모아 공개하고 있습니다.
- 원문 작성자가 글을 지웠어도(12/08 재열람 0/21) 링크 목록은 남습니다.

공개 포트폴리오 저장소에는 맞지 않는 상태입니다. 제거를 권장합니다.

## 3. 정리 방법 (승인 뒤 진행)

| 단계 | 내용 | 되돌릴 수 있나 |
|---|---|---|
| A. 현재 브랜치에서 교체 (가벼움) | 새 커밋으로 루트 엑셀을 지우고 익명본만 남김. **히스토리에는 남음** | 예 |
| B. 히스토리에서 제거 (근본) | `git filter-repo --invert-paths --path Seat-Swap-X-Research.xlsx --path archive/2026-12-08_pre-validation-baseline/Seat-Swap-X-Research.xlsx`(또는 BFG)로 모든 브랜치를 다시 씀 → 4개 브랜치 모두 강제 푸시 | **아니요**. 커밋 ID가 전부 바뀜 |
| C. GitHub 쪽 정리 | B 뒤에도 옛 커밋은 캐시에 남을 수 있음 → GitHub Support에 「sensitive data removal」 요청(저장소, 옛 커밋 ID 첨부). 열려 있는 PR이 있으면 닫기 | — |
| D. 대안 | 저장소를 잠시 비공개로 돌리거나, 정리된 히스토리로 새 공개 저장소를 만들고 지금 저장소는 비공개로 보관 | 예 |

### B를 할 때 영향

- 모든 커밋 ID가 바뀝니다. `main` 커밋 `434a39a`와 STEP 문서들에 적힌 커밋 ID 기록이 실제와 달라집니다. 대응표를 남겨야 합니다.
- 「원본 보존」 원칙과 부딪힙니다. 원본 HTML 파일은 그대로 남지만 **커밋 자체가 바뀝니다**. 실행 전에 저장소 전체를 `git clone --mirror`로 떠서 비공개로 보관해야 합니다.
- 클라우드 세션의 브랜치 규칙상 강제 푸시는 사용자의 명시적 승인이 있어야 합니다.

### 권장 순서

1. 지금(완료): 익명본 추가, 노출 범위 기록.
2. 다음 단계, 사용자 승인 뒤: **D-비공개 전환** 또는 **B+C**를 고릅니다. 공개 링크를 이미 제출처에 냈다면 D(새 저장소)가 덜 혼란스럽습니다.
3. 정리 뒤에는 루트 엑셀 대신 익명본 경로만 문서에 남깁니다.

## 4. 앞으로의 규칙 (PRIVACY.md 보강)

- 원문 URL·계정 핸들·캡처 원본·인터뷰 녹취와 전사는 `private/`나 저장소 밖에만 둡니다.
- 엑셀을 공개하기 전에는 파일 내부 XML 전체를 검색합니다(`x.com/`, `bunjang`, `HYPERLINK`, `@`). 01 문서에 쓴 방법과 같습니다.
- 인터뷰 결과는 참가자 ID(P1…)와 익명 요약만 올립니다. 직접 인용은 개인을 알아볼 수 없는 문장만 동의 범위 안에서 씁니다.
