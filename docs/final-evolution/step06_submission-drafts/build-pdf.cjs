// Seat Swap 제출용 PDF 초안 빌드
// 사용: node build-pdf.cjs <Noto Sans KR woff2 폴더>
//   폰트: `npm pack @fontsource/noto-sans-kr@5` 압축을 풀면 나오는 package/files 폴더 (SIL OFL)
//   폰트가 없으면 시스템 한글 글꼴로 렌더링된다.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const fontDir = process.argv[2];
const here = __dirname;
const jobs = [
  ['src/seat-swap-1p.html', 'Seat-Swap_1p_draft.pdf', 1],
  ['src/seat-swap-3p.html', 'Seat-Swap_3p_draft.pdf', 3],
];

function fontCss() {
  if (!fontDir) return '';
  const faces = [];
  for (const w of [400, 500, 700]) {
    for (const sub of ['korean', 'latin']) {
      const f = path.join(fontDir, `noto-sans-kr-${sub}-${w}-normal.woff2`);
      if (fs.existsSync(f)) faces.push(`@font-face{font-family:'Noto Sans KR';font-weight:${w};src:url('file://${f}') format('woff2');}`);
    }
  }
  return faces.join('\n');
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [src, out, expected] of jobs) {
    await page.goto('file://' + path.join(here, src));
    const css = fontCss();
    if (css) await page.addStyleTag({ content: css });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const overflow = await page.$$eval('.page', (ps) => ps.map((p, i) => ({ i: i + 1, over: p.scrollHeight - p.clientHeight })).filter((x) => x.over > 1));
    await page.pdf({ path: path.join(here, out), width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true });
    const n = await page.$$eval('.page', (ps) => ps.length);
    console.log(out, 'pages', n, n === expected ? 'OK' : 'MISMATCH', 'overflow', JSON.stringify(overflow));
  }
  await browser.close();
})();
