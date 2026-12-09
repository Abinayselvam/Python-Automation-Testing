
import pytest
import allure


# ==========================================
# BOOKING API - NEGATIVE TESTS
# ==========================================


@allure.feature("Booking API Negative Testing")
@allure.story("Invalid Booking ID")
@allure.title("Verify API returns 404 for a non-existing booking ID")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
@pytest.mark.negative
def test_invalid_booking_id(client):
    response = client.get_booking(999999999)

    assert response.status == 404


@allure.feature("Booking API Negative Testing")
@allure.story("Invalid Authentication")
@allure.title("Verify API rejects invalid login credentials")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
@pytest.mark.negative
def test_invalid_authentication(client):
    response = client.create_token(
        "wronguser",
        "wrongpassword"
    )

    assert response.status == 200
    assert "token" not in response.json()


@allure.feature("Booking API Negative Testing")
@allure.story("Update Without Authentication")
@allure.title("Verify API blocks booking update without authentication")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
@pytest.mark.negative
def test_put_without_authentication(
    client,
    created_booking,
    booking_payload
):
    response = client.put(
        f"/booking/{created_booking}",
        data=booking_payload
    )

    assert response.status == 403


@allure.feature("Booking API Negative Testing")
@allure.story("Delete Without Authentication")
@allure.title("Verify API blocks booking deletion without authentication")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
@pytest.mark.negative
def test_delete_without_authentication(
    client,
    created_booking
):
    response = client.delete(
        f"/booking/{created_booking}"
    )

    assert response.status == 403
