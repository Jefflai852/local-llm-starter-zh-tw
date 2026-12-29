import tempfile
import threading
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
from web import create_server

with tempfile.TemporaryDirectory() as folder, create_server(Path(folder)) as server, sync_playwright() as p:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = "http://" + server.host
    browser = p.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page()
    page.goto(url)
    page.click("#example")
    page.click("#save")
    page.wait_for_selector("li")
    page.click("#go")
    page.wait_for_function("document.querySelector('#output').textContent.includes('星期五')")
    page.set_input_files("#file", {"name":"note.txt","mimeType":"text/plain","buffer":b"demo"})
    page.wait_for_selector("li:nth-child(2)")
    for width in (360, 1280):
        page.set_viewport_size({"width":width,"height":800})
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    for origin,name,status in [('https://example.org','a.txt',403),(url,'../a.txt',400),(url,'note.txt',409)]:
        response = page.request.post(url+'/add', headers={'Origin':origin}, data={'name':name,'content':'overwrite'})
        assert response.status == status, response.status
    assert Path(folder,'note.txt').read_text() == 'demo'
    browser.close()
    server.shutdown()
    print('Web tests passed')
