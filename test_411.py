# Bản 4.11: tên app, chặn submit khi còn việc cần xử lý, New launch xếp Gov → Priv → Clinic, Dashboard Overview / By MR, chi tiết account theo brand × kênh (demo)
import asyncio, json
from playwright.async_api import async_playwright
from test_merge import route, login, setbox
async def main():
    ok = True
    def check(name, cond, extra=''):
        nonlocal ok; ok &= bool(cond); print(('  ✓ ' if cond else '  ✗ ') + name + (f'  {extra}' if extra else ''))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await (await b.new_context(viewport={'width': 1440, 'height': 900})).new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        print('A) Tên app + submit')
        await login(pg, 'mr02@demo.vn')
        hd = await pg.evaluate("({t: document.title, h: document.querySelector('header .brand .lg').textContent})")
        check('header + tab trình duyệt: FC Sale Team HCM', hd == {'t': 'FC Sale Team HCM', 'h': 'FC Sale Team HCM'}, json.dumps(hd))
        await pg.select_option('#f-flt', 'all'); await pg.wait_for_timeout(200)
        # dọn mọi dòng cần lý do để chỉ còn điều kiện "chưa nhập"
        await pg.evaluate("""(() => { D.subs[ME.rep_name] = {status: 'draft'}; ROWS.filter(r => r.rep_name === ME.rep_name && (r.flag || r.needReason)).forEach(r => { r.f.reason = REASONS[0]; }); ROWS.filter(r => r.rep_name === ME.rep_name).forEach(r => [0, 1, 2].forEach(i => { const k = 'm' + (i + 1); if (r.mst[i] !== 'closed' && (r.f[k] === null || r.f[k] === undefined || r.f[k] === '')) r.f[k] = 0; })); ALLROWS.forEach(derive); mergeUnits(ALLROWS); })()""")   # 4.47: mọi tháng chưa chốt phải có số
        rid = await pg.evaluate("""(() => { const r = ROWS.find(r => r.rep_name === ME.rep_name && !r.mu && r.baseV >= RULE.min && r.f.m3 !== undefined && r.f.m3 !== null); return r && r.id; })()""")
        await pg.evaluate(f"""(() => {{ const r = ALLROWS.find(x => x.id === {rid}); r.f.m2 = null; r.f.m3 = null; r.f.m1 = null; derive(r); }})()""")
        await pg.evaluate("viewFC()"); await pg.wait_for_timeout(200)
        n0 = await pg.evaluate("ROWS.filter(r => r.rep_name === ME.rep_name && r.unfilledHist).length")
        kt = await pg.evaluate("[...document.querySelectorAll('.kto .kt')].map(a => a.className + ':' + a.textContent)")
        await pg.click('#submit'); await pg.wait_for_timeout(500)
        st = await pg.evaluate("({modal: !!document.querySelector('.modal'), flt: document.querySelector('#f-flt').value, toast: document.querySelector('.toast')?.textContent || '', st: repStatus(ME.rep_name)})")
        check('còn dòng có sales / target chưa nhập FC: không submit được, tự lọc dòng đó', n0 >= 1 and not st['modal'] and st['flt'] == 'empty' and 'ô trống' in st['toast'] and st['st'] == 'draft', json.dumps({'n0': n0, **st}))
        check('dải Việc cần xử lý: "còn ô trống" tô đỏ như "cần lý do"', any('bad' in x and 'ô trống' in x for x in kt), json.dumps(kt))
        await pg.select_option('#f-flt', 'all'); await pg.wait_for_timeout(250); await setbox(pg, rid, 'm3', 0); await pg.evaluate(f"(() => {{ const r = ALLROWS.find(x => x.id === {rid}); [0, 1, 2].forEach(i => {{ if (r.mst[i] !== 'closed' && (r.f['m' + (i + 1)] ?? '') === '') r.f['m' + (i + 1)] = 0; }}); derive(r); }})()"); await pg.wait_for_timeout(300)   # 4.47: đủ mọi tháng chưa chốt
        await pg.click('#submit'); await pg.wait_for_timeout(400)
        for _ in range(40):   # 4.46: dòng địa bàn chung lệch ratio → chọn theo partner
            if not await pg.locator('.rtbg').count(): break
            await pg.click('.rtbg [data-a="0"]'); await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(400)
        if not await pg.locator('.modal').count():   # số đổi theo ratio có thể sinh dòng cần lý do → chọn lý do rồi submit lại
            await pg.evaluate("ROWS.filter(r => r.rep_name === ME.rep_name && r.needReason).forEach(r => { r.f.reason = REASONS[0]; }); ALLROWS.forEach(derive); mergeUnits(ALLROWS); window.__N = ROWS.filter(r => r.rep_name === ME.rep_name && (r.needReason || r.unfilledHist)).map(r => [r.id, r.needReason, r.unfilledHist, r.flag]); null")
            await pg.click('#submit'); await pg.wait_for_timeout(500)
        need = await pg.evaluate("ROWS.filter(r => r.rep_name === ME.rep_name && (r.needReason || r.unfilledHist)).length")
        md = await pg.evaluate("!!document.querySelector('.modal')")
        if md: await pg.click('.modal [data-a="1"]'); await pg.wait_for_timeout(500)
        check('nhập 0 cho dòng đó (đủ lý do): submit được', need == 0 and md and await pg.evaluate("repStatus(ME.rep_name)") == 'submitted', f'need={need} modal={md}')
        print('B) New launch xếp theo kênh')
        await pg.click('[data-tab="fc"]'); await pg.wait_for_timeout(200); await pg.click('[data-fm="nl"]'); await pg.wait_for_selector('#nl-kpi')
        await login(pg, 'admin@demo.vn', clear=False); await pg.click('[data-tab="fc"]'); await pg.wait_for_selector('#f-rep'); await pg.select_option('#f-rep', '*'); await pg.wait_for_timeout(300)
        if await pg.locator('[data-fm="nl"]').count(): await pg.click('[data-fm="nl"]'); await pg.wait_for_selector('#nl-kpi')
        o = await pg.evaluate("""(() => { const segs = [...document.querySelectorAll('#fc-body tr.acc')].map(t => t.querySelector('select.segsel')?.value ?? ''); const hd = [...document.querySelectorAll('#fc-body tr.nlsegh')].map(t => t.className.split(' ')[1]);
          const fc = [...document.querySelectorAll('#fc-body tr.acc')].map(t => +t.querySelector('[data-nag="box"]').textContent.replace(/,/g, '')); return {segs, hd, fc}; })()""")
        ordr = {'gov': 0, 'priv': 1, 'clinic': 2, '': 3}; idx = [ordr[x] for x in o['segs']]
        check('New launch: BV xếp Gov → Priv → Clinic, mỗi kênh có dòng tiêu đề', idx == sorted(idx) and len(set(o['segs'])) >= 2 and o['hd'] == [x or 'none' for x in dict.fromkeys(o['segs'])], json.dumps({'segs': o['segs'][:12], 'hd': o['hd']}))
        print('C) Dashboard')
        await pg.click('[data-tab="dash"]'); await pg.wait_for_selector('[data-dt="ov"]'); await pg.click('[data-dt="ov"]'); await pg.wait_for_timeout(400)
        ov = await pg.evaluate("""(() => { const el = document.querySelector('#dt'), kids = [...el.children].map(c => c.querySelector('h3')?.textContent || c.className); return {kids: kids.slice(0, 7), readme: !!document.querySelector('.readme') || el.textContent.includes('Cách đọc')}; })()""")
        check('Overview (4.25.3): KPI → việc cần xử lý → Bridge / MR → Forecast → By channel, By type BV; bỏ "Cách đọc"', ov['kids'][2] == 'att' and ov['kids'][3].startswith('Bridge') and ov['kids'][4].startswith('Forecast Q4-2026') and ov['kids'][5] == 'By channel' and not ov['readme'], json.dumps(ov))
        await pg.click('[data-dt="mr"]'); await pg.wait_for_timeout(400)
        mr = await pg.evaluate("""(() => { const t = document.querySelector('#dt table.t'), th = [...t.querySelectorAll('thead th')].map(x => x.textContent.trim()), tot = [...t.querySelectorAll('tr.tot td')].map(x => x.textContent.trim()), r1 = [...t.querySelectorAll('tbody tr')][0].children.length;
          const a = agg(ROWS); return {th, n: th.length, r1, nt: tot.length, gq: tot[th.indexOf('Gr vs ' + P[3].label)], egq: a.filled ? (a.gQ >= 0 ? '+' : '') : '', pq: P[3].label}; })()""")
        gone = ['Gap vs target', 'FC vs TB 2Q', 'Account rủi ro', 'Gap ở các account']
        check('By MR: bỏ Gap vs target, FC vs TB 2Q, Account rủi ro, Gap ở các account; thêm Gr vs quý trước', not any(g in mr['th'] for g in gone) and 'Gr vs ' + mr['pq'] in mr['th'] and 'Gr vs LYSP' in mr['th'] and mr['n'] == mr['r1'] == mr['nt'], json.dumps(mr))
        print('D) Forecast theo brand (cả 2 team) + Target FY + Excel')
        await pg.evaluate("setTeam('ALL')"); await pg.wait_for_timeout(300); await pg.click('[data-tab="dash"]'); await pg.click('[data-dt="ov"]'); await pg.wait_for_selector('.fyc')
        fy = await pg.evaluate("""(() => { const d = fyData(), a = agg(ROWS), kids = [...document.querySelector('#dt').children].map(c => c.querySelector('h3')?.textContent || c.className);
          const teams = new Set(d.list.map(o => o.team)), tot = [...document.querySelectorAll('.fyt tr.tot td')].map(x => x.textContent.trim()), th = [...document.querySelectorAll('.fyt thead th')].map(x => x.textContent.trim());
          return {pos: kids.indexOf(kids.find(k => /^Forecast Q4-2026/.test(k))), teams: [...teams], fc: Math.round(d.tot.fc), efc: Math.round(a.fcv), tgt: Math.round(d.tot.tgt), etgt: Math.round(a.tgt + TGT_OPEN.reduce((x, t) => x + num(t.value), 0)),
            ly: Math.round(d.tot.ly), ely: Math.round(a.act[0]), totFc: tot[th.indexOf('Gr vs FY25') - 0] !== undefined, n: th.length, nt: tot.length, fyAch: d.tot.achFY, ytdQ: d.ytdLb}; })()""")
        check('Overview: bảng Forecast Q4-2026 sau Bridge, đủ brand 2 team; FC / target / Act. Q4\'25 khớp tổng', fy['pos'] == 4 and set(fy['teams']) == {'CVRM', 'WHC'} and abs(fy['fc'] - fy['efc']) <= 1 and abs(fy['tgt'] - fy['etgt']) <= 1 and abs(fy['ly'] - fy['ely']) <= 1 and fy['n'] == fy['nt'] and fy['ytdQ'] == "Q3'26", json.dumps(fy))
        await pg.evaluate("fyEdit()"); await pg.wait_for_selector('[data-fyb]')
        b0 = await pg.evaluate("document.querySelector('[data-fyb]').dataset.fyb")
        await pg.fill(f'[data-fyb="{b0}"]', '12,345,678,900'); await pg.click('.modal [data-a="1"]'); await pg.wait_for_timeout(400)
        sv = await pg.evaluate(f"""(() => {{ const o = fyData().list.find(x => x.b === '{b0}'); return {{v: o.tgtFY, ach: o.achFY, exp: (o.ytd + o.fc) / 12345678900, db: (STORE.db.targets['2026FY'] || []).filter(t => t.sku === '{b0}').map(t => t.value)}}; }})()""")
        check('Nhập Target FY: lưu theo brand, %Ach FY = (YTD + FC Q4) / Target FY', sv['v'] == 12345678900 and abs(sv['ach'] - sv['exp']) < 1e-9 and sv['db'] == [12345678900], json.dumps(sv))
        async with pg.expect_download() as dl: await pg.click('#fy-exp')
        fn = (await dl.value).suggested_filename; await (await dl.value).save_as('/tmp/xl/t_fy.xlsx')
        import openpyxl
        ws = openpyxl.load_workbook('/tmp/xl/t_fy.xlsx').active; hdr = [c.value for c in ws[4]]; last = next([c.value for c in r] for r in ws.iter_rows(min_row=5) if r[0].value == 'Grand Total'); labs = [r[0].value for r in ws.iter_rows(min_row=5)]; print('  rows', labs)
        check('Excel Forecast: tên file, tiêu đề, 14 cột như mẫu, dòng Grand Total có công thức', fn == 'Forecast_Q4-2026_HCM.xlsx' and ws['A1'].value == 'Forecast Q4-2026' and len(hdr) == 14 and hdr[0] == 'Row Labels' and hdr[-1] == '% Growth vs FY 2025' and last[0] == 'Grand Total' and str(last[1]).startswith('=SUBTOTAL') and labs.index('Grand Total') < labs.index('New launch') < labs.index('QLAIRA') and 'Total CVRM' in labs and labs.index('Total CVRM') < labs.index('Total WHC') < labs.index('Grand Total'), f"{fn} {hdr[:3]} … {hdr[-2:]} {last[:2]}")
        print('errors', errs); ok &= not errs
    print('PASS' if ok else 'FAIL')
asyncio.run(main())
