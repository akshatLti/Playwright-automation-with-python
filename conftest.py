
import pytest
import allure
from datetime import datetime
from playwright.sync_api import sync_playwright
import os

@pytest.fixture(autouse=True)
def attach_test_data():
    import allure
    allure.attach(
        "Test data: Akshat",
        name="Input Data",
        attachment_type=allure.attachment_type.TEXT
    )

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False , slow_mo=10000)
        context = browser.new_context()
        page = context.new_page()
        page.screenshot(path="testdata/failure.png")
        yield page
        context.close()
        browser.close()


@pytest.fixture
def register_page(page):
    from pages.register_page import RegisterPage
    file_path = os.path.abspath("index.html")
    url = f"file:///{file_path.replace('\\', '/')}"
    page.goto(url)
    return RegisterPage(page)


@pytest.fixture
def savings_page(page):
    from pages.savings_page import SavingsPage
    file_path = os.path.abspath("savings.html")
    url = f"file:///{file_path.replace('\\', '/')}"
    page.goto(url)
    return SavingsPage(page)

@pytest.fixture
def loans_page(page):
    from pages.loans_page import LoansPage
    file_path = os.path.abspath("loans.html")
    url = f"file:///{file_path.replace('\\', '/')}"
    page.goto(url)
    return LoansPage(page)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")

        if page:
            screenshot_path = f"testdata/failure_{datetime.now().strftime('%H%M%S')}.png"
            page.screenshot(path=screenshot_path)

            allure.attach.file(

                screenshot_path,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )

