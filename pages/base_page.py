
class BasePage:
    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def click(self, locator):
        self.page.locator(locator).wait_for(state="visible")
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)

    def check(self, locator):
        self.page.locator(locator).check()

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def click_nav(self, text):
        self.page.locator(f"a:has-text('{text}')").click()

    def switch_to_parent(self, parent_page):
        parent_page.bring_to_front()
