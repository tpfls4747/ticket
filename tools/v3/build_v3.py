"""Build Seat Swap V3 from the preserved 4C-2B baseline (read-only).

    python3 tools/v3/build_v3.py

Reads  archive/pre-validation-baseline-2026-12-08/{core-8p,full-16p}/*.html
Writes v3/seat-swap-curated.html, v3/ticket-exchange-portfolio.html
Only page templates named in the patch modules change; every other asset keeps its bytes.
"""
import os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import bundle, patches_8p, patches_16p

BASE = os.path.join(ROOT, 'archive/pre-validation-baseline-2026-12-08')
OUT = os.path.join(ROOT, 'v3')
JOBS = [('core-8p/seat-swap-curated.html', 'seat-swap-curated.html', patches_8p.PAGES),
        ('full-16p/ticket-exchange-portfolio.html', 'ticket-exchange-portfolio.html', patches_16p.PAGES)]
MARK = '<!-- Seat Swap V3 · built by tools/v3/build_v3.py from archive/pre-validation-baseline-2026-12-08 (baseline untouched) -->\n'

def main():
    os.makedirs(OUT, exist_ok=True)
    for src, dst, pages in JOBS:
        p = os.path.join(BASE, src); raw = open(p, encoding='utf-8').read()
        before = hashlib.sha256(raw.encode()).hexdigest()
        B = bundle.Bundle(raw); order = B.page_order(); changed = []
        for i, uid in enumerate(order, 1):
            fn = pages.get(i)
            if not fn: continue
            N = B.nested(uid); t = N.template(); t2 = fn(t)
            if t2 != t:
                N.set_template(t2); B.set_nested(uid, N); changed.append(i)
        text = B.text.replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + MARK, 1)
        open(os.path.join(OUT, dst), 'w', encoding='utf-8').write(text)
        assert hashlib.sha256(open(p, encoding='utf-8').read().encode()).hexdigest() == before
        print(f'{dst}: patched pages {changed}')

if __name__ == '__main__':
    main()
