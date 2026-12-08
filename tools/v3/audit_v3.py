"""V3 text audit: decodes every page template of the V3 bundles and checks terms, sources and status labels.

    python3 tools/v3/audit_v3.py

Fails (exit 1) if a retired term remains, a quote lacks its source chip,
validation is shown as done, or the Q6 copy changed.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import bundle

FILES = {'8p': 'v3/seat-swap-curated.html', '16p': 'v3/ticket-exchange-portfolio.html'}
BASE = {'8p': 'archive/pre-validation-baseline-2026-12-08/core-8p/seat-swap-curated.html',
        '16p': 'archive/pre-validation-baseline-2026-12-08/full-16p/ticket-exchange-portfolio.html'}
RETIRED = ['매칭 대기', '알림 이동', '연락은 DM·오픈채팅 17건']
QUOTE_IDS = ['X-04', 'X-05', 'X-14', 'X-16', 'X-17', 'X-18', 'ADD-01']
DONE_WORDS = re.compile(r'(인터뷰|사용성 테스트)[^<]{0,12}(완료|실시함|진행했)')
Q6 = ["'무관'", '필수·선호·무관']

def pages(path):
    B = bundle.Bundle(open(os.path.join(ROOT, path), encoding='utf-8').read())
    return [B.nested(u).template() for u in B.page_order()]

def main():
    fails, report = [], []
    for k, path in FILES.items():
        v3, base = pages(path), pages(BASE[k])
        allv3 = '\n'.join(v3)
        for w in RETIRED:
            n = allv3.count(w)
            report.append(f'{k} retired "{w}": {n}')
            if n: fails.append(f'{k}: retired term "{w}" x{n}')
        for i, t in enumerate(v3, 1):
            for m in re.finditer(r'data-v3="quote"', t):
                seg = t[m.start(): m.start() + 3000]
                if not any(q in seg for q in QUOTE_IDS) or '열람' not in seg and '표본 밖' not in seg and '인증 의사' not in seg:
                    fails.append(f'{k} p{i:02d}: quote without id/source')
            if DONE_WORDS.search(re.sub(r'<[^>]+>', '', t)):
                fails.append(f'{k} p{i:02d}: validation shown as done')
        quotes = sum(t.count('data-v3="quote"') for t in v3)
        ids = {q: allv3.count(q) for q in QUOTE_IDS}
        report.append(f'{k} quote blocks: {quotes}; id mentions: {ids}')
        report.append(f'{k} 미실시 labels: base {"".join(base).count("미실시")} → v3 {allv3.count("미실시")}')
        for q in Q6:
            b, v = ''.join(base).count(q), allv3.count(q)
            report.append(f'{k} Q6 copy "{q}": base {b} / v3 {v}')
            if b != v: fails.append(f'{k}: Q6 copy count changed for {q}')
        changed = [i for i, (a, b) in enumerate(zip(base, v3), 1) if a != b]
        report.append(f'{k} pages changed: {changed}')
    print('\n'.join(report))
    print('FAIL\n  ' + '\n  '.join(fails) if fails else 'PASS · 0 failures')
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
