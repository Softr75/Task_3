import allure
from pages.base_page import BasePage
from locators.header_locators import HeaderLocators

class HeaderPage(BasePage):
    @allure.step("Идем в Личный кабинет")
    def click_account(self):
        self.click_to_element(HeaderLocators.ACCOUNT)

    @allure.step("Жмем на конструктор")
    def click_constructor(self):
        self.click_to_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Жмем на ленту заказа")
    def click_order_feed(self):
        self.click_to_element(HeaderLocators.ORDER_FEED_BUTTON)