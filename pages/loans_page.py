from pages.base_page import BasePage


class LoansPage(BasePage):

    BORROW = "#borrow"
    PERIOD = "#period"
    RESULT = "#result"
    FILE_UPLOAD = "input[type='file']"
    APPLY = "#apply"
    MESSAGE = "#message"

    def enter_borrow_amount(self, value):
        self.fill(self.BORROW, value)

    def select_period(self, value):
        self.page.locator(self.PERIOD).select_option(label=value)

    def upload_file(self, file_path):
        self.page.locator(self.FILE_UPLOAD).set_input_files(file_path)

    def click_apply(self):
        self.click(self.APPLY)

    def get_result_text(self):
        return self.page.locator(self.RESULT).inner_text()

    def get_message(self):
        return self.page.locator(self.MESSAGE).inner_text()

    def is_borrow_invalid(self):
        return self.page.locator(self.BORROW).evaluate("el => !el.checkValidity()")