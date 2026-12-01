from playwright.sync_api import Page, expect

def test_baidu_search(page: Page):
    page.goto("https://www.baidu.com")
    expect(page).to_have_title("百度一下，你就知道")
    page.locator("#kw").fill("软件测试")
    page.locator("#su").click()
    page.wait_for_timeout(3000)