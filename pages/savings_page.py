from pages.base_page import BasePage


class SavingsPage(BasePage):

    DEPOSIT = "[data-testid='deposit']"
    PERIOD = "[data-testid='period']"
    RESULT = "[data-testid='result']"
    DOWNLOAD = "[data-testid='download']"

    def enter_deposit(self, value):
        self.fill(self.DEPOSIT, value)

    def select_period(self, value):
        self.page.locator(self.PERIOD).select_option(value)

    def get_result_text(self):
        return self.page.locator(self.RESULT).inner_text()

    def click_download(self):
        self.click(self.DOWNLOAD)