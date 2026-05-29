import allure
from pages.base_page import BasePage
from locators.constructor_page_locators import ConstructorPageLocators

class ConstructorPage(BasePage):
    @allure.step("Проверяем отображание конструктора")
    def is_constructor_title_shown(self):
        return self.is_element_visible(ConstructorPageLocators.ASSEMBLE_BURGER_TITLE)

    @allure.step("Кликаем по ингредиенту")
    def click_to_ingredient(self):
        self.click_to_element(ConstructorPageLocators.CRATER_BUN)

    @allure.step("Проверяем отображение деталей ингреедиента")
    def is_ingredient_details_shown(self):
        return self.is_element_visible(ConstructorPageLocators.INGREDIENT_DETAILS)

    @allure.step("Проверяем закрытие окна ингредиентов")
    def is_ingredient_modal_closed(self):
        return self.is_element_visible(ConstructorPageLocators.INGREDIENT_CONTENT_BOX)
    
    @allure.step("Добавляем ингредиент в заказ")
    def add_ingredient(self):
        source = self.find_element_with_wait(ConstructorPageLocators.CRATER_BUN)
        target = self.find_element_with_wait(ConstructorPageLocators.CONSTRUCTOR_POS_TOP)

        browser = self.driver.capabilities["browserName"]
        if browser == "firefox":
            self.js_drag_and_drop(source, target)
        else:
            self.drag_and_drop(source, target)

    def get_counter(self):
        return int(self.get_text_from_element(ConstructorPageLocators.CRATER_BUN_COUNTER))
    
    @allure.step("Оформляем заказ")
    def click_make_order(self):
        self.click_to_element(ConstructorPageLocators.MAKE_ORDER)

    @allure.step("Проверяем старт заказа")
    def is_order_started_text_visible(self):
        return self.is_element_visible(ConstructorPageLocators.ORDER_STARTED)
    
    @allure.step("Закрытие окна ингредиента")
    def close_order_modal(self):
        if self.driver.capabilities['browserName'] == 'firefox':
            self.action_click_to_element(ConstructorPageLocators.CLOSE_BUTTON)
        else:
            self.click_to_element(ConstructorPageLocators.CLOSE_BUTTON)

    @allure.step("Получаем номер заказа")
    def get_order_number(self):
        self.wait_until(
            lambda d: self.get_text_from_element(
                ConstructorPageLocators.ORDER_NUMBER) != "9999")

        return self.get_text_from_element(
            ConstructorPageLocators.ORDER_NUMBER)