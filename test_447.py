# 4.47: SKU có target / sales 2 quý: mọi tháng chưa chốt phải có số (ô trống tô cam, chặn submit); ô trống = 0 khi so ratio
import asyncio, sys
sys.path.insert(0, '/home/claude/app')
from playwright.async_api import async_playwright
import test_ui48
ok = []
def ck(c, m): ok.append(bool(c)); print(('  ✓ ' if c else '  ✗ ') + m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); errs = []
        pg = await (await b.new_context(viewport={'width': 1440, 'height': 1000})).new_page(); await pg.route('**/*', test_ui48.route); pg.on('pageerror', lambda e: errs.append(str(e)))
        await test_ui48.login(pg, 'mr02@demo.vn'); await pg.wait_for_timeout(400)
        r = await pg.evaluate("""(() => { const r = ROWS.find(r => r.rep_name === ME.rep_name && r.reqFill && !r.mu && r.mst[2] === 'future' && num(r.ratio) === 1 && r.f.m3 !== null && r.f.m3 !== undefined && r.f.m3 !== '');
          if (!r) return null; VIEW.fcFlt = 'all'; VIEW.fcSearch = r.cust_code; viewFC(); return {id: r.id}; })()""")
        ck(r, f'có dòng bắt buộc nhập {r}')
        sel = f'#fc-body input.box[data-id="{r["id"]}"][data-f="m3"]'
        await pg.fill(sel, ''); await pg.dispatch_event(sel, 'input'); await pg.locator('#f-q').focus(); await pg.wait_for_timeout(1200)
        st = await pg.evaluate(f"(() => {{ const r = ROWS.find(x => x.id === {r['id']}); const el = document.querySelector('{sel}'); return {{u: r.unfilledHist, req: el.hasAttribute('data-req'), bg: getComputedStyle(el).backgroundColor}}; }})()")
        ck(st['u'] and st['req'] and st['bg'] == 'rgb(255, 244, 229)', f'xoá 1 tháng → dòng thành "còn ô trống", ô tô cam {st}')
        await pg.evaluate("submitFlow(ME.rep_name); null"); await pg.wait_for_timeout(800)
        t = await pg.evaluate("[...document.querySelectorAll('.toast')].map(x => x.textContent).join(' | ')")
        ck('ô trống' in t and await pg.evaluate("VIEW.fcFlt") == 'empty', f'Submit bị chặn, lọc dòng còn ô trống: {t[:90]}')
        if await pg.locator('.rtbg').count(): await pg.click('.rtbg [data-a="0"]')
        await pg.fill(sel, '0'); await pg.dispatch_event(sel, 'input'); await pg.wait_for_timeout(500)
        st2 = await pg.evaluate(f"(() => {{ const r = ROWS.find(x => x.id === {r['id']}); const el = document.querySelector('{sel}'); return {{u: r.unfilledHist, bg: getComputedStyle(el).backgroundColor}}; }})()")
        ck(not st2['u'] and st2['bg'] != 'rgb(255, 244, 229)', f'nhập 0 → hết bắt buộc, hết tô cam {st2}')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
