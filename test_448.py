# 4.48: xoay ngang / iPad / laptop: menu trái cố định khi cuộn; điện thoại dọc giữ thanh đáy ẩn khi lướt xuống; vòng tròn tab trượt mượt
import asyncio, sys
sys.path.insert(0, '/home/claude/app')
from playwright.async_api import async_playwright
import test_ui48
ok = []
def ck(c, m): ok.append(bool(c)); print(('  ✓ ' if c else '  ✗ ') + m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); errs = []
        for vw, vh, nm in [(1440, 900, 'laptop'), (1180, 820, 'iPad ngang'), (820, 1180, 'iPad dọc'), (852, 393, 'điện thoại ngang')]:
            pg = await (await b.new_context(viewport={'width': vw, 'height': vh}, has_touch=vw < 1300, is_mobile=vh < 400)).new_page(); await pg.route('**/*', test_ui48.route); pg.on('pageerror', lambda e: errs.append(str(e)))
            await test_ui48.login(pg, 'admin@demo.vn'); await pg.evaluate("VIEW.tab = 'ls'; render()"); await pg.wait_for_timeout(400)
            await pg.evaluate("scrollTo(0, 1200)"); await pg.wait_for_timeout(300)
            r = await pg.evaluate("(() => { const s = document.querySelector('.side'), tabs = [...document.querySelectorAll('.side .tab')], last = tabs[tabs.length - 1].getBoundingClientRect(), m = document.querySelector('.smain').getBoundingClientRect(); return {top: Math.round(s.getBoundingClientRect().top), pos: getComputedStyle(s).position, lastBottom: Math.round(last.bottom), vh: innerHeight, sw: document.documentElement.scrollWidth, vw: innerWidth, mainL: Math.round(m.left), sideW: Math.round(s.getBoundingClientRect().width)}; })()")
            ck(r['pos'] == 'fixed' and r['top'] in (0, 14) and r['lastBottom'] <= r['vh'] and r['sw'] <= r['vw'] and r['mainL'] >= r['sideW'] - 1, f'{nm} {vw}×{vh}: menu trái cố định khi cuộn, đủ tab trong màn hình, không đè nội dung {r}')
            await pg.click('.side .tab[data-tab="dash"]'); await pg.wait_for_timeout(120)
            mid = await pg.evaluate("(() => { const i = document.querySelector('.tind'), on = document.querySelector('.side .tab.on .i').getBoundingClientRect(), r = i.getBoundingClientRect(); return {d: Math.round(Math.abs(r.top - on.top) + Math.abs(r.left - on.left)), main: !!document.querySelector('main.tabin')}; })()")
            await pg.wait_for_timeout(600)
            end = await pg.evaluate("(() => { const i = document.querySelector('.tind').getBoundingClientRect(), on = document.querySelector('.side .tab.on .i').getBoundingClientRect(); return Math.round(Math.abs(i.top - on.top) + Math.abs(i.left - on.left)); })()")
            ck(mid['d'] > 4 and end <= 1 and mid['main'], f'{nm}: vòng tròn trượt sang tab mới (giữa chừng lệch {mid["d"]}px, cuối {end}px), nội dung hiện dần')
        m = await (await b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)).new_page(); await m.route('**/*', test_ui48.route)
        await test_ui48.login(m, 'admin@demo.vn', clear=False); await m.evaluate("VIEW.tab = 'dash'; render()"); await m.wait_for_timeout(500)
        for y in range(0, 900, 60): await m.evaluate(f"scrollTo(0, {y})"); await m.wait_for_timeout(20)
        await m.wait_for_timeout(300)
        ck(await m.evaluate("document.body.classList.contains('tbh')"), 'điện thoại dọc: lướt xuống vẫn ẩn thanh đáy như cũ')
        ck(not errs, 'không lỗi JS ' + str(errs[:2]))
        await b.close()
asyncio.run(main()); print('PASS' if all(ok) else 'FAIL')
