import allure
from pages.base_page import BasePage
from locators.header_locators import HeaderLocators

class HeaderPage(BasePage):
    @allure.step("Идем в Личный кабинет")
    def click_account(self):
        if self.driver.capabilities['browserName'] == 'firefox':
            self.action_click_to_element(HeaderLocators.ACCOUNT)
        else:
            self.click_to_element(HeaderLocators.ACCOUNT)

    @allure.step("Жмем на Конструктор")
    def click_constructor(self):
        self.click_to_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Жмем на Ленту заказа")
    def click_order_feed(self):
        if self.driver.capabilities['browserName'] == 'firefox':
            self.action_click_to_element(HeaderLocators.ORDER_FEED_BUTTON)
        else:
            self.click_to_element(HeaderLocators.ORDER_FEED_BUTTON)