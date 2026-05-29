import pytest
import allure

@allure.feature("Восстановление пароля")
class TestForgotPassword:
    @allure.title("Переход в восстановление пароля")
    def test_go_to_forgot_password(self, forgot_password_page, header_page):
        header_page.click_account()
        forgot_password_page.click_forgot_password_button()

        assert forgot_password_page.is_recover_password_title_visible()

    @allure.title("Переход в сброс пароля")  
    def test_recover_password(self, forgot_password_page, header_page):
        header_page.click_account()
        forgot_password_page.click_forgot_password_button()
        forgot_password_page.enter_email()
        forgot_password_page.click_recover()

        assert forgot_password_page.is_reset_password_page_opened()

    @allure.title("Работа кнопки 'показать/скрыть' пароль")
    def test_toggle_button(self, forgot_password_page, header_page):
        header_page.click_account()
        forgot_password_page.click_forgot_password_button()
        forgot_password_page.enter_email()
        forgot_password_page.click_recover()

        assert forgot_password_page.is_reset_password_page_opened()