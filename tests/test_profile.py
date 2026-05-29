import pytest
import allure
from data.urls import ORDER_HISTORY, LOGIN_URL

@allure.feature("Личный кабинет")
class TestProfile:
    @allure.title("Переход в личный кабинет")
    def test_login_to_profile(self, header_page, login_page, profile_page):
        login_page.click_login_button()
        login_page.enter_email()
        login_page.enter_password()
        login_page.submit_login()
        profile_page.click_personal_account()

        assert profile_page.is_logged_in()

    @allure.title("Переход в историю заказов")
    def test_order_history(self, header_page, login_page, profile_page):
        login_page.click_login_button()
        login_page.sign_in()
        profile_page.click_personal_account()
        profile_page.click_order_history()

        assert ORDER_HISTORY in profile_page.get_current_url()

    @allure.title("Успешный выход из аккаунта")
    def test_logout(self, login_page, header_page, profile_page):
        login_page.click_login_button()
        login_page.sign_in()
        profile_page.click_personal_account()
        profile_page.logout()

        profile_page.click_personal_account()
        assert LOGIN_URL in login_page.get_current_url()