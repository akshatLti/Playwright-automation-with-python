import pytest
import allure

@pytest.mark.parametrize("amount,expected_valid", [
    ("5000", True),
    (" ", False),
    ("abc", True),
])

@allure.feature("Loans Page")
@allure.story("Borrow Input Validation")
@allure.severity(allure.severity_level.CRITICAL)
def test_borrow_validation(loans_page, amount, expected_valid):
    with allure.step(f"Enter borrow amount: {amount}"):
        loans_page.enter_borrow_amount(amount)
    is_invalid = loans_page.is_borrow_invalid()
    with allure.step("Validate borrow field"):
        assert not is_invalid if expected_valid else is_invalid

@allure.feature("Loans Page")
@allure.story("Loan Period Selection")
def test_select_loan_period(loans_page):
    with allure.step("Select loan period: 1 year"):
        loans_page.select_period("1 year")
    selected = loans_page.page.locator("#period").input_value()
    assert selected == "1 year"



@allure.feature("Loans Page")
@allure.story("Loan Calculation")
@allure.severity(allure.severity_level.CRITICAL)
def test_loan_calculation(loans_page):
    with allure.step("Enter amount and select period"):
        loans_page.enter_borrow_amount("10000")
        loans_page.select_period("1 year")
    loans_page.page.wait_for_timeout(1000)
    result = loans_page.get_result_text()
    allure.attach(result, name="Loan Result",
                  attachment_type=allure.attachment_type.TEXT)
    assert result != ""

@allure.feature("Loans Page")
@allure.story("File Upload")
def test_file_upload(loans_page):
    file_path = "testdata/Screenshot (1) .png"
    with allure.step("Upload file"):
        loans_page.upload_file(file_path)
    loans_page.upload_file(file_path)
    uploaded = loans_page.page.locator("input[type='file']").input_value()
    allure.attach(uploaded, name="Uploaded File",
                  attachment_type=allure.attachment_type.TEXT)
    assert "Screenshot (1)" in uploaded

@allure.feature("Loans Page")
@allure.story("File Upload")
def test_file_upload(loans_page):
    file_path = "testdata/mock-data.xlsx"
    with allure.step("Upload file"):
        loans_page.upload_file(file_path)
    loans_page.upload_file(file_path)
    uploaded = loans_page.page.locator("input[type='file']").input_value()
    allure.attach(uploaded, name="Uploaded File",
                  attachment_type=allure.attachment_type.TEXT)
    assert "mock-data" in uploaded

@allure.feature("Loans Page")
@allure.story("Apply Loan")
@allure.severity(allure.severity_level.BLOCKER)
def test_apply_loan(loans_page):
    with allure.step("Enter loan details"):
        loans_page.enter_borrow_amount("10000")
        loans_page.select_period("1 year")
    with allure.step("Click Apply"):
        loans_page.click_apply()
    loans_page.page.wait_for_timeout(1000)
    message = loans_page.get_message()
    allure.attach(message, name="Loan Message",
                  attachment_type=allure.attachment_type.TEXT)
    assert message != ""


@pytest.mark.parametrize("amount", [
    " ",
    "1",
    "999999",
])
@allure.feature("Loans Page")
@allure.story("Boundary Testing")
def test_borrow_boundary(loans_page, amount):
    loans_page.enter_borrow_amount(amount)
    value = loans_page.page.locator("#borrow").input_value()
    assert value == amount


@pytest.mark.parametrize("amount", [
    "<script>alert(1)</script>",
    "' OR 1=1 --",
    "@@@@@",
])
@allure.feature("Loans Page")
@allure.story("Negative Testing")
def test_borrow_negative(loans_page, amount):
    loans_page.enter_borrow_amount(amount)
    assert loans_page.page.locator("#borrow").is_visible()

@allure.feature("Loans Page")
@allure.story("End-to-End Loan Flow")
@allure.severity(allure.severity_level.BLOCKER)
def test_loan_end_to_end(loans_page):
    with allure.step("Enter borrow amount"):
        loans_page.enter_borrow_amount("15000")
    with allure.step("Select loan period"):
        loans_page.select_period("1 year")
    with allure.step("Upload file"):
        loans_page.upload_file(
            "testdata/mock-data.xlsx"
        )
    with allure.step("Click Apply"):
        loans_page.click_apply()
    loans_page.page.wait_for_function(
        "document.querySelector('#message').innerText.length > 0"
    )
    message = loans_page.get_message()
    allure.attach(message, name="Loan Completion Message",
                  attachment_type=allure.attachment_type.TEXT)
    assert message != ""

