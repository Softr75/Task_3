import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.header_page import HeaderPage
from pages.profile_page import ProfilePage
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage

@pytest.fixture(params=["Chrome", "Firefox"])
def driver(request):
    if request.param == "Chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    driver.get("https://qa-stellarburgers.education-services.ru")
    yield driver

    driver.quit()

@pytest.fixture
def forgot_password_page(driver):
    return ForgotPasswordPage(driver)

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def header_page(driver):
    return HeaderPage(driver)

@pytest.fixture
def profile_page(driver):
    return ProfilePage(driver)

@pytest.fixture
def constructor_page(driver):
    return ConstructorPage(driver)

@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)

@pytest.fixture(autouse=True)
def logout_after_test(driver):
    yield
    try:
        ProfilePage(driver).logout()
    except:
        pass