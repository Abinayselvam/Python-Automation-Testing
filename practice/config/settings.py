import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://restful-booker.herokuapp.com"
)

UI_BASE_URL = os.getenv(
    "UI_BASE_URL",
    "https://the-internet.herokuapp.com"
)

HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"