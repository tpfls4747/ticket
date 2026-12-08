"""Minimal reader/writer for Claude Design bundled HTML (V3 patch framework).

The 4C-2B editable source is lost, so V3 is produced by patching the *built*
baseline HTML: decode a nested page/asset, edit text, re-encode, and write a
NEW file. Every untouched asset keeps its exact bytes. Baseline files under
archive/ are only ever read.
"""
import re, json, base64, gzip

def _span(h, t):
    m = re.search(r'<script type="__bundler/%s">(.*?)</script>' % re.escape(t), h, re.S)
    return (m.start(1), m.end(1)) if m else None

def enc_tpl(s):
    # encoding used by the bundler: raw UTF-8, JSON escapes, '</' -> '</'
    return json.dumps(s, ensure_ascii=False).replace('</', '<\\u002F')

class Bundle:
    def __init__(self, text):
        self.text = text
        ms = _span(text, 'manifest')
        self.manifest = json.loads(text[ms[0]:ms[1]])

    # ---- template -------------------------------------------------------
    def template(self):
        s = _span(self.text, 'template')
        return json.loads(self.text[s[0]:s[1]])

    def set_template(self, new):
        s = _span(self.text, 'template')
        old = self.text[s[0]:s[1]]
        lead = old[:len(old) - len(old.lstrip())]; trail = old[len(old.rstrip()):]
        raw = enc_tpl(new)
        assert json.loads(raw) == new
        self.text = self.text[:s[0]] + lead + raw + trail + self.text[s[1]:]

    def page_order(self):
        s = _span(self.text, 'page_order')
        return json.loads(self.text[s[0]:s[1]]) if s else []

    # ---- assets ---------------------------------------------------------
    def asset(self, uid):
        v = self.manifest[uid]
        b = base64.b64decode(v['data'])
        return gzip.decompress(b) if v.get('compressed') else b

    def set_asset(self, uid, data: bytes):
        v = self.manifest[uid]
        old = v['data']
        b = gzip.compress(data, compresslevel=9, mtime=0) if v.get('compressed') else data
        new = base64.b64encode(b).decode()
        ms = _span(self.text, 'manifest')
        blk = self.text[ms[0]:ms[1]]
        assert blk.count(old) == 1, 'asset data not unique'
        blk = blk.replace(old, new)
        self.text = self.text[:ms[0]] + blk + self.text[ms[1]:]
        v['data'] = new

    def nested(self, uid):
        return Bundle(self.asset(uid).decode('utf-8'))

    def set_nested(self, uid, b):
        self.set_asset(uid, b.text.encode('utf-8'))

def load(path):
    return Bundle(open(path, encoding='utf-8').read())
