"""Offline browser QA. Phaser is already downloaded before starting this process."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

root = Path("pilot-output")
with sync_playwright() as pw:
    chrome = pw.chromium.launch(executable_path=os.getenv("BROWSER_BIN"),args=["--disable-webgl"])
    for height in (700,844):
        page = chrome.new_page(viewport=dict(width=390,height=height),has_touch=True,is_mobile=True)
        errors = []
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("console",lambda msg: errors.append(msg.text) if msg.type=="error" else None)
        page.route("https://cdnjs.cloudflare.com/ajax/libs/phaser/3.60.0/phaser.min.js",
                   lambda r:r.fulfill(path="phaser.js",content_type="application/javascript"))
        page.goto((root/"index.html").resolve().as_uri())
        page.wait_for_function("typeof GameScene !== 'undefined' && document.querySelector('canvas')!==null")
        page.evaluate("()=>{const fn=GameScene.prototype.create;GameScene.prototype.create=function(){window.s=this;return fn.call(this)}}")
        page.wait_for_timeout(900)
        page.touchscreen.tap(195,612*height/844)
        page.wait_for_function("window.s && s._dockSlots?.clean")
        page.wait_for_timeout(550)
        for key in ["purge","frein","clean"]:
            x,y=page.evaluate("""k=>{let b=s._dockSlots[k],r=document.querySelector('canvas').getBoundingClientRect();
            return [r.left+(b.sx+b.sw/2)*r.width/390,r.top+(b.sy+18)*r.height/844]}""",key)
            page.touchscreen.tap(x,y)
            page.wait_for_selector('#guide[open]',timeout=2500)
            page.wait_for_function('s.scene.isPaused()')
            assert page.locator('section:visible').get_attribute('data-bonus')==key
            assert 'Stock 0/' in page.locator('section:visible output').inner_text()
            assert page.evaluate('guide.scrollWidth<=guide.clientWidth+1')
            assert page.locator('section:visible p').count()==4
            if key=='clean': assert 'Secteur 2' in page.locator('section:visible output').inner_text()
            page.screenshot(path=str(root/f"{key}-{height}.png"))
            page.locator('[data-tab="frein"]').tap()
            assert page.locator('section:visible').get_attribute('data-bonus')=='frein'
            page.get_by_text("REPRENDRE",exact=True).tap()
            page.wait_for_function('!guide.open && !s.scene.isPaused()')
            page.wait_for_timeout(200)
        for i,(x,y) in enumerate([(165,354),(225,414),(165,474),(105,414),(165,354)]):
            page.mouse.move(195+(x-195)*height/844,y*height/844,steps=4)
            if i==0: page.mouse.down()
        page.mouse.up()
        page.wait_for_function('s.pad && s.pad.key==="frein"',timeout=4500)
        for _ in range(3):
            page.touchscreen.tap(195,615*height/844)
            page.wait_for_timeout(100)
        page.wait_for_function("s.bonusStacks.frein===1 && s.loopsClosedRun===1",timeout=5500)
        assert not errors, errors
        print("PASS",height,"all panels, pause, Vortex, +1 FREIN")
        page.close()
    chrome.close()
