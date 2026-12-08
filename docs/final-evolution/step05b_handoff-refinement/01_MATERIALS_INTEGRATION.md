# 01 · 기획 자료 통합 결과

STEP 05B · 2026-12-08 · 기존 문서는 삭제하거나 덮어쓰지 않았습니다. 새 파일을 더하고, 이번 작업에서 만든 안내 문서(README·목록)에는 갱신 내용을 덧붙이기만 했습니다.

## 1. 받은 자료와 둔 위치

요청에는 「STEP 01~04A 통합 ZIP」이라고 되어 있었지만, 실제로 받은 것은 **파일 3개와 그래프 이미지 1개**입니다. ZIP은 오지 않았습니다.

| 받은 자료 | 공개 저장소에 둔 것 | 공개본에서 바뀐 점 | 내부 원본 |
|---|---|---|---|
| `Seat-Swap-Research-and-Problem-Definition.md` (STEP 02) | [`step02_research-evidence/STEP02_Research_and_Problem_Definition.md`](../step02_research-evidence/STEP02_Research_and_Problem_Definition.md) | 개인 계정 정보(`account_id`)가 담긴 내부 자료실 링크 2개를 파일 안내로 바꿈. 그래프 경로 변경. 공개용 사본 안내문 추가. 본문과 수치는 원본과 같음 | `private/2026-12-08_step05b-uploads/` |
| `Seat-Swap-Direct-Quote-Kit.md` (직접 인용 자료) | [`step02_research-evidence/Seat-Swap-Direct-Quote-Kit.md`](../step02_research-evidence/Seat-Swap-Direct-Quote-Kit.md) | 원본 그대로에 공개용 사본 안내문만 추가. 원본도 계정·URL을 담지 않도록 쓰여 있었음 | 같은 곳 |
| `Seat-Swap-Research-Evidence-Matrix.xlsx` (증거 매트릭스, 5개 시트) | [`step02_research-evidence/data/Seat-Swap-Research-Evidence-Matrix_public.xlsx`](../step02_research-evidence/data/Seat-Swap-Research-Evidence-Matrix_public.xlsx) | 「게시글 출처와 확인 상태」 시트의 원문 링크 23개(X 21, 번개장터 2)와 캡처 파일명을 「비공개」로 바꿈. 문서 속성의 작성자 정보 삭제. 다른 시트는 그대로 | 같은 곳 |
| 그래프 이미지 (채팅에 붙은 webp, 2000×1108) | [`step02_research-evidence/assets/Seat-Swap-Research-Chart.png`](../step02_research-evidence/assets/Seat-Swap-Research-Chart.png) | PNG로 바꾸기만 함. 화면에 개인정보 없음 | 같은 곳 (`chart-as-received.webp`) |
| (저장소 기존 파일) `Seat-Swap-X-Research.xlsx` | [`step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx`](../step02_research-evidence/data/Seat-Swap-X-Research_public.xlsx) | 「교환글 분류」의 글 링크 21개와 공연명 17종, 「검색 및 제외 기록」의 후보 URL 16개를 「비공개」로 바꿈. 메모에 나온 공연명도 가림. 집계 수식은 그대로 두고 다시 계산함 | 저장소 루트의 원본 파일(손대지 않음, [03 문서](03_PRIVACY_AND_HISTORY_EXPOSURE.md) 참고) |

**`private/` 폴더**는 `.gitignore`(`private/`, `**/private/`)로 커밋에서 빠지는 것을 `git check-ignore`로 확인했습니다. 이 클라우드 작업 공간은 세션이 끝나면 사라지므로, 원본은 지금처럼 **사용자 PC와 개인 드라이브에 보관하는 것이 기준**입니다. `private/` 사본은 작업 편의용입니다.

### 익명본 검증

| 확인 | 결과 |
|---|---|
| 파일 내부 XML 전체에서 `x.com/…`, `bunjang`, `HYPERLINK`, `chatgpt`, 계정 핸들, 캡처 파일명 검색 | 두 파일 모두 **0건** (X 리서치 익명본에 남은 `site:x.com`은 검색 방법 설명이라 그대로 둠) |
| 문서 속성(작성자·최종 수정자) | 비움 |
| X 리서치 「정량 요약」 수식을 LibreOffice로 다시 계산 | 유효 표본 21, 명시적 연석 0, 불안·안전 표현 1 (4.76%), 평균 조건 3.857, 최근 6개월 20 → **원본과 같음** |
| 남은 정보 | 리서치 ID, 게시일, 공연 유형, 조건 태그, 분류 메모. 짧은 인용과 게시일을 함께 검색하면 게시물을 찾을 가능성은 남아 있음 (인용 자료 원본에도 적혀 있는 한계) |

## 2. 직접 인용 강조 방식 (강사 피드백 반영)

강사 피드백 「실제 사용자 직접 인용」을 반영해, 인용을 자료의 맨 앞에 둡니다.

- **인용 자료**: 인용 8개(X-04·05·14·16·17·18, ADD-01·02)마다 상황, 해석, 가설, 적용 화면, 검증 질문이 붙어 있습니다. 공개본에 그대로 실었습니다.
- **증거 매트릭스 「설계 근거 매트릭스」 시트**: `인용 → 관찰 → 페인 포인트 → 인사이트 → 설계 가설 → 적용 화면 → 검증 여부 → 추가 검증`이 한 줄로 이어집니다. 포트폴리오에서 인용과 화면을 연결할 때 이 시트를 기준으로 씁니다. 배치 계획은 [05 문서](05_PORTFOLIO_EVOLUTION_PLAN.md)에 있습니다.
- **표기 원칙** (인용 자료 원본을 따름)
  - 인용은 리서치 ID와 함께 씁니다.
  - X 인용은 「11/18 열람 기록에서 발췌, 12/08 재열람 불가」, 번개장터 인용은 「보충 사례, 21건 집계 제외」를 붙입니다.
  - 인용 옆의 해석은 「가설」로 표시합니다.
- **사실과 다르게 쓰지 않을 것**: 이 인용들은 **공개 게시글의 문장**입니다. 인터뷰 참가자의 발언이 아닙니다. 「사용자 인터뷰에서」나 「테스트 참가자가」 같은 표현은 쓰지 않습니다. 실제 인터뷰 인용은 STEP 04B 검증 뒤에 별도로 추가합니다.

## 3. 받지 못한 자료 (이번 단계에서 비어 있음)

| 자료 | 언급된 곳 | 받으면 둘 곳 |
|---|---|---|
| STEP 01 최종 프로젝트 감사 문서 | STEP 02 문서의 「기준 자료」 | `step01_project-audit/STEP01_Final_Project_Audit.md` |
| STEP 03 서비스 기획·UX 전략 문서 | STEP 02 문서 5절 | `step03_service-planning/STEP03_Service_Planning_UX_Strategy.md` |
| STEP 04A 사용자 검증 준비 문서 (인터뷰 스크립트 등) | STEP 04A 요청 | `step04a_validation-prep/STEP04A_User_Validation_Prep.md` (질문 10개는 증거 매트릭스 「사용자 검증 질문」 시트에 있음) |
| ADD-01 익명 캡처 JPG (`Seat-Swap-ADD-01-Quote-Capture.jpg`) | 인용 자료 「현장 캡처」, 매트릭스 출처표 | 공개 전 검토 후 `step02_research-evidence/assets/` (계정·프로필·좌석·거래 정보가 가려졌는지 확인 필요) |
| AS-IS/TO-BE, 유저 플로우, 상태 다이어그램 이미지 | STEP 04A 요청의 `05_Visual_Assets` | `step03_service-planning/assets/` |
| 원본 그래프 PNG (`Seat-Swap-Research-Chart.png`) | STEP 02 문서 | 지금은 채팅의 webp를 PNG로 바꿔 대신 씀. 원본을 받으면 교체 |

이 목록은 [SOURCE_INDEX.md](../SOURCE_INDEX.md)와 [자료 목록](../00_inventory/MATERIALS_INVENTORY.md)에도 반영했습니다.

## 4. 기존 자료와 비교해 달라진 사실 (확인 결과)

| 항목 | 기존 (8장·16장, 4C-2B) | 새 STEP 02 자료 | 처리 |
|---|---|---|---|
| 연석 근거 | 「명시적 연석 요청 0건 → 근거 없음」 | X 21건 중 0건은 같음. **보충 사례 2건 중 1건(ADD-01)이 명시적 연석 동기** | 「0건」은 유지하되, 보충 사례가 있지만 수요 규모의 근거는 아니라는 점을 덧붙임 (05 문서 8장 07 계획) |
| 문제 정의 | 「상대를 찾는 일부터 막혀요」 (탐색·신뢰·실행 가설 3개) | 「조건을 한꺼번에 읽고 상대 표와 대조해야 한다」 | 포트폴리오 02장 문장을 STEP 02 정의에 맞추는 안 (05 문서) |
| 연락·방식 | 「연락은 DM·오픈채팅 17건」 | 「연락 절차 명시 17건, 연락 채널과 실제 거래 방식은 구분」 | 문장만 바꾸면 되는 수준 |
| 정책 근거 | 「공식 확인 0건」 | NOL 이용정책 페이지 1건 확인 (취소 마감·수수료 차이) | 05 정책 화면에 출처와 함께 반영할 수 있음. 교환 허용 여부는 여전히 확인 필요 |
| 수치 | 21건 · 3.86 · 19/18/10/7 · 18건 미기재 | 같음 | 수치는 바꾸지 않음 (매트릭스 「정량 요약」과 대조 완료) |
