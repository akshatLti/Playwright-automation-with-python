import pytest
import allure
from playwright.sync_api import expect


@allure.feature("Register Page")
@allure.story("Empty Form Validation")
def test_empty_form_validation(register_page):
    with allure.step("Click register without entering data"):
     register_page.click_register()
    with allure.step("Verify first name is invalid"):
     assert register_page.page.locator("#firstName:invalid").is_visible()

@pytest.mark.parametrize("first_name,expected_valid", [
    ("Akshat", True),
    ("John", True),
    ("Amit Kumar", True),
    ("", False),
    ("123", True),
    ("@@@", True),
    ("Akshat123", True ),
])

@allure.feature("Register Page")
@allure.story("First Name Validation - Equivalence")
@allure.severity(allure.severity_level.NORMAL)
def test_firstname_equivalence(register_page, first_name, expected_valid):
    with allure.step(f"Enter first name: {first_name}"):
        register_page.enter_first_name(first_name)

    with allure.step("Validate field"):
        is_invalid = register_page.page.locator("#firstName") \
            .evaluate("el => !el.checkValidity()")

    assert not is_invalid if expected_valid else is_invalid


@pytest.mark.parametrize("first_name", [
    "   ",                    # spaces
    "123",                    # numbers
    "@@##!!",                 # special chars
    "<script>alert(1)</script>",  # XSS
])

@allure.feature("Register Page")
@allure.story("First Name Negative Testing")
def test_firstname_negative(register_page, first_name):
    with allure.step(f"Enter invalid first name: {first_name}"):
     register_page.enter_first_name(first_name)
    is_invalid = register_page.page.locator("#firstName") \
        .evaluate("el => !el.checkValidity()")
    if first_name.strip() == "":
        assert is_invalid
    else:
        assert not is_invalid

@pytest.mark.parametrize("last_name", [
    "   ",
    "12345",
    "@@@@",
])

@allure.feature("Register Page")
@allure.story("Last Name Negative Testing")
def test_lastname_negative(register_page, last_name):
    register_page.enter_last_name(last_name)
    is_invalid = register_page.page.locator("#lastName") \
        .evaluate("el => !el.checkValidity()")

    if last_name.strip() == "":
        assert is_invalid
    else:
        assert not is_invalid

@pytest.mark.parametrize("email,expected_valid", [
    ("plainaddress", False),
    ("@gmail.com", False),
    ("test@", False),
    ("test@gmail", False),
    ("test@gmail.com", True),
])

@allure.feature("Register Page")
@allure.story("Email Validation")
@allure.severity(allure.severity_level.CRITICAL)
def test_email_negative(register_page, email, expected_valid):
    register_page.enter_email(email)
    is_invalid = register_page.page.locator("#email") \
        .evaluate("el => !el.checkValidity()")

    assert not is_invalid if expected_valid else is_invalid

@allure.feature("Register Page")
@allure.story("Invalid Form Submission")
@allure.feature("Register Page")
def test_invalid_form_submission(register_page):
    register_page.enter_first_name("")
    register_page.enter_last_name("")
    register_page.enter_email("invalid")
    register_page.click_register()

    assert register_page.page.locator("#firstName").evaluate("el => !el.checkValidity()")
    assert register_page.page.locator("#lastName").evaluate("el => !el.checkValidity()")
    assert register_page.page.locator("#email").evaluate("el => !el.checkValidity()")

@allure.feature("Register Page")
@allure.story("Long Input Handling")
def test_long_input(register_page):
    long_name = "A" * 1000
    register_page.enter_first_name(long_name)
    value = register_page.page.locator("#firstName").input_value()
    assert value == long_name


@allure.feature("Register Page")
@allure.story("Textarea Interaction")
def test_fill_textarea(register_page):
    register_page.enable_checkbox()
    textarea = register_page.page.locator("#textarea")
    textarea.fill("Arrigato")
    expect(textarea).to_have_value("Arrigato")


@allure.feature("Register Page")
@allure.story("Textarea Enable Check")
def test_textarea_enabled_on_checkbox(register_page):
    register_page.enable_checkbox()
    register_page.page.wait_for_function("!document.querySelector('#textarea').disabled")
    assert not register_page.page.locator("#textarea").is_disabled()


@allure.feature("Register Page")
@allure.story("Clear Functionality")
def test_clear_button(register_page):
        register_page.enter_first_name("Akshat")
        register_page.enter_dob("1995-12-10")
        register_page.click_clear()

        assert register_page.page.locator("#firstName").input_value() == " "


@allure.feature("Register Page")
@allure.story("User Registration Flow")
@allure.severity(allure.severity_level.CRITICAL)
def test_register_user(register_page):
    register_page.enter_first_name("Akshat")
    register_page.enter_last_name("Verma")
    register_page.enter_email("akshat@test.com")
    register_page.enter_dob("1995-12-10")
    register_page.enable_checkbox()
    register_page.click_save()


@allure.feature("Navigation")
@allure.story("Navigate to Savings")
def test_navigation_to_savings(register_page):
    register_page.click_nav("Savings")
    assert "savings" in register_page.page.url


@allure.feature("Navigation")
@allure.story("Navigate to Loans")
def test_navigation_to_loans(register_page):
    register_page.click_nav("Loans")
    assert "loans" in register_page.page.url