# Giao diện 4.8: FC Input gọn (dải KPI), ẩn 3 quý cũ, Enter/↓ xuống dòng, thanh nút đáy trên điện thoại, header gọn, form Kỳ FC
import asyncio, json
from playwright.async_api import async_playwright
XLSX = '/home/claude/app/node_modules/xlsx/dist/xlsx.full.min.js'
async def route(r):
    u = r.request.url
    if 'xlsx.full.min.js' in u: await r.fulfill(path=XLSX, content_type='application/javascript', headers={'Access-Control-Allow-Origin': '*'})
    elif u.startswith('file://'): await r.continue_()
    else: await r.abort()
async def login(pg, email, clear=True):
    await pg.goto('file:///home/claude/app/index.html'); await pg.wait_for_selector('#lg-u')
    if clear: await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_selector('#lg-u')
    await pg.select_option('#lg-u', email); await pg.click('#lg-go'); await pg.wait_for_selector('#view .kstrip, #view .kgroup, #view .ovx')
    await pg.evaluate("if (ME && ME.role === 'RFFM' && VIEW.tab === 'dash'){ VIEW.tab = 'fc'; render(); } null"); await pg.wait_for_selector('#view .kstrip, #view .kgroup')   # 4.51: RFFM vào Overview, test cũ cần FC Input
async def main():
    ok = True
    def check(name, cond, extra=''):
        nonlocal ok; ok &= bool(cond); print(('  ✓ ' if cond else '  ✗ ') + name + (f'  {extra}' if extra else ''))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900}); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); await pg.route('**/*', route)
        await login(pg, 'mr02@demo.vn'); await pg.wait_for_timeout(300)
        g = await pg.evaluate("""(() => { const i = document.querySelector('#fc-body input.box:not([disabled])'), tw = document.querySelector('#fc-body .tw');
          return {y: Math.round(i.getBoundingClientRect().top + scrollY), sw: tw.scrollWidth, cw: tw.clientWidth, strip: !!document.querySelector('#fc-kpi .kstrip'), cards: document.querySelectorAll('#fc-kpi .kgrid').length,
            th: [...document.querySelectorAll('#fc-body thead tr:first-child th')].filter(t => getComputedStyle(t).display !== 'none').map(t => t.innerText.split('\\n')[0])}; })()""")
        check('desktop: ô nhập đầu tiên trong màn hình đầu (y < 520)', g['y'] < 520, f"y={g['y']}")
        check('desktop 1440: bảng không cuộn ngang, thấy cột Note', g['sw'] <= g['cw'] + 1 and any('Note' in x for x in g['th']), f"{g['sw']}/{g['cw']}")
        check('mặc định: dải KPI, không có thẻ lớn; ẩn 3 quý cũ', g['strip'] and g['cards'] == 0 and "Q4'25" not in g['th'] and "Q3'26" in g['th'], ' | '.join(g['th'][:6]))
        # Hiện 3 quý cũ, nhớ sau khi tải lại
        await pg.click('#f-hist'); await pg.wait_for_timeout(200)
        th2 = await pg.evaluate("[...document.querySelectorAll('#fc-body thead tr:first-child th')].filter(t => getComputedStyle(t).display !== 'none').map(t => t.innerText.split('\\n')[0])")
        check('nút Hiện Q4\'25–Q2\'26: hiện đủ 4 quý', "Q4'25" in th2 and "Q2'26" in th2, (await pg.inner_text('#f-hist')))
        # Chi tiết KPI
        await pg.click('#fc-kpi [data-k="more"]'); await pg.wait_for_timeout(150)
        check('bấm Chi tiết: hiện thẻ KPI + 3 tháng', await pg.locator('#fc-kpi .kgrid').count() == 2 and await pg.locator('#fc-kpi .months').count() == 1)
        await pg.reload(); await pg.wait_for_selector('#view .kstrip, #view .kgroup, #view .ovx'); await pg.wait_for_timeout(200)
        keep = await pg.evaluate("({hist: !document.querySelector('#fc-body table.t').classList.contains('nohist'), open: !!document.querySelector('#fc-kpi .kgrid')})")
        check('nhớ lựa chọn (quý cũ, chi tiết) trên máy', keep['hist'] and keep['open'], json.dumps(keep))
        await pg.click('#fc-kpi [data-k="more"]'); await pg.click('#f-hist'); await pg.wait_for_timeout(150)
        # Enter / ↓ / ↑ xuống, lên ô cùng cột
        ids = await pg.evaluate("[...document.querySelectorAll('#fc-body input.box[data-f=\"m3\"]:not([disabled])')].slice(0, 3).map(x => x.dataset.id)")
        await pg.focus(f'#fc-body input.box[data-f="m3"][data-id="{ids[0]}"]'); await pg.keyboard.press('Enter')
        a1 = await pg.evaluate("document.activeElement.dataset.id + '|' + document.activeElement.dataset.f")
        await pg.keyboard.press('ArrowDown'); a2 = await pg.evaluate("document.activeElement.dataset.id")
        await pg.keyboard.press('ArrowUp'); await pg.wait_for_timeout(60); a3 = await pg.evaluate("document.activeElement.dataset.id")
        sel = await pg.evaluate("document.activeElement.selectionStart === 0 && document.activeElement.selectionEnd === document.activeElement.value.length")
        check('Enter / ↓ xuống dòng dưới cùng tháng, ↑ lên lại', a1 == f'{ids[1]}|m3' and a2 == ids[2] and a3 == ids[1], f'{ids} → {a1}, {a2}, {a3}')
        check('vào ô là chọn sẵn số cũ (gõ đè)', sel)
        # Gõ số → dải KPI cập nhật
        before = await pg.inner_text('#fc-kpi .kfc .kv'); await pg.keyboard.type('999'); await pg.wait_for_timeout(500); after = await pg.inner_text('#fc-kpi .kfc .kv')
        check('gõ FC: dải KPI tự cập nhật', before != after, f'{before} → {after}')
        # Việc cần xử lý → lọc
        n = await pg.locator('#fc-kpi [data-k="need"]').count()
        if n:
            await pg.click('#fc-kpi [data-k="need"]'); await pg.wait_for_timeout(200)
            check('bấm "dòng cần lý do": lọc đúng các dòng đó', await pg.eval_on_selector('#f-flt', 'e => e.value') == 'need')
        # Admin: form Kỳ FC & quy tắc lưu được
        await pg.evaluate("document.querySelector('#logout').click()"); await login(pg, 'admin@demo.vn'); await pg.click('.tab[data-tab="admin"]'); await pg.wait_for_selector('#s-save')
        await pg.fill('#s-x', 'Vacant,New MR,Uncovered,Test'); await pg.fill('#s-rp', '40'); await pg.click('#s-save'); await pg.wait_for_timeout(400)
        st = await pg.evaluate("({x: D.settings.exclude_keywords, rp: D.settings.fc_rule_pct, fields: document.querySelectorAll('.fgrid .fld').length})")
        check('Admin · Kỳ FC & quy tắc: lưu được (form mới)', st['x'].endswith('Test') and abs(st['rp'] - 0.4) < 1e-9, json.dumps(st))
        # Admin: tab con dạng segmented, chuyển được; ô nhập trong bảng có kiểu app
        await pg.click('[data-at="mapping"]'); await pg.wait_for_timeout(200)
        ad = await pg.evaluate("({on: document.querySelector('.abar .dnav button.on')?.dataset.at, r: getComputedStyle(document.querySelector('#adm .t input[data-k=\"ratio\"]')).borderRadius})")
        check('Admin: tab con dạng segmented, ô ratio cùng kiểu app', ad['on'] == 'mapping' and ad['r'] in ('6px', '10px'), json.dumps(ad))
        # Laptop 1280 / 1366: bảng FC không cuộn ngang
        for w in (1280, 1366):
            pl = await (await b.new_context(viewport={'width': w, 'height': 800})).new_page(); await pl.route('**/*', route); await login(pl, 'mr02@demo.vn'); await pl.wait_for_timeout(200)
            sw = await pl.evaluate("(() => { const tw = document.querySelector('#fc-body .tw'); return [tw.scrollWidth, tw.clientWidth]; })()")
            check(f'laptop {w}: bảng FC không cuộn ngang', sw[0] <= sw[1] + 1, sw)
        # Mobile
        pm = await (await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)).new_page(); pm.on('pageerror', lambda e: errs.append(str(e))); await pm.route('**/*', route)
        await login(pm, 'mr02@demo.vn'); await pm.wait_for_timeout(300)
        m = await pm.evaluate("""(() => { const i = document.querySelector('#fc-body input.box:not([disabled])'), bar = document.querySelector('.mact');
          return {hdr: Math.round(document.querySelector('.top').getBoundingClientRect().height), y: Math.round(i.getBoundingClientRect().top + scrollY), demo: Math.round(document.querySelector('.demo-banner').getBoundingClientRect().height),
            bar: bar ? getComputedStyle(bar).position : null, submitInBar: !!(bar && bar.querySelector('#submit')), nSubmit: document.querySelectorAll('#submit').length, sw: document.documentElement.scrollWidth}; })()""")
        check('mobile: header gọn (≤ 125px)', m['hdr'] <= 125, f"{m['hdr']}px")
        check('mobile: ô nhập đầu tiên trong ~1 màn hình (không tính dải DEMO)', m['y'] - m['demo'] < 844, f"y={m['y']} (demo {m['demo']})")
        check('mobile: nút Submit nằm ở thanh cố định đáy màn hình, chỉ 1 nút', m['bar'] == 'fixed' and m['submitInBar'] and m['nSubmit'] == 1, json.dumps(m))
        check('mobile: không tràn ngang', m['sw'] <= 390, m['sw'])
        await pm.click('.tab[data-tab="dash"]'); await pm.wait_for_timeout(300)
        d = await pm.evaluate("({sw: document.documentElement.scrollWidth, f: [...document.querySelectorAll('.filters .fl select')].map(s => Math.round(s.getBoundingClientRect().width))})")
        check('mobile Dashboard: 2 ô lọc chung 1 hàng, không tràn', d['sw'] <= 390 and len(d['f']) == 2 and all(w < 200 for w in d['f']), json.dumps(d))
        check('không lỗi JS', not errs, errs[:3])
        await b.close()
    print('KẾT QUẢ:', 'ĐẠT' if ok else 'LỖI')
if __name__ == "__main__": asyncio.run(main())
