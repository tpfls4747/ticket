"""V3 content patches for the 16-page full deck. Text only inside the existing layout and tokens."""
from rep import R
from parts import quote, quote_on_purple, chip, fact, SRC_X, SRC_CHIP
import patches_8p as P8
from parts import SRC_CHIP_DARK as P8_SRC_DARK

def asis(now_html, ours, dark=False):
    """AS-IS → TO-BE 한 쌍 (04장 단계 칩 문법을 카드 안에 축소)."""
    line = 'rgba(255, 255, 255, 0.16)' if dark else '#E6E8EC'
    sub = '#C4C8D0' if dark else '#4A4F5C'
    strong = '#C9BFFF' if dark else '#3A26C4'
    return (f'<div data-v3="as-is-to-be" style="margin-top: auto; display: flex; flex-direction: column; gap: 8px; padding-top: 12px; border-top: 1px solid {line}">'
            f'<span style="display: flex; gap: 8px; align-items: baseline; font-size: 15px; line-height: 1.5; color: {sub}">{chip("지금", "demo")}<span>{now_html}</span></span>'
            f'<b style="font-size: 16px; line-height: 1.5; color: {strong}">→ {ours}</b></div>')

def q_inline(text, qid, dark=False, src=SRC_X):
    c = '#FFFFFF' if dark else '#191B22'
    return (f'<br><b style="color: {c}">「{text}」</b> <span style="{SRC_CHIP}">{qid}</span>')

def p03(t):
    t = R(t, 'padding: 32px 44px; display: flex; align-items: center; gap: 48px; color: #FFFFFF">',
          'padding: 24px 44px; display: flex; align-items: center; gap: 48px; color: #FFFFFF">')
    t = R(t, 'border-radius: 24px; padding: 32px; display: flex; flex-direction: column; gap: 14px', 'border-radius: 24px; padding: 26px 28px; display: flex; flex-direction: column; gap: 10px', 3)
    t = R(t, 'width: 52px; height: 52px; border-radius: 16px', 'width: 40px; height: 40px; border-radius: 12px', 3)
    t = R(t, '<h2 style="margin: 0; font-size: 26px; font-weight: 700; line-height: 1.4">', '<h2 style="margin: 0; font-size: 23px; font-weight: 700; line-height: 1.4">', 3)
    t = R(t, '<p style="margin: 0; font-size: 24px; line-height: 1.5; font-weight: 500">', '<p style="margin: 0; font-size: 21px; line-height: 1.5; font-weight: 500">')
    t = R(t, 'X 공개 교환글 21건은 게시글당 평균 3.86개의 조건을 걸었어요. 조건이 많을수록 맞는 상대가 줄 수 있다고 봤어요.</p>',
          'X 교환글 21건은 평균 3.86개의 조건을 걸었고, 16건이 회차와 구역을 함께 적었어요. 조건이 많을수록 맞는 상대가 줄 수 있다고 봤어요.</p>'
          + asis('X 자유문·DM으로 상대 티켓을 물어요' + q_inline('디엠으로 날짜랑 대략적인 좌석 위치 알려주세요', 'X-17', dark=True),
                 'Seat Swap · 두 사람의 필수 조건을 제안 전에 함께 대조', dark=True))
    t = R(t, '개인 간 거래에서는 상대의 이행 여부를 확인하기 어렵다고 가정했어요. X 글의 안전 관련 표현은 1건뿐이라 근거로 쓰지 않았어요.</p>',
          '개인 간 거래에서는 상대의 이행 여부를 확인하기 어렵다고 가정했어요. 안전 관련 표현은 1건뿐이라 근거로 쓰지 않았어요.</p>'
          + asis('인증 가능하다는 말로 믿음을 대신해요 (인증 의사일 뿐 피해의 증거는 아님)' + q_inline('모든인증가능', 'X-18'),
                 'Seat Swap · 수락과 티켓 변경을 나누고 처리는 예매처가'))
    t = R(t, '취소 후 재예매가 필요한 방식이라면 그 사이 다른 사람이 좌석을 잡을 수 있다고 가정했어요. X 글 21건 중 18건은 교환 방식을 적지 않았어요.</p>',
          '취소 후 재예매가 필요한 방식이라면 그 사이 다른 사람이 좌석을 잡을 수 있다고 가정했어요. 21건 중 18건은 교환 방식을 적지 않았어요.</p>'
          + asis('취소 후 재예매는 상품마다 취소 마감·수수료가 달라요 (NOL티켓 약관). 현장 직접 교환은 2건에서 언급됐어요',
                 'Seat Swap · 실패해도 원래 티켓 유지 (목표)'))
    return t

def p04(t):
    hyp = [('조건을 구조화해 입력하면 상대를 찾는 부담이 줄어들 거예요.', ('이사가야해요…', 'X-04', '회차를 바꾸면서 열 범위·차액 정산까지 함께 적음')),
           ('조건 입력을 회차 → 구역 → 열 순서로 두고, 캐스팅은 해당 공연에서만 물어요.', ('양일 다 오른쪽이라서 구해요ㅜㅜ', 'X-14', '회차는 지키고 구역만 바꾸려 함')),
           ('조건마다 필수·선호·무관을 직접 고르게 하면, 필수만 맞아도 후보로 남겨 기회를 넓힐 수 있어요.', ('비슷한 자리', 'X-05', '대안 회차 2개·고정 배우·할인 권종도 함께 적음')),
           ('예매처 안에서 처리하고 단계마다 내 티켓 상태를 보여 주면 과정의 불확실성이 줄어들 거예요.', ('디엠으로 날짜랑 대략적인 좌석 위치 알려주세요', 'X-17', '확인은 DM으로 넘어가고 결과는 글에 남지 않음'))]
    for h, (q, i, n) in hyp:
        t = R(t, h + '</span></div>', h + '</span></div>' + quote(q, i, size=15, pad='10px 12px', note=n))
    t = R(t, '회차와 구역은 거의 모든 글에 있고, 열·캐스팅은 일부 글에만 있어요.',
          '회차와 구역을 함께 적은 글이 16건(76.2%)이고, 열·캐스팅은 일부 글에만 있어요.')
    t = R(t, "'비슷한 좌석', '○열까지 허용', '선호' 같은 표현 (분류 메모 기준)", '허용 범위·우선순위를 함께 적은 글 (분류 메모 기준)')
    t = R(t, '연락은 DM·오픈채팅으로 넘어가고(17건), 교환 방식은 18건이 적지 않았어요.',
          '17건이 DM·오픈채팅 연락을 요청했고, 교환 방식은 18건이 적지 않았어요.')
    t = R(t, '원문을 확보하지 못한 검색 발췌와 다른 플랫폼 글은 표본에서 뺐어요 → 연석 만들기는 실험 기능으로 분리 (10장)',
          '표본 밖 공개사례 ADD-01(번개장터)은 연석을 직접 밝혔지만 수요 근거로 쓰지 않아요 → 연석 만들기는 실험 기능 (10장)')
    return t

def p05(t):
    tag = '<span style="font-size: 12px; font-weight: 700; color: #4A4F5C; background: #F0F1F4; padding: 4px 8px; border-radius: 6px; white-space: nowrap">'
    for k, ids in [('인사이트 1·2', 'X-04 · X-14'), ('인사이트 3', 'X-05'), ('인사이트 4', 'X-17 · X-18'), ('연석 요청 0건', 'X-16 · ADD-01')]:
        t = R(t, tag + k + '</span>', tag + k + f'</span><span style="{SRC_CHIP}">{ids}</span>')
    return t

def p07(t):
    t = R(t, '한쪽 조건만 맞추면 상대가 원하지 않는 제안이 생겨요.</span></div>',
          '한쪽 조건만 맞추면 상대가 원하지 않는 제안이 생겨요.</span></div>'
          + quote('디엠으로 날짜랑 대략적인 좌석 위치 알려주세요', 'X-17', size=15, pad='10px 12px'))
    t = R(t, '완료로 보이면 그 뒤의 실패를 설명할 수 없어요.</span></div>',
          '완료로 보이면 그 뒤의 실패를 설명할 수 없어요.</span></div>'
          + quote('모든인증가능', 'X-18', size=15, pad='10px 12px', src='인증 의사 표현일 뿐 · 혼동의 증거는 아님'))
    t = R(t, '번에 처리하는 시스템 기능이 전제예요.</span></div>',
          '번에 처리하는 시스템 기능이 전제예요.</span></div>'
          + fact('취소 후 재예매는 상품마다 취소 마감·수수료가 달라 좌석을 다시 잡는다는 보장이 없어요', '약관 확인', 'NOL티켓 서비스 약관 · 개별 상품 기준'))
    t = R(t, '화면별 상세는 부록 A · 예외 6종은 부록 B', '화면별 상세는 부록 A · 예외 6종과 응답 시간 초과는 부록 B')
    return t

def p08(t):
    t = R(t, 'aria-label="매칭 대기 크게 보기"', 'aria-label="후보 찾는 중 크게 보기"')
    t = R(t, '<b style="font-size: 17px; color: #FFFFFF">매칭 대기</b>', '<b style="font-size: 17px; color: #FFFFFF">후보 찾는 중</b>')
    t = R(t, '"title": "매칭 대기"', '"title": "후보 찾는 중"')
    return t

def p09(t):
    t = R(t, '<span>캐스팅은 캐스팅이 있는 공연에서만 보여줘요</span></li></ul></section>',
          '<span>캐스팅은 캐스팅이 있는 공연에서만 보여줘요</span></li></ul>'
          '<div data-v3="evidence" style="margin-top: auto; display: flex; flex-direction: column; gap: 10px; padding-top: 18px; border-top: 1px solid #E6E8EC">'
          '<b style="font-size: 16px">규칙의 근거 · 공개 교환글에서</b>'
          + quote('디엠으로 날짜랑 대략적인 좌석 위치 알려주세요', 'X-17', size=16, note='상대 티켓을 DM으로 묻고 직접 대조 → 양쪽 조건을 각각 확인')
          + quote('비슷한 자리', 'X-05', size=16, note='꼭 맞아야 하는 조건과 양보할 조건이 섞여 있음 → 필수·선호 구분')
          + '</div></section>')
    return t

def p10(t):
    t = R(t, '<section style="flex: 1; background: #FFFFFF; border-radius: 32px; padding: 36px; display: flex; flex-direction: column; gap: 18px">',
          '<section style="flex: 1; background: #FFFFFF; border-radius: 32px; padding: 30px 36px; display: flex; flex-direction: column; gap: 14px">')
    t = R(t, 'border-top: 1px solid #E6E8EC; padding-top: 18px; display: flex; flex-direction: column; gap: 10px"', 'border-top: 1px solid #E6E8EC; padding-top: 14px; display: flex; flex-direction: column; gap: 8px"')
    t = R(t, "<p style=\"margin: 0; font-size: 16px; line-height: 1.6; color: #4A4F5C\">X에서는 옆자리 주인이 누군지 알 수 없지만, 좌석 배치를 아는 예매처는 '교환 제안 받기'를 켠 관객에게 <b style=\"color: #191B22\">직접 제안</b>을 보낼 수 있다고 가정했어요. 연석 수요는 아직 검증되지 않았어요.</p>",
          P8.pair_quotes(size=14)
          + "<p style=\"margin: 0; font-size: 14px; line-height: 1.55; color: #4A4F5C\">X 표본의 명시적 연석 요청은 0건 · 예매처가 '교환 제안 받기'를 켠 관객에게 <b style=\"color: #191B22\">직접 제안</b>한다고 가정한 실험 기능이에요.</p>")
    return t

TEST_LINE = 'T01 조건 입력 · T02 양방향 비교 · T03 상태 판단 · T04 연석'

def p11(t):
    t = R(t, '<p style="margin: 8px 0 0; font-size: 15px; line-height: 1.6; color: #6B3A12">그래서 이 프로젝트는 효과를 주장하지 않아요.',
          P8.plan_block(limit=False) + '<p style="margin: 8px 0 0; font-size: 15px; line-height: 1.6; color: #6B3A12">그래서 이 프로젝트는 효과를 주장하지 않아요.')
    t = R(t, '처리 상태 10개, 예외 6개 화면 (부록 A·B)', '처리 상태 10개, 예외 6개 화면 + 응답 시간 초과 (부록 A·B)')
    t = R(t, 'NOL 약관·공연별 안내 원문 확인 → 교환 경험자 인터뷰 → 사용성 테스트 3~5명 (수락과 완료의 구분을 이해하는지, 조건 등록을 끝까지 하는지).',
          '공연별 교환 허용·자격 정책 확인 (약관은 상품별 취소 마감·수수료까지 확인) → 교환 경험자 인터뷰 → 사용성 테스트 3~5명 (T01~T04, 진행안 준비·미실시) → 결과로 개선 우선순위 P0~P2 결정.')
    t = R(t, '→ 결과로 개선 우선순위 P0~P2 결정.</span></div></section>',
          '→ 결과로 개선 우선순위 P0~P2 결정.</span></div>'
          '<div data-v3="source-limit" style="display: flex; flex-direction: column; gap: 4px"><b style="font-size: 15px; color: #C9BFFF">근거의 한계</b>'
          '<span style="font-size: 16px; line-height: 1.55">X 원문 21건은 12.08 재열람 불가 → 11.18 열람 기록과 분류표 기준이에요. 인용은 공개글 발췌이고 인터뷰 발언이 아니에요.</span></div></section>')
    return t

def p13(t):
    t = R(t, '<div style="flex: 1; display: flex; gap: 24px; min-height: 0"><div style="background: #5B3DF5; border-radius: 32px; padding: 36px 32px',
          '<div style="flex: 1; display: flex; flex-direction: column; gap: 14px; min-height: 0"><div style="background: #5B3DF5; border-radius: 32px; padding: 36px 32px')
    t = R(t, 'border-radius: 32px; padding: 36px 32px; flex: 1; display: flex; gap: 24px; justify-content: space-between; min-height: 0">',
          'border-radius: 32px; padding: 30px 32px; flex: 1; display: flex; gap: 24px; justify-content: space-between; min-height: 0">')
    t = R(t, '원 티켓을 유지해요 (목표)</span></figcaption>\n</figure></div>',
          '원 티켓을 유지해요 (목표)</span></figcaption>\n</figure></div>'
          '<div data-v3="timeout" style="display: flex; align-items: center; gap: 14px; background: #F0EDFF; border-radius: 20px; padding: 14px 22px">'
          '<span style="width: 32px; height: 32px; border-radius: 16px; background: #FFB37A; color: #5A2A06; font-size: 15px; font-weight: 900; display: flex; align-items: center; justify-content: center; flex-shrink: 0">!</span>'
          '<b style="font-size: 17px; color: #191B22; white-space: nowrap">응답 시간 초과</b>'
          '<span style="font-size: 15px; line-height: 1.5; color: #4A4F5C">상대가 기한(12시간 · 가상) 안에 답하지 않으면 제안이 닫히고 내 티켓은 그대로예요. 다시 기다리거나 조건을 넓혀 제안해요.</span>'
          '<span style="margin-left: auto; font-size: 13px; font-weight: 700; color: #3A26C4; white-space: nowrap">화면 · 08장 6번 · 핵심 05장</span></div>')
    return t

def p15(t):
    t = R(t, 'color: #3A26C4">매칭 대기 중</span>', 'color: #3A26C4">후보 찾는 중</span>')
    t = R(t, '>Dark · 알림 이동</button>', '>Dark · 시연 조작</button>')
    return t

PAGES = {3: p03, 4: p04, 5: p05, 7: p07, 8: p08, 9: p09, 10: p10, 11: p11, 13: p13, 15: p15}

def p16(t):
    cancel_end = 'r="9"/><path d="M6 6l12 12"/></svg>취소</span><span style="font-size: 12px; color: #5F6370; text-align: right">내 티켓 그대로</span></div>'
    row = ('<div data-v3="timeout-state" style="display: flex; align-items: center; justify-content: space-between; gap: 8px">'
           '<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 13px; font-weight: 700; color: #4A4F5C; background: #F0F1F4; padding: 4px 8px; border-radius: 6px; white-space: nowrap">'
           '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#4A4F5C" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex-shrink: 0"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>시간 초과</span>'
           '<span style="font-size: 12px; color: #5F6370; text-align: right">내 티켓 그대로 · 기한은 가상</span></div>')
    return R(t, cancel_end, cancel_end + row)

PAGES[16] = p16
