"""開發測試需安裝 playwright 及 Chromium。"""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page(viewport={"width": 360, "height": 800})
    page.set_content(Path("start.html").read_text(encoding="utf-8"))
    for system in ["linux", "mac", "windows"]:
        page.select_option("#os", system)
        assert page.get_attribute("main a", "href").endswith("/" + system)
        for i, size in enumerate(["0.5", "1.5", "3", "7"]):
            page.select_option("#ram", index=i)
            name = f"qwen2.5:{size}b"
            commands = page.locator("code").all_text_contents()
            assert commands[2:4] == ["ollama pull " + name, "ollama run " + name]
            assert "FROM " + name in page.inner_text("main")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    browser.close()
    print("12 combinations passed")
