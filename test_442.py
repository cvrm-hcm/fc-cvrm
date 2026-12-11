# 4.42: design system theo DESIGN.md áp đều mọi tab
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
        await pg.evaluate("VIEW.tab = 'dash'; VIEW.dTab = 'ov'; render()"); await pg.wait_for_timeout(900)
        st = await pg.evaluate("""(() => { const cs = (s, p) => { const e = document.querySelector(s); return e ? getComputedStyle(e)[p] : null; };
          return {nav: (getComputedStyle(document.querySelector('.side .tab.on .i')).backgroundColor === 'rgba(0, 0, 0, 0)' ? cs('.tind', 'backgroundColor') : cs('.side .tab.on .i', 'backgroundColor')), navRow: cs('.side .tab.on', 'backgroundColor'), th: cs('.t th', 'backgroundColor'), card: cs('.card', 'borderRadius'),
            btn: cs('.btn', 'borderRadius'), xp: document.querySelectorAll('.xp').length, xpOn: document.querySelectorAll('.xp.on').length, otic: document.querySelectorAll('.otd .otic').length,
            hv: document.querySelectorAll('.hb .hv').length, cur: document.querySelectorAll('.cols .g.cur, .ovm.cur').length, act: document.querySelectorAll('#ov-act .ova').length}; })()""")
        ck(st['nav'] == 'rgb(40, 74, 132)' and st['navRow'] in ('rgba(0, 0, 0, 0)', 'transparent'), f"menu trái: vòng tròn tô navy, không tô cả hàng {st['nav']} {st['navRow']}")
        ck(st['th'] == 'rgb(233, 240, 251)', f"header bảng đổ nền {st['th']}")
        ck(st['card'] == '24px' and st['btn'] == '999px', 'card bo 24, nút pill')
        ck(st['xp'] >= 3 and st['xpOn'] >= 1 and st['cur'] >= 1, 'chart: nhãn trục dạng pill, kỳ hiện tại tô + nền cột (4.59: bỏ chart quý ở Overview)')
        ck(st['otic'] >= 1, 'card việc cần xử lý có icon tròn')
        ck(st['hv'] >= 3, 'bar FC vs target by MR có số phía trên thanh')
        ck(st['act'] >= 1, 'demo: có Hoạt động gần đây')
        await pg.evaluate("VIEW.tab = 'dash'; VIEW.dTab = 'wk'; render()"); await pg.wait_for_timeout(600)
        lk = await pg.evaluate("(() => { const e = [...document.querySelectorAll('.chip.lk')][0]; return e ? getComputedStyle(e).display : 'none'; })()")
        ck(lk in ('inline-block', 'none'), f'chip khoá không bị phình thành khối ({lk})')
        await pg.evaluate("VIEW.tab = 'fc'; render()"); await pg.wait_for_timeout(500)
        kc = await pg.evaluate("(() => { const e = document.querySelector('.kc'); const s = getComputedStyle(e); return {r: s.borderRadius, ov: [...document.querySelectorAll('.kv')].every(v => v.scrollWidth <= v.clientWidth + 1)}; })()")
        ck(kc['r'] == '18px' and kc['ov'], f'FC Input: dải KPI thành tile, số không tràn {kc}')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
