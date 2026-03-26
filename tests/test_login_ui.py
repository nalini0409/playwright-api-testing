import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

BASE_URL = "https://www.saucedemo.com"


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.navigate(BASE_URL)
    return lp


def test_valid_login_redirects_to_inventory(login_page: LoginPage, page: Page):
    """Valid credentials should redirect to the inventory page."""
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(f"{BASE_URL}/inventory.html")


def test_invalid_login_shows_error(login_page: LoginPage):
    """Invalid credentials should display an error message."""
    login_page.login("invalid_user", "wrong_password")
    error = login_page.get_error_message()
    assert "Username and password do not match" in error


def test_locked_out_user_shows_error(login_page: LoginPage):
    """Locked out user should see a locked out error."""
    login_page.login("locked_out_user", "secret_sauce")
    error = login_page.get_error_message()
    assert "locked out" in error


def test_login_page_is_displayed(login_page: LoginPage):
    """Login page should be visible on load."""
    assert login_page.is_visible()
