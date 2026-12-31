import pytest

from pages.login_page import LoginPage


def test_valid_login(login_as):
    assert "inventory" in login_as("standard_user").current_url


@pytest.mark.parametrize("username, password, message", [
    ("standard_user", "wrong", "do not match"),
    ("locked_out_user", "secret_sauce", "locked out"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_invalid_login(driver, username, password, message):
    page = LoginPage(driver).open()
    page.login(username, password)
    assert message in page.error_text()
