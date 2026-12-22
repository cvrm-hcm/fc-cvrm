# 4.53: bỏ duyệt / trả lại, FC tuần mốc 17:00 + Δ, By MR chỉ số hiện tại
import asyncio, json, os
from playwright.async_api import async_playwright
from test_ui48 import login
LIB = {'xlsx.full.min.js': 'node_modules/xlsx/dist/xlsx.full.min.js', 'exceljs': 'node_modules/exceljs/dist/exceljs.min.js'}
async def route(r):
    u = r.request.url
    for k, q in LIB.items():
        if k in u: return await r.fulfill(path='/home/claude/app/' + q, content_type='application/javascript', headers={'Access-Control-Allow-Origin': '*'})
    if u.startswith('file://'): return await r.continue_()
    await r.abort()
async def main():
    ok = True
    def check(name, cond, extra=''):
        nonlocal ok; ok &= bool(cond); print(('  ✓ ' if cond else '  ✗ ') + name + (f'  {extra}' if extra else ''))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900}, accept_downloads=True); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        await login(pg, 'rffm@demo.vn'); await pg.wait_for_timeout(400)
        st = await pg.evaluate("({ap: APPR(), subs: Object.values(D.subs).map(x => x.status), lbl: STATUS.submitted[0]})")
        check('Demo: không còn trạng thái approved / returned, nhãn "Đã nộp"', not st['ap'] and not ({'approved', 'returned'} & set(st['subs'])) and st['lbl'] == 'Đã nộp', json.dumps(st)[:160])
        rep = await pg.evaluate("Object.keys(D.subs).find(r => D.subs[r].status === 'submitted')")
        await pg.evaluate(f"VIEW.tab = 'fc'; VIEW.fcRep = {json.dumps(rep)}; render()"); await pg.wait_for_timeout(500)
        n = await pg.locator('[data-rv]').count(); chip = await pg.inner_text('.stchips') if await pg.locator('.stchips').count() else ''
        check('FC Input của MR đã nộp: không có nút Duyệt / Trả lại, chip "Đã nộp"', n == 0 and 'Đã nộp' in chip, f'{n} {chip[:60]}')
        await pg.evaluate("VIEW.tab = 'dash'; VIEW.dTab = 'wk'; VIEW.wkDue = wkBook(wkTeams()[0]).last; render()"); await pg.wait_for_timeout(4000)   # 4.68: mặc định là tuần này → chọn tuần đã qua
        w = await pg.evaluate("""(() => ({th: [...document.querySelectorAll('.wkt2 thead th')].map(t => t.innerText.split('\\n')[0]), k: document.querySelectorAll('.wkk .kpi').length, rows: document.querySelectorAll('.wkt2 tr.wkr').length, T: WKM && WKM.T, pIn: !!(WKM && WKM.pDue), brand: document.querySelectorAll('[data-wkdet="brand"] tbody tr').length, acc: !!document.querySelector('[data-wkdet="acc"]'), tr: !!document.querySelector('#tr-c')}))()""")
        check('FC tuần (RFFM): 4 KPI, bảng MR có Chốt trước / Chốt này / Δ / Sửa số', w['k'] >= 4 and w['rows'] > 5 and any(x.startswith('Δ') for x in w['th']) and 'Sửa số' in w['th'] and any(x.startswith('Chốt') for x in w['th']), json.dumps(w['th'], ensure_ascii=False))
        check('FC tuần: có số chốt tuần trước (RFFM tự dựng lại trên máy), Δ = chốt này − chốt trước', w['T'] and w['T']['prev'] is not None and w['T']['d'] == w['T']['cur'] - w['T']['prev'], json.dumps(w['T']))
        check('FC tuần: Δ theo brand, account đổi số, chart FC qua các tuần', w['brand'] >= 2 and w['acc'] and w['tr'], f"{w['brand']} {w['acc']} {w['tr']}")
        tot = await pg.evaluate("WKM.M.reduce((t, x) => t + (x.d || 0), 0) - WKM.T.d")
        check('Tổng Δ các MR = Δ team', abs(tot) < 2, str(tot))
        # sắp xếp + lọc
        f = await pg.evaluate("WKM.list.map(x => x.d ?? 0).every((v, i, a) => !i || a[i - 1] <= v)"); check('Mặc định sắp Δ tăng dần (giảm nhiều lên đầu)', f)
        await pg.click('[data-wkf="bad"]'); await pg.wait_for_timeout(300)
        bad = await pg.evaluate("WKM.list.every(x => ['late', 'miss', 'none', 'open'].includes(x.s.st)) && WKM.list.length > 0"); check('Chip Trễ / chưa nộp lọc đúng', bad)
        await pg.click('[data-wkf="all"]'); await pg.wait_for_timeout(300)
        await pg.locator('.wkxt').first.click(); await pg.wait_for_timeout(400)
        x = await pg.locator('tr.wkx').count(); check('Bấm ▸: mở brand + account của MR', x == 1 and 'Theo brand' in await pg.inner_text('tr.wkx'))
        z = await pg.evaluate("wkText2()"); check('Copy Zalo: có đúng giờ / trễ / FC / so với chốt', 'đúng giờ' in z and 'So với chốt' in z and 'FC ' in z, z[:200])
        async with pg.expect_download() as dl: await pg.click('#wk-xl')
        d = await dl.value; fx = '/tmp/wk453.xlsx'; await d.save_as(fx); check('Excel FC tuần', os.path.getsize(fx) > 3000)
        # tuần đang mở: số hiện tại
        await pg.click('[data-wkd]'); await pg.wait_for_timeout(1500)
        o = await pg.evaluate("({open: WKM.open, cur: WKM.curLbl})"); check('Tuần này (chưa tới hạn): cột "Hiện tại"', o['open'] and o['cur'] == 'Hiện tại', json.dumps(o, ensure_ascii=False))
        # By MR
        await pg.evaluate("VIEW.dTab = 'mr'; viewDashTeam()"); await pg.wait_for_timeout(500)
        th = await pg.evaluate("[...document.querySelectorAll('.mrt thead th')].map(t => t.innerText)")
        check('By MR: không còn Trạng thái / Δ / Duyệt, sắp %Ach QTD', not any(('Trạng thái' in t or 'Duyệt' in t or 'Δ' in t) for t in th) and any('▲' in t and 'QTD' in t for t in th), ' | '.join(th))
        # Overview
        await pg.evaluate("VIEW.dTab = 'ov'; viewDashTeam()"); await pg.wait_for_timeout(800)
        ov = await pg.evaluate("({k: OV_TODO.map(x => x.k), tr: !!document.querySelector('#tr-c'), t: document.querySelector('#view').innerText.includes('chờ duyệt')})")
        check('Overview: không còn việc duyệt, chart tuần chuyển sang FC tuần', not ({'rv', 'sub', 'ed'} & set(ov['k'])) and not ov['tr'] and not ov['t'], json.dumps(ov))
        # điện thoại
        await pg.set_viewport_size({'width': 390, 'height': 844}); await pg.evaluate("VIEW.dTab = 'wk'; viewDashTeam()"); await pg.wait_for_timeout(1500)
        m = await pg.evaluate("({c: document.querySelectorAll('.wkt2 tr.wkr').length, sw: document.documentElement.scrollWidth})"); check('Điện thoại (4.53.2): bảng MR như máy tính, trang không cuộn ngang', m['c'] > 5 and m['sw'] <= 391, json.dumps(m))
        check('không lỗi JS', not errs, str(errs[:3]))
        await b.close()
    print('PASS' if ok else 'FAIL')
asyncio.run(main())
