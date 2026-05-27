import pytest
import allure

@allure.feature("Личный кабинет")
class TestProfile:
    @allure.title("Переход в личный кабинет")
    def test_login_to_profile(self, header_page, login_page, profile_page):
        login_page.click_login_button()
        login_page.enter_email()
        login_page.enter_password()
        login_page.submit_login()
        header_page.click_account()

        assert profile_page.is_logged_in()

    @allure.title("Переход в историю заказов")
    def test_order_history(self, driver, header_page, login_page, profile_page):
        login_page.click_login_button()
        login_page.sign_in()
        header_page.click_account()
        profile_page.click_order_history()
        print("\nURL:", driver.current_url)
        assert "order-history" in driver.current_url

    @allure.title("Успешный выход из аккаунта")
    def test_logout(self, driver, login_page, header_page, profile_page):
        login_page.click_login_button()
        login_page.sign_in()
        header_page.click_account()
        profile_page.logout()

        header_page.click_account()
        assert "login" in driver.current_url