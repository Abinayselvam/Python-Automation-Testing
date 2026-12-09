
import re
import allure

from playwright.sync_api import expect
from UI_Automation.pages.login_page import LoginPage


@allure.feature("Login")
@allure.story("Valid Login")
@allure.title("Verify user can log in with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_valid_login(page, ui_base_url):
    login = LoginPage(page, ui_base_url)

    login.open_login()
    login.login("tomsmith", "SuperSecretPassword!")

    # Verify successful navigation
    expect(page).to_have_url(re.compile(r".*/secure$"))

    # Verify successful login message
    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )


@allure.feature("Login")
@allure.story("Invalid Login")
@allure.title("Verify login is rejected with invalid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_invalid_login(page, ui_base_url):
    login = LoginPage(page, ui_base_url)

    login.open_login()
    login.login("wronguser", "wrongpassword")

    expect(page.locator("#flash")).to_contain_text(
        "Your username is invalid!"
    )


@allure.feature("Logout")
@allure.story("Successful Logout")
@allure.title("Verify user can log out successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_logout(page, ui_base_url):
    login = LoginPage(page, ui_base_url)

    login.open_login()
    login.login("tomsmith", "SuperSecretPassword!")
    login.logout()

    expect(page.locator("#flash")).to_contain_text(
        "You logged out of the secure area!"
    )
