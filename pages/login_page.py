import allure
from data.data import email, password
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators

class LoginPage(BasePage):
    @allure.step("Жмем кнопку 'Войти'")
    def click_login_button(self):
        self.click_to_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Вводим почту")
    def enter_email(self):
        self.click_to_element(LoginPageLocators.EMAIL)
        self.add_text_to_element(LoginPageLocators.EMAIL, email)

    @allure.step("Вводим пароль")
    def enter_password(self):
        self.click_to_element(LoginPageLocators.PASSWORD)
        self.add_text_to_element(LoginPageLocators.PASSWORD, password)

    @allure.step("Подтверждаем вход")
    def submit_login(self):
        self.click_to_element(LoginPageLocators.LOGIN)

    @allure.step("Логинимся")
    def sign_in(self):
        self.enter_email()
        self.enter_password()
        self.submit_login()