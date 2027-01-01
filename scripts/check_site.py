"""錄影前自我檢查：逐頁、逐分頁開啟網站，檢查 console 錯誤、NaN/undefined、空表、內容超出畫面，並存截圖到 check_shots/。
用法：python scripts/check_site.py   (需要 pip install playwright && playwright install chromium)
"""
import os, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'check_shots'); os.makedirs(OUT, exist_ok=True)
problems = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.on('pageerror', lambda e: problems.append(f'JS 錯誤: {e}'))
    pg.on('console', lambda m: m.type == 'error' and problems.append(f'console: {m.text}'))
    pg.add_init_script("localStorage.wfm_state_v2||(localStorage.wfm_state_v2='{}')")   # 當作來過，才不會跳出第一次使用的導覽擋住截圖
    pg.goto('file://' + os.path.join(ROOT, 'site', 'index.html')); pg.wait_for_timeout(800)
    pages = pg.evaluate("WFM_DATA.pages.map(p=>({id:p.id,name:p.name,blocks:p.blocks.map(b=>({id:b.id,title:b.title||'',panes:(b.panes||[b]).map(x=>(x.rows||[]).length)}))}))")
    for i, P in enumerate(pages):
        for B in P['blocks']:
            if P['id'] not in ('snap', 'riven', 'rvattr') and B['panes'] and all(n == 0 for n in B['panes']): problems.append(f"空表: {P['name']} / {B['title'] or B['id']}")
    total = pg.locator('.ni').count()
    for i in range(total):
        pg.locator('.ni').nth(i).evaluate('e=>e.click()'); pg.wait_for_timeout(700)
        name = pg.evaluate("document.querySelector('#cur').textContent")
        txt = pg.inner_text('body')
        for bad in ('NaN', 'undefined', 'Infinity'):
            if bad in txt: problems.append(f"{name} 出現 {bad}")
        if pg.evaluate("document.documentElement.scrollWidth>innerWidth+2 || document.documentElement.scrollHeight>innerHeight+2"):
            problems.append(f"{name} 超出畫面")
        pg.screenshot(path=os.path.join(OUT, f'{i:02d}_{name}.png'))
    b.close()
print('\n'.join(problems) if problems else '沒有發現問題'); print(f'截圖在 {OUT}')
sys.exit(1 if problems else 0)
