import pytest
import allure

@pytest.mark.parametrize("amount,expected_valid", [
    ("5000", True),
    (" ", False),
    ("abc", True),
])
@allure.feature("Savings Page")
@allure.story("Deposit Validation")
@allure.severity(allure.severity_level.CRITICAL)
def test_deposit_validation(savings_page, amount, expected_valid):
    with allure.step(f"Enter deposit amount: {amount}"):
     savings_page.enter_deposit(amount)
    is_invalid = savings_page.page.locator(
        "[data-testid='deposit']"
    ).evaluate("el => !el.checkValidity()")
    with allure.step("Validate deposit field"):
     assert not is_invalid if expected_valid else is_invalid


@allure.feature("Savings Page")
@allure.story("Dropdown Selection")
def test_select_period(savings_page):
    with allure.step("Select period 1 Year"):
     savings_page.select_period("1 Year")
    selected = savings_page.page.locator("[data-testid='period']").input_value()
    assert selected == "1 Year"


@allure.feature("Savings Page")
@allure.story("Result Calculation")
@allure.severity(allure.severity_level.CRITICAL)
def test_result_calculation(savings_page):
    with allure.step("Enter deposit and select period"):
     savings_page.enter_deposit("10000")
     savings_page.select_period("1 Year")
    savings_page.page.wait_for_timeout(1000)
    result = savings_page.get_result_text()

    allure.attach(result, name="Calculation Result",
                  attachment_type=allure.attachment_type.TEXT)


    assert result != ""


@allure.feature("Savings Page")
@allure.story("Interest Rate Table")
def test_interest_rates_table(savings_page):
    us_rates = savings_page.page.locator("#rates tbody tr").nth(0)
    comp_rates = savings_page.page.locator("#rates tbody tr").nth(1)
    with allure.step("Validate US rates"):
     assert "4%" in us_rates.inner_text()
     assert "5%" in us_rates.inner_text()
     assert "6%" in us_rates.inner_text()
    with allure.step("Validate competition rates"):
      assert "2%" in comp_rates.inner_text()
      assert "3%" in comp_rates.inner_text()
      assert "4%" in comp_rates.inner_text()


@allure.feature("Savings Page")
@allure.story("Download PDF")
def test_download_pdf_new_tab(savings_page):
    parent = savings_page.page

    with allure.step("Click download and open PDF"):
        with parent.context.expect_page() as new_page_info:
            savings_page.click_download()

    pdf_page = new_page_info.value
    pdf_page.wait_for_load_state()
    assert "pdf" in pdf_page.url.lower()

    with allure.step("Close PDF and return"):
        try:
            pdf_page.close()
        except:
            pass

    parent.bring_to_front()
    assert "savings" in parent.url


@pytest.mark.parametrize("amount", [
    "",        # invalid
    "1",       # min
    "999999",  # large value
])
@allure.feature("Savings Page")
@allure.story("Deposit Boundary Testing")
def test_deposit_boundary(savings_page, amount):
    savings_page.enter_deposit(amount)
    value = savings_page.page.locator("[data-testid='deposit']").input_value()
    assert value == amount

@pytest.mark.parametrize("amount", [
    "<script>alert(1)</script>",
    "' OR 1=1 --",
    "@@@@@",
])
@allure.feature("Savings Page")
@allure.story("Deposit Negative Testing")
def test_deposit_negative(savings_page, amount):
    savings_page.enter_deposit(amount)
    assert savings_page.page.locator("[data-testid='deposit']").is_visible()


@allure.feature("Navigation")
@allure.story("Navigate to Savings")
def test_navigation_to_savings(register_page):
    register_page.click_nav("Savings")
    assert "savings" in register_page.page.url


@allure.feature("Savings Page")
@allure.story("End-to-End Flow")
@allure.severity(allure.severity_level.BLOCKER)
def test_savings_end_to_end(savings_page):
    with allure.step("Enter deposit and select period"):
        savings_page.enter_deposit("10000")
        savings_page.select_period("2 Years")

    savings_page.page.wait_for_function(
        "document.querySelector('[data-testid=\"result\"]').innerText.length > 0"
    )
    result = savings_page.get_result_text()

    allure.attach(result, name="Final Result",
                  attachment_type=allure.attachment_type.TEXT)

    assert result != ""
    parent = savings_page.page

    with allure.step("Download PDF"):
        with parent.context.expect_page() as new_page_info:
            savings_page.click_download()

    pdf_page = new_page_info.value
    pdf_page.wait_for_load_state()

    assert "pdf" in pdf_page.url.lower()

    with allure.step("Return to savings page"):
        try:
            pdf_page.close()
        except:
            pass

        parent.bring_to_front()

