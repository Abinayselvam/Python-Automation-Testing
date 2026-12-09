class BasePage:

    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url

    def navigate(self, path):
        self.page.goto(f"{self.base_url}{path}")

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()