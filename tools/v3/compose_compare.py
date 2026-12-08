"""Side-by-side baseline vs V3 comparison images.
    python3 tools/v3/compose_compare.py <baseline_dir> <v3_dir> <out_dir>
Expects matching file names (C02.png ... / F03.png ...) captured at deviceScaleFactor 2."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
b, v, out = sys.argv[1:4]
FONT = next((p for p in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', '/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc', '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'] if os.path.exists(p)), None)
f = ImageFont.truetype(FONT, 40) if FONT else ImageFont.load_default()
W, H, GAP, HEAD = 1920, 1080, 40, 90
for name in sorted(os.listdir(v)):
    if not name.endswith('.png') or not os.path.exists(os.path.join(b, name)): continue
    canvas = Image.new('RGB', (W * 2 + GAP * 3, H + HEAD + GAP), '#F0EDFF')
    d = ImageDraw.Draw(canvas)
    for i, (src, label, col) in enumerate([(b, '기준본 4C-2B (보존)', '#4A4F5C'), (v, 'V3', '#5B3DF5')]):
        im = Image.open(os.path.join(src, name)).convert('RGB').resize((W, H), Image.LANCZOS)
        x = GAP + i * (W + GAP)
        canvas.paste(im, (x, HEAD))
        d.text((x, 22), label, fill=col, font=f)
    kind = '핵심 8장' if name.startswith('C') else '전체 16장'
    d.text((W * 2 + GAP * 2 - 420, 22), f'{kind} · {name[1:3]}장', fill='#191B22', font=f)
    canvas.save(os.path.join(out, ('core8_' if name.startswith('C') else 'full16_') + name[1:3] + '.jpg'), quality=85)
    print('wrote', name)
