"""V3 content patches for the 8-page core deck. Text only inside the existing layout and tokens."""
from rep import R
from parts import quote, quote_on_purple, chip, SRC_ADD

def p02(t):
    t = R(t, 'border-radius: 32px; padding: 40px 44px; color: #FFFFFF; display: flex; flex-direction: column; gap: 26px"><span style="font-size: 14px; font-weight: 700; letter-spacing: 1px; color: #C9BFFF">출발점',
          'border-radius: 32px; padding: 40px 44px; color: #FFFFFF; display: flex; flex-direction: column; gap: 20px"><span style="font-size: 14px; font-weight: 700; letter-spacing: 1px; color: #C9BFFF">출발점')
    t = R(t, '<p style="margin: 0; font-size: 28px; font-weight: 700; line-height: 1.5">같은 회차에 떨어진',
          '<p style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.5">같은 회차에 떨어진')
    # 문제 정의 문장을 STEP 01/02와 맞춘다 (보라 카드의 빈 공간)
    t = R(t, '조건이 맞는 사람을 찾기 어려웠어요.</p>',
          '조건이 맞는 사람을 찾기 어려웠어요.</p>'
          '<div data-v3="problem" style="display: flex; flex-direction: column; gap: 6px; padding: 14px 20px; border-radius: 16px; background: rgba(255, 255, 255, 0.12)">'
          '<span style="font-size: 13px; font-weight: 700; color: #C9BFFF">그래서 정의한 문제 · X 교환글 21건 분류 뒤</span>'
          '<b style="font-size: 19px; line-height: 1.5">두 사람의 조건이 서로 맞는지 제안 전에 판단하기 어렵고,<br>합의한 뒤의 진행과 결과는 글에 남지 않아요</b></div>')
    # 가설별 근거 줄: 숫자·인용·정책 출처를 붙인다
    t = R(t, '>교환글 21건 · 평균 조건 3.86개<',
          '>21건 중 16건이 회차와 구역을 함께 적음 · 평균 조건 3.86개 · 지금은 글을 읽고 직접 대조<')
    t = R(t, '>가정 · X 글의 안전 표현은 1건뿐이라 근거로 쓰지 않았어요<',
          '>가정 · 안전 표현은 1건(X-18 「모든인증가능」)뿐이라 근거로 쓰지 않았어요<')
    t = R(t, '>가정 · 21건 중 18건은 교환 방식을 적지 않았어요<',
          '>가정 · 18건은 교환 방식 미기재 · 취소 후 재예매는 상품마다 마감·수수료가 달라요 (NOL티켓 약관)<')
    return t

def p03(t):
    # X-04: 회차를 바꾸면서도 좌석 범위는 남는다 (보라 카드 빈 공간)
    t = R(t, '21건 모두 조건을 2개 이상 걸었어요 (최소 2개 · 최대 6개)</span>',
          '21건 모두 조건을 2개 이상 걸었어요 (최소 2개 · 최대 6개)</span>'
          + quote_on_purple('이사가야해요…', 'X-04', note='이사 때문에 회차를 바꾸면서도 중앙 블록의 열 범위와 차액 정산 여부를 함께 적었어요'))
    t = R(t, '<span style="font-size: 15px; color: #4A4F5C">회차와 구역은 거의 모든 글의 1차 기준이에요</span>',
          '<span style="font-size: 15px; color: #4A4F5C"><b style="color: #3A26C4">16 / 21건 (76.2%)</b>이 회차와 구역을 함께 적었어요 · 두 조건이 1차 기준이에요</span>')
    # 분류 메모의 재구성 표현 대신 원문 발췌
    old = t[t.index('<div style="display: flex; flex-wrap: wrap; gap: 6px"><span style="font-size: 14px; font-weight: 700; color: #3A26C4; background: #F0EDFF; padding: 5px 10px; border-radius: 999px">‘비슷한 좌석’'):t.index('분류 메모 기준</span>') + len('분류 메모 기준</span>')]
    q = lambda s, i: (f'<span style="display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: 700; color: #191B22">'
                      f'<span style="font-size: 12px; font-weight: 700; color: #3A26C4; background: #E3DDFF; padding: 3px 7px; border-radius: 6px; white-space: nowrap">{i}</span>「{s}」</span>')
    t = R(t, old, '<div style="display: flex; flex-direction: column; gap: 6px">' + q('비슷한 자리', 'X-05') + q('양일 다 오른쪽이라서 구해요ㅜㅜ', 'X-14')
          + '</div><span style="font-size: 13px; color: #5F6370">원문 발췌 · 11.18 열람 (12.08 재열람 불가)</span>')
    t = R(t, '연락은 DM·오픈채팅 17건', 'DM·오픈채팅 연락을 요청한 글 17건 (이후 진행은 알 수 없음)')
    t = R(t, '· 명시적 연석 요청 0건 (원문 미확보 글 제외) → 실험 기능으로 분리 (07장)',
          '· X 표본의 명시적 연석 요청 0건 · 표본 밖 공개사례 1건(ADD-01)은 탐색 근거일 뿐 수요 근거가 아니에요 → 실험 기능 (07장)')
    return t

def compare_row(items, ours, cols='repeat(3, minmax(0, 1fr)) minmax(0, 1.2fr)'):
    """기존 방식 vs Seat Swap: 흰 카드 + 시연 칩 / 보라 카드 (04장 단계 칩 문법)."""
    cell = lambda h, b: (f'<div style="background: #FFFFFF; border: 1px solid #E6E8EC; border-radius: 14px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px">'
                         f'{chip(h, "demo")}<span style="font-size: 14px; line-height: 1.45; color: #4A4F5C">{b}</span></div>')
    return (f'<div data-v3="compare" style="display: grid; grid-template-columns: {cols}; gap: 10px">'
            + ''.join(cell(h, b) for h, b in items)
            + f'<div style="background: #5B3DF5; border-radius: 14px; padding: 12px 16px; display: flex; flex-direction: column; gap: 6px; color: #FFFFFF">'
            f'<span style="align-self: flex-start; font-size: 12px; font-weight: 700; color: #3A26C4; background: #FFFFFF; padding: 4px 8px; border-radius: 6px">{ours[0]}</span>'
            f'<span style="font-size: 14px; font-weight: 700; line-height: 1.45">{ours[1]}</span></div></div>')

EXISTING = [('기존 · X 자유문·DM', '글을 읽고 내 조건과 직접 대조해요. 연락 뒤의 진행과 결과는 글에 남지 않아요 (결과 확인 0/21)'),
            ('기존 · 취소 후 재예매', '상품마다 취소 마감·수수료가 달라요 (NOL티켓 약관). 원하는 좌석을 다시 잡는다는 보장이 없어요'),
            ('기존 · 양도·재판매 플랫폼', '한 장을 넘기고 사는 절차예요. 두 사람의 좌석·회차 조건을 맞교환하는 비교는 없어요')]
OURS = ('Seat Swap의 차이 · 설계 가설', '두 사람의 필수 조건을 함께 대조하고, 상대 수락과 티켓 변경을 나눠 보여 주며, 예매처 안에서 처리해요')

def p04(t):
    t = R(t, 'padding: 80px 36px 30px; display: flex; flex-direction: column; justify-content: center; gap: 28px">',
          'padding: 76px 36px 24px; display: flex; flex-direction: column; justify-content: center; gap: 16px">')
    t = R(t, '이 붙고, 이후 같은 단계를 따라요 (07장)</span></div></section>',
          '이 붙고, 이후 같은 단계를 따라요 (07장)</span></div>' + compare_row(EXISTING, OURS) + '</section>')
    t = R(t, '관객은 필수와 선호를 섞어 적어요 (03장 인사이트)', '근거 · 18/21건이 허용 범위를 함께 적음 · X-05 「비슷한 자리」')
    t = R(t, '교환 과정과 결과가 보이지 않던 문제 (결과 확인 0건)', '근거 · 21건 모두 결과 확인 불가 · 합의와 티켓 변경은 다른 사건')
    t = R(t, '손해 없는 시도여야 시작할 수 있다는 가설', '가설 · 취소 후 재예매와 달리 실패해도 원래 좌석이 남아야 시도해요')
    return t

def p05(t):
    t = R(t, '전후 비교에 동의해야 보낼 수 있어요</span></span></li></ol>',
          '전후 비교에 동의해야 보낼 수 있어요</span></span></li></ol>'
          '<div data-v3="evidence" style="display: flex; flex-direction: column; gap: 10px; margin-top: 8px">'
          '<span style="font-size: 14px; font-weight: 700; color: #5F6370">이 화면이 받는 조건 · 공개 교환글에서</span>'
          + quote('양일 다 오른쪽이라서 구해요ㅜㅜ', 'X-14', note='같은 회차는 지키고 구역만 바꾸려는 글 → 회차는 필수, 구역은 따로 지정') +
          '</div>')
    # 장면 이름을 앱의 상태 문구(후보 찾는 중)와 맞춘다
    t = R(t, 'aria-label="매칭 대기 크게 보기"', 'aria-label="후보 찾는 중 크게 보기"')
    t = R(t, 'line-height: 1.35">매칭 대기</figcaption>', 'line-height: 1.35">후보 찾는 중</figcaption>')
    t = R(t, '"title": "매칭 대기"', '"title": "후보 찾는 중"')
    return t

def p06(t):
    # X-17: 지금은 상대 티켓을 DM으로 묻는다 → 비교 화면의 근거 (오른쪽 열 빈 공간)
    t = R(t, "캐스팅은 해당 공연에서만</span></div></div>",
          "캐스팅은 해당 공연에서만</span>"
          + quote('디엠으로 날짜랑 대략적인 좌석 위치 알려주세요', 'X-17', size=16, pad='12px 14px',
                  note='지금은 상대 티켓을 DM으로 묻고 직접 대조해요 → ② 비교 화면의 근거') + "</div></div>")
    t = R(t, '상태별 화면·예외 6종 → 전체 보기 부록 A·B', '상태별 화면 → 부록 A · 예외 6종과 응답 시간 초과 → 부록 B')
    return t

PAIR_NOTE = "X 표본의 명시적 연석 요청은 0건 · 두 글은 탐색 근거일 뿐 수요 근거가 아니라 실험 기능으로 두었어요."

def pair_quotes(size=14):
    return ('<div data-v3="pair-quotes" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">'
            + quote('친구들이랑 같이보고싶어요ㅠㅠ제발….', 'X-16', src='X 공개글 · 11.18 열람', size=size, pad='10px 12px', note='같은 구역 · 옆자리는 안 적음')
            + quote('진짜 친구랑 연석 앉고 싶어서 교환 구해요', 'ADD-01', src='표본 밖 · 번개장터 · 12.08 열람', size=size, pad='10px 12px', bg='#FFF1E6', note='연석을 직접 밝힘')
            + '</div>')

def p07(t):
    t = R(t, 'padding: 26px 28px; display: flex; flex-direction: column; gap: 14px"><b style="font-size: 20px">모으는 방향',
          'padding: 24px 28px; display: flex; flex-direction: column; gap: 10px"><b style="font-size: 20px">모으는 방향')
    t = R(t, "<span style=\"font-size: 13px; line-height: 1.5; color: #5F6370\">'교환 제안 받기'를 켠 관객에게만 제안할 수 있다고 가정했어요. X 표본에서 명시적 연석 요청은 0건이라 실험 기능이에요.</span>",
          pair_quotes() + f'<span style="font-size: 13px; line-height: 1.5; color: #5F6370">{PAIR_NOTE}</span>')
    return t

TASKS = 'T01 조건 입력 · T02 양방향 비교 · T03 상태 판단 · T04 연석'

def plan_block(bg='#FFFFFF', limit=True):
    return (f'<div data-v3="test-plan" style="margin-top: 18px; display: flex; flex-direction: column; gap: 8px; padding: 14px 16px; border-radius: 14px; background: {bg}">'
            f'<span style="display: flex; gap: 8px; align-items: center"><b style="font-size: 16px">사용성 테스트 · 진행안만 준비</b>{chip("미실시", "check")}</span>'
            f'<span style="font-size: 14px; line-height: 1.55; color: #4A4F5C">3~5명 · 10~15분 · {TASKS}<br>가설 H01~H06 · 심각도 S1~S3 · 기록 양식은 아직 비어 있어요</span></div>'
            + ('' if not limit else
            '<div data-v3="source-limit" style="margin-top: 10px; display: flex; flex-direction: column; gap: 4px">'
            '<b style="font-size: 14px; color: #6B3A12">근거의 한계</b>'
            '<span style="font-size: 14px; line-height: 1.55; color: #4A4F5C">X 원문 21건은 12.08 재열람 불가 → 11.18 열람 기록과 분류표 기준 · 1인 분류 · 목표 50건 중 21건 · 인용은 공개글 발췌이고 인터뷰 발언이 아니에요</span></div>'))

def p08(t):
    t = R(t, '<span style="margin-top: auto; font-size: 15px; line-height: 1.6; color: #6B3A12">그래서 효과를 주장하지 않아요.',
          plan_block() + '<span style="margin-top: auto; font-size: 15px; line-height: 1.6; color: #6B3A12">그래서 효과를 주장하지 않아요.')
    t = R(t, '<li style="font-size: 14px; line-height: 1.5">NOL 약관·공연별 안내 원문 확인</li><li style="font-size: 14px; line-height: 1.5">교환 경험자 인터뷰</li><li style="font-size: 14px; line-height: 1.5">사용성 테스트 3~5명 · 수락과 완료의 구분 이해도, 조건 등록 완료율</li>',
          '<li style="font-size: 14px; line-height: 1.5">공연별 교환 허용·자격 정책 확인 (약관은 상품별 취소 마감·수수료까지 확인)</li><li style="font-size: 14px; line-height: 1.5">교환 경험자 인터뷰 · 사용성 테스트 3~5명 (T01~T04)</li><li style="font-size: 14px; line-height: 1.5">결과에 따라 개선 우선순위 P0~P2 결정 · 이 버전은 테스트 전 기준본과 분리</li>')
    return t

PAGES = {2: p02, 3: p03, 4: p04, 5: p05, 6: p06, 7: p07, 8: p08}
