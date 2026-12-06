# Tab FC Input (demo): Subtotal dính đầu bảng + cập nhật khi gõ; RFFM/Admin xem "Cả team" (cộng full sale theo account × SKU), lọc Địa bàn 1 MR; mobile
import asyncio, json
from playwright.async_api import async_playwright
XLSX = '/home/claude/app/node_modules/xlsx/dist/xlsx.full.min.js'
async def route(r):
    u = r.request.url
    if 'xlsx.full.min.js' in u: await r.fulfill(path=XLSX, content_type='application/javascript', headers={'Access-Control-Allow-Origin': '*'})
    elif u.startswith('file://'): await r.continue_()
    else: await r.abort()
async def login(pg, email):
    if await pg.locator('#logout').count(): await pg.evaluate("document.querySelector('#logout').click()")
    await pg.wait_for_selector('#lg-u'); await pg.select_option('#lg-u', email); await pg.click('#lg-go'); await pg.wait_for_selector('#view .kstrip, #view .kgroup, #view .ovx'); await pg.evaluate("if (ME.role === 'RFFM' && VIEW.tab === 'dash'){ VIEW.tab = 'fc'; render(); } null"); await pg.wait_for_selector('#view .kstrip, #view .kgroup')
STOT = "() => [...document.querySelectorAll('#fc-body tr.stot td')].map(td => td.innerText.replace(/\\s+/g, ' ').trim())"
async def main():
    ok = True
    def check(name, cond, extra=''):
        nonlocal ok; ok &= bool(cond); print(('  ✓ ' if cond else '  ✗ ') + name + (f'  {extra}' if extra else ''))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900}); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        await pg.goto('file:///home/claude/app/index.html'); await pg.wait_for_selector('#lg-u')
        await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_selector('#lg-u')
        await login(pg, 'admin@demo.vn'); await pg.wait_for_selector('#fc-body')
        check('dải status bar #sbar có, cao 0 khi không có tai thỏ', await pg.evaluate("getComputedStyle(document.getElementById('sbar')).height") in ('0px',), await pg.evaluate("getComputedStyle(document.getElementById('sbar')).height"))
        # 1) Một MR: Subtotal khớp KPI khi xem tất cả dòng
        await pg.select_option('#f-flt', 'all'); await pg.wait_for_selector('#fc-body tr.stot')
        r = await pg.evaluate("""() => { const a = agg(FC_VIEW.rows), k = agg(ROWS.filter(x => x.rep_name === VIEW.fcRep));
          return {rep: VIEW.fcRep, n: FC_VIEW.rows.length, fcv: [a.fcv, k.fcv], tgt: [a.tgt, k.tgt], cells: document.querySelectorAll('#fc-body tr.stot td').length, head: document.querySelectorAll('#fc-body thead tr:first-child th').length}; }""")
        check('Subtotal = KPI của MR (lọc Tất cả dòng)', abs(r['fcv'][0] - r['fcv'][1]) < 1 and abs(r['tgt'][0] - r['tgt'][1]) < 1, f"{r['rep']} · {r['n']} dòng")
        check('Subtotal đủ cột như tiêu đề', r['cells'] == r['head'], f"{r['cells']} / {r['head']}")
        print('     ', (await pg.evaluate(STOT))[:11])
        # 2) Subtotal dính khi cuộn bảng
        pos = await pg.evaluate("""async () => { const tw = document.querySelector('#fc-body .tw'); tw.scrollTop = 600; await new Promise(r => setTimeout(r, 120));
          const h = document.querySelector('#fc-body thead tr:first-child th').getBoundingClientRect(), s = document.querySelector('#fc-body tr.stot td').getBoundingClientRect(), t = tw.getBoundingClientRect();
          return {headBottom: Math.round(h.bottom), stotTop: Math.round(s.top), twTop: Math.round(t.top), headTop: Math.round(h.top)}; }""")
        check('Subtotal dính ngay dưới tiêu đề khi cuộn', abs(pos['stotTop'] - pos['headBottom']) <= 1 and abs(pos['headTop'] - pos['twTop']) <= 2, json.dumps(pos))
        await pg.evaluate("document.querySelector('#fc-body .tw').scrollTop = 0")
        # 3) Gõ FC → Subtotal + dòng account cập nhật
        inp = pg.locator('#fc-body input.box:not([disabled])').first
        rid = int(await inp.get_attribute('data-id')); await inp.fill('987'); await pg.wait_for_timeout(450)
        live = await pg.evaluate(f"""() => {{ const a = agg(FC_VIEW.rows), r = ROWS.find(x => x.id === {rid}), k = r.cust_code + '|' + r.cust_name;
          const g = agg(FC_VIEW.rows.filter(x => x.cust_code + '|' + x.cust_name === k)), acc = [...document.querySelectorAll('#fc-body tr.acc')].find(x => x.dataset.agk === k);
          return {{stot: document.querySelector('#fc-body tr.stot').children[11].innerText, want: trT(a.fcv), acc: acc.querySelector('[data-ag=fcv]').innerText, accWant: trT(g.fcv)}}; }}""")
        check('gõ FC: Subtotal tự cập nhật', live['stot'] == live['want'], f"{live['stot']} = {live['want']}")
        check('gõ FC: dòng account tự cập nhật', live['acc'] == live['accWant'], f"{live['acc']} = {live['accWant']}")
        # 4) Cả team: cộng mọi MR theo account × SKU
        # dữ liệu demo không có account × SKU chia nhiều MR → tạo 3 dòng chia ratio (0.6 / 0.4) để kiểm tra phần cộng full sale
        await pg.evaluate("""() => { const reps = [...new Set(D.mapping.map(m => m.rep_name))]; let id = Math.max(...D.mapping.map(m => m.id)) + 1;
          const src = ROWS.filter(r => r.act[3] > 5e7 && r.rep_name === reps[0]).slice(0, 4);
          for (const r of src.slice(0, 3)){ const m = D.mapping.find(x => x.id === r.id); m.ratio = 0.6; D.mapping.push({...m, id: id++, rep_name: reps[1], ratio: 0.4}); }
          const m3 = D.mapping.find(x => x.id === src[3].id); m3.ratio = 0.33; D.mapping.push({...m3, id: id++, rep_name: reps[1], ratio: 0.33}, {...m3, id: id++, rep_name: reps[2], ratio: 0.33});
          build(); }""")
        await pg.select_option('#f-rep', '*'); await pg.wait_for_selector('#f-terr')
        if await pg.locator('.rtbg').count(): await pg.click('.rtbg [data-a="0"]')   # 4.44: hỏi đổi số partner theo ratio
        # Cả team vẽ trước 50 account (theo target), "Xem thêm" nối tiếp, giữ vị trí cuộn; "Hiện tất cả"
        mb = await pg.evaluate("({bar: document.querySelector('#fc-more-bar')?.innerText || '', n: document.querySelectorAll('#fc-body tr.mg, #fc-body tr.acc:not(.mcode)').length, acc: new Set(FC_VIEW.rows.map(r => r.mc)).size})")
        check('Cả team: vẽ trước 50 account, có nút Xem thêm', mb['n'] == min(50, mb['acc']) and (mb['acc'] <= 50 or f"Đang hiện 50/{mb['acc']}" in mb['bar']), json.dumps(mb, ensure_ascii=False))
        if await pg.locator('#fc-more').count():
            await pg.evaluate("document.querySelector('#fc-body .tw').scrollTop = 400"); await pg.click('#fc-more'); await pg.wait_for_timeout(150)
            m2 = await pg.evaluate("({n: document.querySelectorAll('#fc-body tr.mg, #fc-body tr.acc:not(.mcode)').length, st: document.querySelector('#fc-body .tw').scrollTop, bar: document.querySelector('#fc-more-bar')?.innerText || ''})")
            check('Xem thêm: nối thêm 50 account, giữ vị trí cuộn', m2['n'] == min(100, mb['acc']) and m2['st'] >= 380, json.dumps(m2, ensure_ascii=False))
            if await pg.locator('#fc-all').count(): await pg.click('#fc-all'); await pg.wait_for_timeout(150)
            m3 = await pg.evaluate("({n: document.querySelectorAll('#fc-body tr.mg, #fc-body tr.acc:not(.mcode)').length, bar: !!document.querySelector('#fc-more-bar')})")
            check('Hiện tất cả: đủ account, hết nút', m3['n'] == mb['acc'] and not m3['bar'], json.dumps(m3))
        t = await pg.evaluate("""() => { const keys = new Set(ROWS.filter(r => true).map(r => r.cust_code + '|' + r.sku)), a = agg(FC_VIEW.rows), all = agg(ROWS);
          const lines = document.querySelectorAll('#fc-body tbody tr:not(.acc):not(.mg)').length, shared = [...keys].filter(k => ROWS.filter(r => r.cust_code + '|' + r.sku === k).length > 1);
          return {lines, keys: keys.size, fcv: [a.fcv, all.fcv], tgt: [a.tgt, all.tgt], shared: shared.length, inputs: document.querySelectorAll('#fc-body input').length, h2: document.querySelector('#view h2').innerText, kpiFC: document.querySelector('#fc-kpi .kfc .kv').innerText}; }""")
        check('Cả team (admin): có ô nhập số tổng', t['inputs'] > 0, f"{t['h2']} · {t['inputs']} ô")
        check('Cả team (Tất cả dòng): 1 dòng / account × SKU', t['lines'] == t['keys'], f"{t['lines']} dòng · {t['shared']} account × SKU có nhiều MR")
        check('Cả team: Subtotal = tổng team', abs(t['fcv'][0] - t['fcv'][1]) < 1 and abs(t['tgt'][0] - t['tgt'][1]) < 1, f"FC {t['kpiFC']}")
        # dòng có nhiều MR: số trên dòng = cộng các MR
        sh = await pg.evaluate("""() => { const m = new Map(); ROWS.forEach(r => { const k = r.cust_code + '|' + r.sku; m.set(k, [...(m.get(k) || []), r]); });
          const [k, rs] = [...m].find(([k, rs]) => rs.length > 1 && rs.some(r => r.act[3])) || [];
          if (!k) return null; const want = trT(rs.reduce((t, r) => t + r.act[3], 0)), sku = rs[0].sku, code = rs[0].cust_code;
          const accRow = [...document.querySelectorAll('#fc-body tr.acc')].find(tr => tr.innerText.includes(code) || [...tr.querySelectorAll('[data-tip]')].some(x => x.dataset.tip.includes(code))); let row = accRow.nextElementSibling;
          while (row && !row.classList.contains('acc') && !row.classList.contains('mg') && !row.children[0].innerText.includes(sku)) row = row.nextElementSibling;
          return {k, want, got: row ? row.children[4].innerText : null, mrs: row ? row.querySelector('.mrs').innerText : '', n: rs.length}; }""")
        check('dòng nhiều MR: Act. = cộng các MR', sh and sh['got'] == sh['want'], json.dumps(sh, ensure_ascii=False)[:200])
        # 4b) Admin sửa số tổng ở Cả team → chia cho từng MR theo ratio
        sp = await pg.evaluate("""async () => { const fut = MST.indexOf('future'), cur = MST.indexOf('current'); const lines = [...FC_VIEW.lines.values()];
          const two = lines.find(o => o.rows.length === 2), three = lines.find(o => o.rows.length === 3); const out = {};
          const type = (o, i, v) => { const el = [...document.querySelectorAll('#fc-body input[data-tk]')].find(x => x.dataset.tk === o.key && +x.dataset.i === i); el.value = String(v); el.dispatchEvent(new Event('input', {bubbles: true})); return !!el; };
          if (fut >= 0){ type(two, fut, 1000); type(three, fut, 1000); }
          if (cur >= 0) type(two, cur, 500);
          await new Promise(r => setTimeout(r, 1200));
          const f = 'm' + (fut + 1), c = 'm' + (cur + 1);
          out.two = two.rows.map(r => [r.rep_name, +r.ratio, r.f[f]]); out.three = three.rows.map(r => [r.rep_name, +r.ratio, r.f[f]]);
          out.curRem = two.rows.map(r => r.rem[cur]); out.curStored = two.rows.map(r => [r.f[c], r.mtdBox[cur]]);
          const row = [...document.querySelectorAll('#fc-body [data-tl]')].find(x => x.dataset.tl === two.key);
          out.lineFC = row.querySelector('[data-tf=fcv]').innerText; out.lineWant = trT(two.rows.reduce((t, r) => t + r.fcv, 0));
          out.stot = document.querySelector('#fc-body tr.stot').children[11].innerText; out.stotWant = trT(agg(FC_VIEW.rows).fcv);
          out.saved = !Object.keys(saveTimers).length; out.key = two.key; out.rep2 = two.rows[1].rep_name; out.id2 = two.rows[1].id; return out; }""")
        check('Cả team: 1000 box chia 0.6 / 0.4 → 600 / 400', [x[2] for x in sp['two']] == [600, 400], json.dumps(sp['two'], ensure_ascii=False))
        check('Cả team: 1000 box chia 3 × 0.33 → tổng vẫn 1000', sum(x[2] for x in sp['three']) == 1000 and sorted(x[2] for x in sp['three']) == [333, 333, 334], json.dumps(sp['three'], ensure_ascii=False))
        check('Cả team: tháng đang chạy chia phần FC từ ngày dữ liệu (cộng sẵn phần đã lên)', sp['curRem'] == [300, 200] and all(a == b + c for (a, b), c in zip(sp['curStored'], [300, 200])), f"rem {sp['curRem']} · lưu {sp['curStored']}")
        check('Cả team: dòng gộp + Subtotal cập nhật, đã lưu', sp['lineFC'] == sp['lineWant'] and sp['stot'] == sp['stotWant'] and sp['saved'], f"{sp['lineFC']} · {sp['stot']}")
        await pg.select_option('#f-rep', sp['rep2']); await pg.wait_for_selector('#fc-body input.box')
        v2 = await pg.evaluate(f"(() => {{ const fut = MST.indexOf('future'); const el = document.querySelector('#fc-body input[data-id=\"{sp['id2']}\"][data-f=\"m' + (fut + 1) + '\"]'); return el ? el.value : null; }})()")
        check('mở FC của MR: thấy đúng phần đã chia', v2 == '400', f"{sp['rep2']}: {v2}")
        await pg.select_option('#f-rep', '*'); await pg.wait_for_selector('#f-terr')
        if await pg.locator('.rtbg').count(): await pg.click('.rtbg [data-a="0"]')   # 4.44: hỏi đổi số partner theo ratio
        # 5) Địa bàn 1 MR: các account × SKU MR đó giữ, số đủ mọi MR
        rep = await pg.evaluate("""() => { const m = new Map(); ROWS.forEach(r => { const k = r.cust_code + '|' + r.sku; m.set(k, [...(m.get(k) || []), r]); });
          const reps = [...new Set(ROWS.map(r => r.rep_name))]; return reps.map(p => [p, [...m.values()].filter(rs => rs.length > 1 && rs.some(r => r.rep_name === p)).length]).sort((a, b) => b[1] - a[1])[0][0]; }""")
        await pg.select_option('#f-terr', rep); await pg.wait_for_timeout(200)
        d = await pg.evaluate(f"""() => {{ const p = {json.dumps(rep)}, ks = new Set(ROWS.filter(r => r.rep_name === p && (r.act.some(x => x) || r.tgt || r.filled || r.status === 'proposed' || true)).map(r => r.cust_code + '|' + r.sku));
          const full = agg(ROWS.filter(r => ks.has(r.cust_code + '|' + r.sku))), own = agg(ROWS.filter(r => r.rep_name === p)), a = agg(FC_VIEW.rows);
          return {{fcv: [a.fcv, full.fcv, own.fcv], tgt: [a.tgt, full.tgt, own.tgt], others: FC_VIEW.rows.filter(r => r.rep_name !== p).length}}; }}""")
        check(f'Địa bàn {rep}: full sale các account của MR (cộng MR khác)', abs(d['fcv'][0] - d['fcv'][1]) < 1 and abs(d['tgt'][0] - d['tgt'][1]) < 1 and d['others'] > 0,
              f"FC {round(d['fcv'][0]/1e6)} tr (riêng ratio MR: {round(d['fcv'][2]/1e6)} tr) · {d['others']} dòng của MR khác")
        await pg.screenshot(path='/home/claude/app/shots/b43_team.png', full_page=False)
        # 6) Tìm theo tên MR trong Cả team
        await pg.select_option('#f-terr', ''); await pg.fill('#f-q', rep.split()[-1]); await pg.wait_for_timeout(600)
        s = await pg.evaluate(f"""() => {{ const ks = new Set(FC_VIEW.rows.map(r => r.cust_code + '|' + r.sku)); const own = new Set(ROWS.filter(r => r.rep_name === {json.dumps(rep)} && (r.act.some(x => x) || r.tgt || r.filled)).map(r => r.cust_code + '|' + r.sku));
          return {{shown: ks.size, ownIn: [...own].every(k => ks.has(k)), own: own.size}}; }}""")
        check('Cả team: tìm theo tên MR ra địa bàn của MR', s['ownIn'] and s['shown'] >= s['own'], json.dumps(s))
        await pg.fill('#f-q', ''); await pg.wait_for_timeout(600)
        # 7) Bấm tên MR → mở FC của MR đó
        await pg.locator('#fc-body .mrs a').first.click(); await pg.wait_for_selector('#fc-body input.box')
        check('bấm tên MR → FC của MR đó', await pg.evaluate("VIEW.fcRep !== '*' && document.querySelector('#f-rep').value === VIEW.fcRep"), await pg.evaluate('VIEW.fcRep'))
        # 8) MR: không có lựa chọn Cả team
        await login(pg, 'mr05@demo.vn'); await pg.wait_for_selector('#fc-body')
        check('MR: không có ô chọn MR / Cả team, vẫn có Subtotal', await pg.locator('#f-rep').count() == 0 and await pg.locator('#fc-body tr.stot').count() == 1)
        await pg.screenshot(path='/home/claude/app/shots/b43_mr.png', full_page=False)
        # 9) Mobile
        await ctx.close(); ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        await pg.goto('file:///home/claude/app/index.html'); await login(pg, 'rffm@demo.vn'); await pg.wait_for_selector('#fc-body .mstot')
        await pg.evaluate("window.scrollTo(0, 1600)"); await pg.wait_for_timeout(200)
        m1 = await pg.evaluate("({top: Math.round(document.querySelector('.mstot').getBoundingClientRect().top), sw: document.documentElement.scrollWidth})")
        check('mobile 1 MR: thanh Subtotal dính đầu khi cuộn, không tràn', m1['top'] == 0 and m1['sw'] <= 390, json.dumps(m1))
        await pg.screenshot(path='/home/claude/app/shots/b43_mr_m.png')
        await pg.evaluate("window.scrollTo(0, 0)"); await pg.select_option('#f-rep', '*'); await pg.wait_for_selector('#f-terr')
        await pg.evaluate("window.scrollTo(0, 1400)"); await pg.wait_for_timeout(200)
        m2 = await pg.evaluate("({top: Math.round(document.querySelector('.mstot').getBoundingClientRect().top), sw: document.documentElement.scrollWidth, inputs: document.querySelectorAll('#fc-body input').length})")
        check('mobile Cả team: Subtotal dính, chỉ xem, không tràn', m2['top'] == 0 and m2['sw'] <= 390 and m2['inputs'] == 0, json.dumps(m2))
        await pg.screenshot(path='/home/claude/app/shots/b43_team_m.png')
        # 10) iPhone xoay ngang (852 × 393): bảng desktop, cột Account / SKU hẹp, header không dính, thấy được cột số
        await ctx.close(); ctx = await b.new_context(viewport={'width': 852, 'height': 393}, device_scale_factor=3, is_mobile=True, has_touch=True); pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        await pg.goto('file:///home/claude/app/index.html'); await login(pg, 'admin@demo.vn'); await pg.wait_for_selector('#fc-body table.t')
        await pg.select_option('#f-rep', '*'); await pg.wait_for_selector('#fc-body table.t'); await pg.wait_for_timeout(300)
        ls = await pg.evaluate("""() => { const th = [...document.querySelectorAll('#fc-body thead tr:first-child th')], vw = innerWidth;
          return {stick: Math.round(th[0].getBoundingClientRect().width), tgtRight: Math.round(th[6].getBoundingClientRect().right), vw, top: getComputedStyle(document.querySelector('.top')).position,
            tw: Math.round(document.querySelector('#fc-body .tw').getBoundingClientRect().height), sw: document.documentElement.scrollWidth}; }""")
        check('xoay ngang: cột Account ≤ 230px, thấy tới cột Target, header không dính, không tràn trang', ls['stick'] <= 230 and ls['tgtRight'] <= ls['vw'] and ls['top'] == 'relative' and ls['sw'] <= ls['vw'], json.dumps(ls))
        await pg.evaluate("document.querySelector('#fc-body .tw').scrollIntoView()"); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/app/shots/b44_landscape.png')
        check('không lỗi JS', not errs, str(errs))
        await b.close()
    print('KẾT QUẢ:', 'ĐẠT' if ok else 'LỖI')
asyncio.run(main())
