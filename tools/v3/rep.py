def R(t, old, new, n=1):
    c = t.count(old)
    assert c == n, f'expected {n} match(es), found {c}: {old[:90]!r}'
    return t.replace(old, new)
