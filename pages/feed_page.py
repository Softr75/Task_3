import pytest
import allure
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators

class FeedPage(BasePage):
    @allure.step("Проверяем переход в ленту заказов")
    def is_feed_page_opened(self):
        return self.is_element_visible(FeedPageLocators.ORDER_FEED_TITLE)

    @allure.step("Проверяем открытие окна заказа")
    def is_order_box_opened(self):
        return self.is_element_visible(FeedPageLocators.ORDER_BOX)
    
    @allure.step("Кликаем по первому заказу")
    def click_first_order(self):
        self.click_to_element(FeedPageLocators.FIRST_ORDER)

    @allure.step("Получаем список заказов")
    def get_feed_orders(self):
        return self.get_elements_text(FeedPageLocators.ORDERS_LIST)
    
    @allure.step("Получаем количество заказов за все время")
    def get_total_orders_count(self):
        return self.get_text_from_element(FeedPageLocators.ORDER_COUNT_ALL_TIME)
    
    @allure.step("Получаем количество заказов за сегодня")
    def get_today_orders_count(self):
        return self.get_text_from_element(FeedPageLocators.ORDER_COUNT_TODAY)
    
    @allure.step("Получаем текст заказов 'В работе'")
    def get_in_progress_orders(self):
        return self.get_elements_text(FeedPageLocators.IN_PROGRESS_ORDERS)
    
    @allure.step("Получаем текст последнего заказа")
    def get_latest_order_text(self):
        orders = self.get_elements_text(FeedPageLocators.ORDERS_LIST)

        return orders[-1].split('\n')[0]
    
    @allure.step("Ждем исчезновение надписи")
    def wait_order_in_progress(self):
        self.is_element_invisible(FeedPageLocators.EMPTY_ORDERS_TEXT)