# 4.45: đồng bộ tức thì (Realtime) — ghép số người khác sửa vào máy đang mở; ghi chú Địa bàn 1 MR ở Cả team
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
        r = await pg.evaluate("""(() => { VIEW.fcFlt = 'all'; viewFC(); const r = ROWS.find(r => r.rep_name === ME.rep_name && !r.nl && r.mst[2] === 'future' && document.querySelector(`#fc-body input[data-id="${r.id}"][data-f="m3"]`)); return r && {id: r.id, m3: r.f.m3, m2: r.f.m2, fcv: r.fcv}; })()""")
        ck(r, f'có dòng để thử {r}')
        rec = lambda m2, m3, by='admin@demo.vn': f"onRemoteFC({{period: PK, mapping_id: {r['id']}, m1: ROWS.find(x => x.id === {r['id']}).f.m1 ?? null, m2: {m2}, m3: {m3}, note: '', reason: null, updated_by: '{by}', updated_at: new Date().toISOString()}})"
        # 1) không gõ: nhận số mới → vẽ lại, ô hiện số mới, có thông báo
        await pg.evaluate("document.activeElement && document.activeElement.blur()")
        await pg.evaluate(rec('null', 777)); await pg.wait_for_timeout(700)
        st = await pg.evaluate(f"(() => {{ const r = ROWS.find(x => x.id === {r['id']}); return {{f: r.f.m3, inp: document.querySelector('#fc-body input[data-id=\"{r['id']}\"][data-f=\"m3\"]').value, toast: (document.querySelector('.toast') || {{}}).textContent || '', fcv: r.fcv}}; }})()")
        ck(st['f'] == 777 and st['inp'] == '777' and st['fcv'] != r['fcv'], f'admin sửa → máy MR có số mới ngay {st}')
        ck('vừa cập nhật FC' in st['toast'], f'thông báo ai vừa sửa: {st["toast"]}')
        # 2) đang gõ dở ô m3 (chưa lưu) → giữ số đang gõ, ô khác (m2) nhận số mới
        sel = f'#fc-body input[data-id="{r["id"]}"][data-f="m3"]'
        await pg.focus(sel); await pg.fill(sel, '55'); await pg.wait_for_timeout(100)
        await pg.evaluate(rec(12, 999)); await pg.wait_for_timeout(700)
        st2 = await pg.evaluate(f"(() => {{ const r = ROWS.find(x => x.id === {r['id']}); return {{m3: r.f.m3, m2: r.f.m2, inp: document.querySelector('{sel}').value}}; }})()")
        ck(st2['m3'] == 55 and st2['inp'] == '55' and st2['m2'] == 12, f'đang gõ: giữ ô đang gõ, nhận ô khác {st2}')
        # 3) thay đổi của chính mình: bỏ qua
        await pg.wait_for_timeout(1200)
        await pg.evaluate("document.activeElement.blur()")
        await pg.evaluate(rec(12, 1, 'mr02@demo.vn')); await pg.wait_for_timeout(600)
        ck(await pg.evaluate(f"ROWS.find(x => x.id === {r['id']}).f.m3") == 55, 'thay đổi của chính mình không ghép lại')
        # 4) Cả team → Địa bàn 1 MR: ghi chú số cả account vs phần của MR
        await pg.evaluate("document.querySelector('#logout').click()"); await test_ui48.login(pg, 'admin@demo.vn', clear=False); await pg.wait_for_timeout(400)
        await pg.select_option('#f-rep', '*'); await pg.wait_for_selector('#f-terr')
        rep = await pg.evaluate("[...document.querySelectorAll('#f-terr option')].map(o => o.value).filter(Boolean)[1]")
        await pg.select_option('#f-terr', rep); await pg.wait_for_timeout(500)
        t = await pg.evaluate("(document.querySelector('.terrn') || {}).textContent || ''")
        mine = await pg.evaluate(f"(() => {{ const a = agg(ALLROWS.filter(r => r.rep_name === '{rep}' && !r.nl && vTeams().includes(r.team))); return big(a.fcv); }})()")
        ck('cả account' in t and f'Phần của {rep}' in t and mine in t, f'ghi chú Địa bàn {rep}: phần của MR khớp FC của MR ({mine})')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
