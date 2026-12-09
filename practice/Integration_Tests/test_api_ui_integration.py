
import allure
import pytest

from playwright.sync_api import expect


@pytest.mark.integration
@allure.feature("Integration Testing")
@allure.story("API and UI Availability")
@allure.title("Verify API and UI are available")
@allure.severity(allure.severity_level.CRITICAL)
def test_api_and_ui_availability(
    api_context,
    page,
    ui_base_url
):
    # Step 1: Verify API availability
    with allure.step("Check Restful Booker API availability"):
        api_response = api_context.get("/booking")

        assert api_response.status == 200, (
            f"API returned unexpected status: {api_response.status}"
        )

        bookings = api_response.json()

        assert isinstance(bookings, list), (
            "Expected API response to be a list of bookings"
        )

        # Validate booking IDs when records are available
        for booking in bookings:
            assert "bookingid" in booking
            assert isinstance(booking["bookingid"], int)

    # Step 2: Verify UI availability
    with allure.step("Check demo website availability"):
        page.goto(ui_base_url)

        expect(page).to_have_title("The Internet")
