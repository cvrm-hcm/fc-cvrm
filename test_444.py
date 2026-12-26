# 4.44: chỉ lưu ô vừa sửa, cảnh báo lệch ratio địa bàn chung (±2 box), Xem thêm hoạt động, FC chốt 17:00 ngày hạn FC tuần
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
        # MR có dòng địa bàn chung (ratio < 1, có CO_ROWS)
        em = await pg.evaluate("""(() => { const m = D.members.find(m => m.role === 'MR' && ALLROWS.some(r => r.rep_name === m.rep_name && !r.nl && num(r.ratio) < 1 && ALLROWS.some(x => x.id !== r.id && x.cust_code === r.cust_code && x.sku === r.sku && x.rep_name !== r.rep_name))); return m && m.email; })()""")
        ck(em, f'demo có MR địa bàn chung ({em})')
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, em, clear=False); await pg.wait_for_timeout(500)
        info = await pg.evaluate("""(() => { const r = ROWS.find(r => r.rep_name === ME.rep_name && num(r.ratio) < 1 && (CO_ROWS || []).some(x => x.cust_code === r.cust_code && x.sku === r.sku) && r.mst[2] !== 'closed');
          if (!r) return null; VIEW.fcFlt = 'all'; VIEW.fcSearch = r.cust_code; viewFC(); const p = CO_ROWS.find(x => x.cust_code === r.cust_code && x.sku === r.sku); return {id: r.id, rt: num(r.ratio), pid: p.id, prt: num(p.ratio), prep: p.rep_name, mst: r.mst}; })()""")
        ck(info, f'có dòng chung để thử {info}')
        if info:
            # bắt tham số lưu: chỉ gửi ô vừa sửa
            await pg.evaluate("window.__F = []; const o = STORE.saveFC.bind(STORE); STORE.saveFC = (p, id, rec, f) => { window.__F.push([id, f]); return o(p, id, rec, f); }; null;")
            # partner chưa nhập = 0
            sel = f'#fc-body input.box[data-id="{info["id"]}"][data-f="m3"]'
            await pg.evaluate(f"(() => {{ const p = CO_ROWS.find(x => x.id === {info['pid']}); p.f = {{...p.f, m3: null}}; derive(p); }})()")
            await pg.fill(sel, '90'); await pg.dispatch_event(sel, 'change'); await pg.wait_for_timeout(500)
            # 4.50 (user chốt): partner chưa nhập → không bật hộp ở từng ô, nhưng vẫn tính lệch (ô trống = 0) để chặn lúc Submit
            ck(await pg.locator('.rtbg').count() == 0 and await pg.evaluate(f"ratioOffList(ROWS.filter(x => x.id === {info['id']})).length") >= 1, '4.50: partner chưa nhập → không bật hộp, vẫn tính lệch để chặn Submit')
            ck(await pg.evaluate(f"ROWS.find(x => x.id === {info['id']}).f.m3") in (90, '90'), 'số của mình giữ nguyên (90)')
            await pg.evaluate(f"(() => {{ const p = CO_ROWS.find(x => x.id === {info['pid']}); p.f = {{...p.f, m3: 30}}; derive(p); }})()")
            await pg.fill(sel, '100'); await pg.dispatch_event(sel, 'change'); await pg.wait_for_timeout(1200)
            modal = await pg.locator('.rtbg').count()
            exp = round(100 / info['rt'] * info['prt'])
            txt = await pg.inner_text('.rtbg') if modal else ''
            ck(modal == 1 and str(exp) in txt and info['prep'] in txt, f'nhập 100 box (ratio {info["rt"]}) → hỏi đổi số {info["prep"]} thành ≈{exp}')
            fl = await pg.evaluate("window.__F")
            ck(any(x[0] == info['id'] and x[1] == ['m3'] for x in fl), f'chỉ lưu ô vừa sửa (m3) {fl[:3]}')
            if modal:
                await pg.click('.rtbg [data-a="1"]'); await pg.wait_for_timeout(1200)
                pv = await pg.evaluate(f"(() => {{ const p = CO_ROWS.find(x => x.id === {info['pid']}); return [p.f.m3, (STORE.db.fc[PK] || {{}})[{info['pid']}]?.m3]; }})()")
                ck(pv[0] == exp and pv[1] == exp, f'đồng ý → số partner đổi + đã lưu {pv}')
            # lệch trong ±2 box: không hỏi
            await pg.fill(sel, '101'); await pg.dispatch_event(sel, 'change'); await pg.wait_for_timeout(600)
            ck(await pg.locator('.rtbg').count() == 0, 'lệch ≤ 2 box (ratio lẻ) → không hỏi')
            await pg.fill(sel, '160'); await pg.dispatch_event(sel, 'change'); await pg.wait_for_timeout(600)
            ck(await pg.locator('.rtbg').count() == 1, 'lệch > 2 box → hỏi lại')
            ck(await pg.locator('.rtbg [data-a]').count() == 2 and 'Theo số' in await pg.inner_text('.rtbg'), 'chỉ 2 lựa chọn: Theo số partner / Giữ số mình, đổi partner')
            await pg.mouse.click(5, 5); await pg.wait_for_timeout(200)
            ck(await pg.locator('.rtbg').count() == 1, 'bấm ra ngoài không đóng được (bắt chọn)')
            await pg.click('.rtbg [data-a="0"]'); await pg.wait_for_timeout(500)
            st = await pg.evaluate(f"({{mine: ROWS.find(x => x.id === {info['id']}).f.m3, p: CO_ROWS.find(x => x.id === {info['pid']}).f.m3, inp: document.querySelector('{sel}').value}})")
            back = round(exp / info['prt'] * info['rt'])
            ck(st['p'] == exp and st['mine'] == back and st['inp'] == str(back), f'Hủy → số của mình về đúng ratio theo partner ({back}), partner giữ nguyên {st}')
            # còn lệch → không submit được: tạo lệch trực tiếp rồi bấm Submit
            await pg.evaluate("ROWS.filter(r => r.rep_name === ME.rep_name).forEach(r => { [0, 1, 2].forEach(i => { if (r.openEmpty && r.openEmpty[i]) r.f = {...r.f, ['m' + (i + 1)]: 0}; }); derive(r); })")   # điền 0 các ô trống để tới bước kiểm tra ratio
            await pg.evaluate(f"(() => {{ const p = CO_ROWS.find(x => x.id === {info['pid']}); p.f = {{...p.f, m3: 5}}; derive(p); }})()")
            n = await pg.evaluate("ratioOffList(ROWS.filter(r => r.rep_name === ME.rep_name)).length")
            await pg.evaluate("submitFlow(ME.rep_name); null"); await pg.wait_for_timeout(800)
            ck(n >= 1 and await pg.locator('.rtbg').count() == 1, f'còn {n} dòng lệch ratio → Submit mở hộp xử lý, chưa submit')
            for _ in range(40):
                if not await pg.locator('.rtbg').count(): break
                await pg.click('.rtbg [data-a]:last-child'); await pg.wait_for_timeout(250)
            ck(await pg.evaluate("ratioOffList(ROWS.filter(r => r.rep_name === ME.rep_name)).length") == 0, 'xử lý xong: hết dòng lệch, tiếp tục submit')
            if await pg.locator('.modal-bg').count(): await pg.click('.modal-bg [data-a="0"]')
        # admin: Xem thêm hoạt động + FC chốt
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'admin@demo.vn', clear=False)
        await pg.evaluate("VIEW.tab = 'dash'; VIEW.dTab = 'ov'; render()"); await pg.wait_for_timeout(1500)
        n0 = await pg.locator('#ov-act .ova').count()
        has = await pg.locator('#ov-act-more').count()
        ck(has == 1, f'Hoạt động gần đây có nút Xem thêm ({n0} dòng)')
        if has:
            await pg.click('#ov-act-more'); await pg.wait_for_timeout(1200)
            st = await pg.evaluate("({n: document.querySelectorAll('#ov-act .ova').length, N: VIEW.actN, d: VIEW.actDays || 7})")
            ck(st['N'] > 7 and (st['n'] > n0 or st['d'] > 7), f'bấm Xem thêm: hiện thêm / mở rộng số ngày {st}')
        await pg.wait_for_timeout(4500)
        wh = await pg.evaluate("(D.wkHist || []).length")
        await pg.evaluate("VIEW.dTab = 'wk'; render()"); await pg.wait_for_timeout(3500)   # 4.53: chart FC qua các tuần chuyển sang FC tuần (RFFM / admin)
        tr = await pg.evaluate("({c: ((document.querySelector('#tr-c svg') || {getAttribute: () => ''}).getAttribute('aria-label') || '').split('tr VND: ').pop().split(', ').filter(Boolean).length, t: (document.querySelector('#tr-c .cunit') || {}).textContent || ''})")
        ck(tr['c'] >= 2 and '17:00' in tr['t'], f'trend: mốc chốt 17:00 ngày hạn + điểm hiện tại {tr} · wkHist {wh}')
        th = await pg.evaluate("[...document.querySelectorAll('.wkt2 th')].map(x => x.textContent).join('|')")
        ck('Δ' in th and 'Sửa số' in th and ('Chốt ' in th or 'Hiện tại' in th), f'FC tuần 4.53: cột Chốt trước / Chốt này + Δ + Sửa số ({th[-80:]})')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
