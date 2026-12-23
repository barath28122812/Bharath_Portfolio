import { chromium } from 'playwright';

const browser = await chromium.launch({ headless: true });
const widths = [1920, 1440, 768, 375];
for (const w of widths) {
  const context = await browser.newContext({ viewport: { width: w, height: 900 } });
  const page = await context.newPage();
  await page.goto('http://127.0.0.1:4175/', { waitUntil: 'networkidle' });
  await page.locator('#dean-about-me').scrollIntoViewIfNeeded();
  await page.waitForTimeout(300);
  const data = await page.evaluate(() => {
    const getRect = (el) => { if(!el) return null; const r = el.getBoundingClientRect(); return {top:+r.top.toFixed(1), bottom:+r.bottom.toFixed(1), left:+r.left.toFixed(1), width:+r.width.toFixed(1), height:+r.height.toFixed(1)}; };
    const rightContainers = [...document.querySelectorAll('.framer-49y84c > .framer-n8fgwk-container, .framer-49y84c > .framer-tanycv-container, .framer-49y84c > .framer-1p4f9pn-container')];
    const leftContainers = [...document.querySelectorAll('.framer-163ehaw .framer-73m4c5 > .ssr-variant')].filter(v => getComputedStyle(v).display !== 'none');
    const leftVisibleCards = leftContainers.map(v => v.querySelector('.framer-vydmt')).filter(Boolean);
    const rightVisible = rightContainers.filter(v => getComputedStyle(v).display !== 'none');
    const rightVisibleCards = rightVisible.map(v => v.querySelector('.framer-vydmt')).filter(Boolean);
    const pick = (c) => { const r=getRect(c); const num=c.querySelector('.framer-1rtddwc-container span')?.textContent?.trim(); const label=c.querySelector('p.framer-text')?.textContent?.trim(); return {num: JSON.stringify(num), label, top:r.top, bottom:r.bottom, height:r.height, left:r.left, width:r.width}; };
    // also check the 101 specifically
    const has101 = document.body.innerText.includes('101%');
    const hasRetention = document.body.innerText.includes('Client Retention Rate');
    return { w: window.innerWidth, has101, hasRetention, left: leftVisibleCards.map(pick), right: rightVisibleCards.map(pick) };
  });
  console.log(JSON.stringify({width:w, ...data}));
  await page.screenshot({ path: `scratch/about-${w}.png`, fullPage: false });
  await context.close();
}
await browser.close();
