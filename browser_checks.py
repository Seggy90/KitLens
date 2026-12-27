"""Run with Playwright installed and a local Chromium browser."""
import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from run import ROOT,Handler,HTTPServer
from threading import Thread

server=HTTPServer(('127.0.0.1',8765),Handler)
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
    page=b.new_page()
    page.set_default_timeout(5000)
    def check(expected):
        actual=page.inner_text('#decision')
        assert actual==expected,(actual,expected)
    page.goto((ROOT/'KitLens.html').as_uri())
    check('MATCH')
    page.click('text=Box B')
    check('HOLD')
    page.click('text=Box C')
    check('RETAKE')
    page.click('#sample')
    check('REVIEW')
    page.click('summary')
    page.fill('#edit','BK-218|12')
    page.click('#apply')
    check('MATCH')
    with page.expect_download() as d:
        page.click('#save')
    evidence=json.loads(d.value.path().read_text())
    assert evidence['second_view']['raw']!=evidence['scan']['raw']
    assert evidence['manual_edits']==['BK-218|12']
    page.click('#reset')
    page.click('text=Box A')
    assert not page.input_value('#edit')
    page.goto('http://127.0.0.1:8765')
    page.locator('#attach').wait_for()
    runs=json.loads((ROOT/'runs.json').read_text())
    for response,expected in [(runs[1],'HOLD'),(runs[0],'RETAKE'),(runs[2],'RETAKE')]:
        page.route('**/scan',lambda route:route.fulfill(json=response),times=1)
        page.set_input_files('#extra',ROOT/response['image'])
        page.locator('#reset').wait_for()
        check(expected)
        page.click('#reset')
    page.set_viewport_size({'width':390,'height':840})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    b.close()
server.shutdown()
print('PASS: offline replay, review, export, mocked conflict, duplicate, unreadable and mobile layout')
