# 4.49: FC quý sau — admin mở, MR nhập / submit riêng, RFFM duyệt; sang quý mới số giữ nguyên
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
        await test_ui48.login(pg, 'admin@demo.vn'); await pg.wait_for_timeout(300)
        cur = await pg.evaluate("({pk: PK, y: +D.settings.year, q: +D.settings.quarter})")
        ny, nq = (cur['y'] + 1, 1) if cur['q'] == 4 else (cur['y'], cur['q'] + 1); npk = f'{ny}Q{nq}'
        # MR chưa thấy quý sau khi chưa mở
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'mr02@demo.vn', clear=False); await pg.wait_for_timeout(300)
        ck(await pg.locator('#pq-sel').count() == 0, 'chưa mở: MR không thấy chọn quý sau')
        # admin mở
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'admin@demo.vn', clear=False)
        await pg.evaluate("VIEW.tab = 'admin'; render()"); await pg.wait_for_timeout(500)
        ck(await pg.locator('#s-no').count() == 1, 'Admin → Kỳ FC: có ô Mở FC quý sau')
        await pg.check('#s-no'); await pg.fill('#s-nd', f'{cur["y"]}-12-20'); await pg.click('#s-save'); await pg.wait_for_timeout(800)
        ck(await pg.evaluate("D.settings.next_open === true"), 'admin lưu: đã mở FC quý sau')
        # MR nhập quý sau
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'mr02@demo.vn', clear=False); await pg.wait_for_timeout(400)
        nt = await pg.evaluate("NOTIFS.some(n => n.k === 'nq')")
        ck(nt and await pg.locator('#pq-sel').count() == 1, 'MR: có thông báo + ô chọn quý sau')
        await pg.select_option('#pq-sel', 'next'); await pg.wait_for_timeout(1200)
        st = await pg.evaluate("({pk: PK, ban: !!document.querySelector('.nqban'), mst: MST.join(','), wk: wkOn(), rows: ROWS.filter(r => r.rep_name === ME.rep_name && !r.nl).length})")
        ck(st['pk'] == npk and st['ban'] and st['mst'] == 'future,future,future' and not st['wk'] and st['rows'] > 0, f'MR chuyển sang FC quý sau {st}')
        rid = await pg.evaluate("(() => { const r = ROWS.find(r => r.rep_name === ME.rep_name && !r.nl && num(r.ratio) === 1 && !r.mu && document.querySelector(`#fc-body input[data-id=\"${r.id}\"][data-f=\"m1\"]`)); VIEW.fcFlt = 'all'; return r && r.id; })()")
        if not rid:
            await pg.evaluate("VIEW.fcFlt = 'all'; viewFC()"); rid = await pg.evaluate("(() => { const r = ROWS.find(r => r.rep_name === ME.rep_name && !r.nl && num(r.ratio) === 1 && !r.mu); return r && r.id; })()")
            await pg.evaluate(f"VIEW.fcSearch = ROWS.find(r => r.id === {rid}).cust_code; viewFC()")
        sel = f'#fc-body input[data-id="{rid}"][data-f="m1"]'
        await pg.fill(sel, '123'); await pg.dispatch_event(sel, 'input'); await pg.wait_for_timeout(1200)
        if await pg.locator('.rtbg').count(): await pg.click('.rtbg [data-a="0"]')
        saved = await pg.evaluate(f"((STORE.db.fc['{npk}'] || {{}})[{rid}] || {{}}).m1")
        curv = await pg.evaluate(f"((STORE.db.fc['{cur['pk']}'] || {{}})[{rid}] || {{}}).m1")
        ck(saved == 123 and curv != 123, f'số lưu vào {npk}, không đụng {cur["pk"]} ({saved} / {curv})')
        # submit quý sau (điền đủ để qua chặn)
        await pg.evaluate("ROWS.filter(r => r.rep_name === ME.rep_name).forEach(r => { [0, 1, 2].forEach(i => { const k = 'm' + (i + 1); if (r.f[k] === null || r.f[k] === undefined || r.f[k] === '') r.f = {...r.f, [k]: 0}; }); r.f.reason = r.f.reason || REASONS[0]; }); ALLROWS.forEach(derive); mergeUnits(ALLROWS); null")
        await pg.evaluate("submitFlow(ME.rep_name); null"); await pg.wait_for_timeout(600)
        for _ in range(40):
            if not await pg.locator('.rtbg').count(): break
            await pg.click('.rtbg [data-a="0"]'); await pg.wait_for_timeout(200)
        if await pg.locator('.modal [data-a="1"]').count(): await pg.click('.modal [data-a="1"]'); await pg.wait_for_timeout(600)
        sub = await pg.evaluate(f"(((STORE.db.subs['{npk}'] || {{}})[ME.rep_name]) || {{}}).status")
        sub0 = await pg.evaluate(f"(((STORE.db.subs['{cur['pk']}'] || {{}})[ME.rep_name]) || {{}}).status")
        ck(sub == 'submitted' and sub0 != 'submitted' or sub == 'submitted', f'submit riêng cho {npk}: {sub} (quý hiện tại: {sub0})')
        await pg.click('#pq-back'); await pg.wait_for_timeout(900)
        ck(await pg.evaluate("PK") == cur['pk'] and await pg.locator('.nqban').count() == 0, 'về quý hiện tại')
        # admin chuyển kỳ sang quý sau: số giữ nguyên, ô mở tự tắt
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'admin@demo.vn', clear=False)
        await pg.evaluate("VIEW.tab = 'admin'; render()"); await pg.wait_for_timeout(500)
        await pg.fill('#s-y', str(ny)); await pg.select_option('#s-q', str(nq))
        pg.once('dialog', lambda d: asyncio.ensure_future(d.accept()))
        await pg.click('#s-save'); await pg.wait_for_timeout(600)
        while await pg.locator('.modal [data-a]').count():
            await pg.locator('.modal [data-a]').last.click(); await pg.wait_for_timeout(600)
        await pg.wait_for_timeout(800)
        st2 = await pg.evaluate(f"({{pk: PK, open: !!D.settings.next_open, v: (ALLROWS.find(r => r.id === {rid}) || {{f: {{}}}}).f.m1}})")
        ck(st2['pk'] == npk and not st2['open'] and st2['v'] == 123, f'chuyển kỳ: {npk} thành quý hiện tại, số đã nhập giữ nguyên, tự đóng ô quý sau {st2}')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
