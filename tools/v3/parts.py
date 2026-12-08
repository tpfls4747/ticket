"""Reusable V3 fragments built only from tokens already used in the 4C-2B boards."""
SRC_CHIP = 'font-size: 12px; font-weight: 700; color: #3A26C4; background: #E3DDFF; padding: 3px 7px; border-radius: 6px; white-space: nowrap'
SRC_CHIP_DARK = 'font-size: 12px; font-weight: 700; color: #3A26C4; background: #FFFFFF; padding: 3px 7px; border-radius: 6px; white-space: nowrap'
SRC_X = '공개 교환글 발췌 · 11.18 열람'
SRC_ADD = '표본 밖 공개사례(번개장터) · 12.08 열람'

def quote(text, qid, src=SRC_X, size=17, bg='#F0EDFF', pad='14px 16px', note=None):
    """Light quote card: lavender card + eyebrow-chip source (no new component)."""
    n = f'<span style="font-size: 13px; line-height: 1.5; color: #4A4F5C">{note}</span>' if note else ''
    return (f'<figure data-v3="quote" style="margin: 0; display: flex; flex-direction: column; gap: 6px; padding: {pad}; border-radius: 14px; background: {bg}">'
            f'<blockquote style="margin: 0; font-size: {size}px; font-weight: 700; line-height: 1.45; color: #191B22">「{text}」</blockquote>{n}'
            f'<figcaption style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: #5F6370"><span style="{SRC_CHIP}">{qid}</span>{src}</figcaption></figure>')

def quote_on_purple(text, qid, src=SRC_X, size=19, note=None, width=None):
    n = f'<span style="font-size: 14px; line-height: 1.5; color: #E3DDFF">{note}</span>' if note else ''
    w = f'width: {width}px; box-sizing: border-box; ' if width else ''
    return (f'<figure data-v3="quote" style="{w}margin: 0; display: flex; flex-direction: column; gap: 8px; padding: 16px 18px; border-radius: 16px; background: rgba(255, 255, 255, 0.12)">'
            f'<blockquote style="margin: 0; font-size: {size}px; font-weight: 700; line-height: 1.45; color: #FFFFFF">「{text}」</blockquote>{n}'
            f'<figcaption style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: #C9BFFF"><span style="{SRC_CHIP_DARK}">{qid}</span>{src}</figcaption></figure>')

def chip(label, kind='assume'):
    c = {'assume': ('#3A26C4', '#E9E5FF'), 'check': ('#A3440B', '#FFF1E6'), 'ok': ('#1F7A4D', '#E6F6EE'),
         'fail': ('#B03A3A', '#FDF0F0'), 'demo': ('#4A4F5C', '#F0F1F4'), 'dark': ('#FFFFFF', '#191B22')}[kind]
    return f'<span style="align-self: flex-start; font-size: 12px; font-weight: 700; color: {c[0]}; background: {c[1]}; padding: 4px 8px; border-radius: 6px; white-space: nowrap">{label}</span>'

def fact(text, label, src, bg='#F0EDFF', size=15, pad='10px 12px'):
    """확인한 정책 사실 카드: 인용 카드와 같은 틀, 따옴표 없이."""
    return (f'<figure data-v3="fact" style="margin: 0; display: flex; flex-direction: column; gap: 6px; padding: {pad}; border-radius: 14px; background: {bg}">'
            f'<span style="font-size: {size}px; font-weight: 700; line-height: 1.45; color: #191B22">{text}</span>'
            f'<figcaption style="display: flex; align-items: center; gap: 6px; font-size: 12px; color: #5F6370"><span style="{SRC_CHIP}">{label}</span>{src}</figcaption></figure>')
