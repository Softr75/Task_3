import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators

class ProfilePage(BasePage):
    @allure.step("Идем в Личный кабинет")
    def click_personal_account(self):
        if self.driver.capabilities['browserName'] == 'firefox':
            self.action_click_to_element(ProfilePageLocators.ACCOUNT)
        else:
            self.click_to_element(ProfilePageLocators.ACCOUNT) 

    @allure.step("Кликаем по Истории заказов")
    def click_order_history(self):
        self.click_to_element(ProfilePageLocators.ORDER_HISTORY_BUTTON)

    @allure.step("Выходим из аккаунта")
    def logout(self):
        self.click_to_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверяем вход в аккаунт")
    def is_logged_in(self, ):
        return self.is_element_visible(ProfilePageLocators.PROFILE)
    
    @allure.step("Получаем последний заказ пользователя")
    def get_latest_order_text(self):
        orders = self.get_elements_text(ProfilePageLocators.ORDERS_LIST)
        all_lines = orders[0].split('\n')
        for line in reversed(all_lines):
            if line.startswith('#'):
                return line