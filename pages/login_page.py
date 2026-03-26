class LoginPage:
    """Page Object for the Login page."""

    def __init__(self, page):
        self.page = page
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button   = page.locator("#loginBtn")
        self.error_message  = page.locator(".error-msg")

    def navigate(self, base_url: str):
        self.page.goto(base_url)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_message(self) -> str:
        return self.error_message.inner_text()

    def is_visible(self) -> bool:
        return self.username_input.is_visible()
