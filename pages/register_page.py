
from pages.base_page import BasePage

class RegisterPage(BasePage):

    # Locators
    FIRST_NAME = "#firstName"
    LAST_NAME = "#lastName"
    EMAIL = "#email"
    DOB = "#dob"
    CHECKBOX = "#heard-about"
    TEXTAREA = "#textarea"
    REGISTER_BTN = "#register"
    CLEAR_BTN = "#clear"
    SAVE_BTN = "#save"

    def enter_first_name(self, fname):
        self.fill(self.FIRST_NAME, fname)

    def enter_last_name(self, lname):
        self.fill(self.LAST_NAME, lname)

    def enter_email(self, email):
        self.fill(self.EMAIL, email)

    def enter_dob(self, dob):
        self.fill(self.DOB, dob)

    def enable_checkbox(self):
        self.page.locator(self.CHECKBOX).click()

    def click_register(self):
        self.click(self.REGISTER_BTN)

    def click_clear(self):
        self.click(self.CLEAR_BTN)

    def click_save(self):
        self.click(self.SAVE_BTN)
