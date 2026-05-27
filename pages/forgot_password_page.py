import allure
from data.data import email
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from locators.forgot_password_page_locators import ForgotPasswordPageLocators

class ForgotPasswordPage(BasePage):
    @allure.step("Жмем кнопку 'Восстановить пароль'")
    def click_forgot_password_button(self):
        self.click_to_element(LoginPageLocators.RECOVER_PASSWORD_BUTTON)

    @allure.step("Вводим почту")  
    def enter_email(self):
        self.add_text_to_element(ForgotPasswordPageLocators.EMAIL, email)
    
    @allure.step("Жмем кнопку 'Восстановить'")
    def click_recover(self):
        self.click_to_element(ForgotPasswordPageLocators.RECOVER_BUTTON)

    @allure.step("Жмем кнопку 'показать/скрыть' пароль")
    def click_toggle_button(self):
        self.click_to_element(ForgotPasswordPageLocators.PASSWORD_TOGGLE_BUTTON)

    @allure.step("Проверяем переход в восстановление пароля")
    def is_recover_password_title_visible(self):
        return self.is_element_visible(ForgotPasswordPageLocators.PASSWORD_RECOVER_TITLE)
    
    @allure.step("Проверяем переход в сброс пароля")
    def is_reset_password_page_opened(self):
        return self.is_element_visible(ForgotPasswordPageLocators.RECOVERY_LABEL)