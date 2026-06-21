"""
UI Test Suite — Login & Form Validation
Target: https://the-internet.herokuapp.com (standard QA demo site)

Covers:
  - Successful login (happy path)
  - Failed login with wrong password
  - Failed login with wrong username
  - Empty field validation
  - Navigation and page title
  - Logout flow
"""
import pytest
from playwright.sync_api import expect

BASE = "https://the-internet.herokuapp.com"


@pytest.mark.ui
@pytest.mark.smoke
def test_login_page_title(page):
    """Page title should identify the application."""
    page.goto(f"{BASE}/login")
    expect(page).to_have_title("The Internet")


@pytest.mark.ui
@pytest.mark.smoke
def test_login_form_elements_present(page):
    """Login page must have username, password inputs and a submit button."""
    page.goto(f"{BASE}/login")
    expect(page.locator("#username")).to_be_visible()
    expect(page.locator("#password")).to_be_visible()
    expect(page.locator("button[type='submit']")).to_be_visible()


@pytest.mark.ui
@pytest.mark.smoke
def test_successful_login(page):
    """Valid credentials redirect to /secure and show success flash."""
    page.goto(f"{BASE}/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    expect(page).to_have_url(f"{BASE}/secure")
    expect(page.locator(".flash.success")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_invalid_password_shows_error(page):
    """Wrong password should show an error flash — not redirect to /secure."""
    page.goto(f"{BASE}/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "wrongpassword")
    page.click("button[type='submit']")
    expect(page).to_have_url(f"{BASE}/login")
    expect(page.locator(".flash.error")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_invalid_username_shows_error(page):
    """Wrong username should show an error flash."""
    page.goto(f"{BASE}/login")
    page.fill("#username", "invaliduser")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    expect(page.locator(".flash.error")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_empty_credentials_show_error(page):
    """Submitting empty form should show a validation error."""
    page.goto(f"{BASE}/login")
    page.click("button[type='submit']")
    expect(page.locator(".flash.error")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_empty_password_only_shows_error(page):
    """Username filled but empty password should still fail."""
    page.goto(f"{BASE}/login")
    page.fill("#username", "tomsmith")
    page.click("button[type='submit']")
    expect(page.locator(".flash.error")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_logout_redirects_to_login(page):
    """After logging in, clicking logout should return to /login."""
    page.goto(f"{BASE}/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    page.click("a[href='/logout']")
    expect(page).to_have_url(f"{BASE}/login")
    expect(page.locator(".flash.success")).to_be_visible()


@pytest.mark.ui
def test_secure_page_requires_auth(page):
    """Navigating directly to /secure without login should redirect away."""
    page.goto(f"{BASE}/secure")
    # Should either redirect to login or show an access-denied message
    assert "/secure" not in page.url or page.locator(".flash.error").is_visible(), \
        "Unauthenticated access to /secure should be blocked"


@pytest.mark.ui
@pytest.mark.smoke
def test_page_loads_within_3_seconds(page):
    """Login page should be interactive within 3 seconds."""
    import time
    start = time.time()
    page.goto(f"{BASE}/login", wait_until="domcontentloaded")
    elapsed = time.time() - start
    assert elapsed < 3.0, f"Page load took {elapsed:.2f}s — exceeds 3s threshold"
