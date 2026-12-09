import pytest
import json
from pathlib import Path

from API_Automation.framework.booking_client import BookingClient
from config.settings import UI_BASE_URL,API_BASE_URL

# ============================
# API FIXTURES
# ============================

@pytest.fixture(scope="session")
def api_context(playwright):
    context = playwright.request.new_context(
        base_url=API_BASE_URL,
        extra_http_headers={
            "Content-Type": "application/json"
        },
        timeout=30000
    )

    yield context

    context.dispose()


# ============================
# UI FIXTURES
# ============================

@pytest.fixture(scope="session")
def ui_base_url():
    if not UI_BASE_URL:
        pytest.fail("UI_BASE_URL is not configured")

    return UI_BASE_URL.rstrip("/")


@pytest.fixture(scope="function")
def ui_context(playwright):
    context = playwright.request.new_context(
        base_url=UI_BASE_URL,
        timeout=30000
    )

    yield context

    context.dispose()

@pytest.fixture
def client(api_context):
    return BookingClient(api_context)


@pytest.fixture
def auth_token(client):
    response = client.create_token("admin", "password123")

    assert response.status == 200

    token = response.json().get("token")
    assert token

    return token


@pytest.fixture
def created_booking(client, booking_payload, auth_token):
    response = client.create_booking(booking_payload)

    assert response.status == 200

    booking_id = response.json()["bookingid"]

    yield booking_id

    existing = client.get_booking(booking_id)

    if existing.status == 200:
        client.delete_booking(booking_id, auth_token)


@pytest.fixture
def booking_payload():
    payload_path = Path(__file__).parent / "test_data" / "booking.json"

    with open(payload_path, "r", encoding="utf-8") as file:
        return json.load(file)