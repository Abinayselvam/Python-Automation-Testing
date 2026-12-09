import pytest
import allure


# ==========================================
# BOOKING MANAGEMENT - API TESTS
# ==========================================


@allure.feature("Booking Management")
@allure.story("Retrieve All Bookings")
@allure.title("Verify user can retrieve all bookings")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_get_all_bookings(client):
    response = client.get("/booking")
   

    assert response.status == 200
    assert isinstance(response.json(), list)


@allure.feature("Booking Management")
@allure.story("Create Booking")
@allure.title("Verify user can create a new booking")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_create_booking(client, booking_payload, auth_token):
    response = client.create_booking(booking_payload)

    assert response.status == 200

    result = response.json()

    assert result["bookingid"] > 0
    assert result["booking"]["firstname"] == "John"

    client.delete_booking(result["bookingid"], auth_token)


@allure.feature("Booking Management")
@allure.story("Retrieve Booking")
@allure.title("Verify user can retrieve booking by ID")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_get_booking_by_id(client, created_booking):
    response = client.get_booking(created_booking)

    assert response.status == 200
    assert response.json()["firstname"] == "John"


@allure.feature("Booking Management")
@allure.story("Update Booking")
@allure.title("Verify user can update complete booking details")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_put_booking(client, created_booking, booking_payload, auth_token):
    payload = {
        **booking_payload,
        "firstname": "David"
    }

    response = client.update_booking(
        created_booking,
        payload,
        auth_token
    )

    assert response.status == 200
    assert response.json()["firstname"] == "David"


@allure.feature("Booking Management")
@allure.story("Partial Update Booking")
@allure.title("Verify user can partially update booking details")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_patch_booking(client, created_booking, auth_token):
    response = client.partial_update(
        created_booking,
        {"firstname": "Michael"},
        auth_token
    )

    assert response.status == 200
    assert response.json()["firstname"] == "Michael"


@allure.feature("Booking Management")
@allure.story("Delete Booking")
@allure.title("Verify user can delete an existing booking")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_delete_booking(client, created_booking, auth_token):
    response = client.delete_booking(
        created_booking,
        auth_token
    )

    assert response.status == 201

    verify = client.get_booking(created_booking)

    assert verify.status == 404
