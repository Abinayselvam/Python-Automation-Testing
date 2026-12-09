
import allure
from playwright.sync_api import expect


@allure.feature("Form Elements")
@allure.story("Checkbox Selection")
@allure.title("Verify user can select and deselect checkboxes")
@allure.severity(allure.severity_level.NORMAL)
def test_checkbox(page, ui_base_url):

    page.goto(f"{ui_base_url}/checkboxes")

    checkboxes = page.locator(
        'input[type="checkbox"]'
    )

    checkboxes.nth(0).check()
    checkboxes.nth(1).uncheck()

    expect(checkboxes.nth(0)).to_be_checked()
    expect(checkboxes.nth(1)).not_to_be_checked()


@allure.feature("Dropdown")
@allure.story("Select Dropdown Option")
@allure.title("Verify user can select an option from dropdown")
@allure.severity(allure.severity_level.NORMAL)
def test_dropdown(page, ui_base_url):

    page.goto(f"{ui_base_url}/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("2")

    expect(dropdown).to_have_value("2")


@allure.feature("Dynamic Elements")
@allure.story("Add and Remove Element")
@allure.title("Verify user can add and remove a dynamic element")
@allure.severity(allure.severity_level.NORMAL)
def test_add_remove_element(page, ui_base_url):

    page.goto(f"{ui_base_url}/add_remove_elements/")

    page.get_by_role(
        "button",
        name="Add Element"
    ).click()

    delete_button = page.get_by_role(
        "button",
        name="Delete"
    )

    expect(delete_button).to_have_count(1)

    delete_button.click()

    expect(delete_button).to_have_count(0)
