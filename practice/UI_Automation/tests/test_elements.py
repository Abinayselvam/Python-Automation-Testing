
import allure
from playwright.sync_api import expect


@allure.feature("JavaScript Dialogs")
@allure.story("Accept JavaScript Alert")
@allure.title("Verify user can accept a JavaScript alert")
@allure.severity(allure.severity_level.NORMAL)
def test_javascript_alert(page, ui_base_url):

    page.goto(f"{ui_base_url}/javascript_alerts")

    page.once(
        "dialog",
        lambda dialog: dialog.accept()
    )

    page.get_by_role(
        "button",
        name="Click for JS Alert"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You successfully clicked an alert"
    )


@allure.feature("JavaScript Dialogs")
@allure.story("Dismiss JavaScript Confirmation")
@allure.title("Verify user can dismiss a JavaScript confirmation")
@allure.severity(allure.severity_level.NORMAL)
def test_javascript_confirm(page, ui_base_url):

    page.goto(f"{ui_base_url}/javascript_alerts")

    page.once(
        "dialog",
        lambda dialog: dialog.dismiss()
    )

    page.get_by_role(
        "button",
        name="Click for JS Confirm"
    ).click()

    expect(page.locator("#result")).to_have_text(
        "You clicked: Cancel"
    )


@allure.feature("Web Tables")
@allure.story("Verify Table Data")
@allure.title("Verify user can identify a record in the web table")
@allure.severity(allure.severity_level.NORMAL)
def test_web_table(page, ui_base_url):

    page.goto(f"{ui_base_url}/tables")

    rows = page.locator("#table1 tbody tr")

    expect(rows).to_have_count(4)

    smith_row = rows.filter(has_text="Smith")

    expect(smith_row).to_have_count(1)

    expect(smith_row).to_contain_text("John")
