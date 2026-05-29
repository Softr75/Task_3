import pytest
import allure

@allure.feature("Раздел 'Лента заказов'")
class TestOrderFeed:
    @allure.title("Открытие окна с деталями заказа")
    def test_order_details_modal_opens(self, header_page, feed_page):
        header_page.click_order_feed()
        feed_page.click_first_order()

        assert feed_page.is_order_box_opened()

    @allure.title("Отображение заказа пользователя в ленте")
    def test_order_from_history_visible_in_feed(self, header_page, login_page, profile_page, constructor_page, feed_page):
        header_page.click_account()
        login_page.sign_in()
        constructor_page.add_ingredient()
        constructor_page.click_make_order()
        constructor_page.close_order_modal()
        header_page.click_account()
        profile_page.click_order_history()
        profile_order_number = profile_page.get_latest_order_text()
        header_page.click_order_feed()
        feed_orders = feed_page.get_feed_orders()
        feed_orders_number = [order.split('\n')[0] for order in feed_orders]

        assert profile_order_number in feed_orders_number

    @allure.title("Увеличение каунтера заказов за все время")
    def test_total_orders_count_increased(self, login_page, header_page, constructor_page, feed_page):
        header_page.click_order_feed()
        before = feed_page.get_total_orders_count()
        header_page.click_account()
        login_page.sign_in()
        constructor_page.add_ingredient()
        constructor_page.click_make_order()
        constructor_page.close_order_modal()
        header_page.click_order_feed()
        after = feed_page.get_total_orders_count()

        assert after > before

    @allure.title("Увеличение каунтера заказов за сегодня")
    def test_total_orders_count_increased(self, login_page, header_page, constructor_page, feed_page):
        header_page.click_order_feed()
        before = feed_page.get_today_orders_count()
        header_page.click_account()
        login_page.sign_in()
        constructor_page.add_ingredient()
        constructor_page.click_make_order()
        constructor_page.close_order_modal()
        header_page.click_order_feed()
        after = feed_page.get_today_orders_count()

        assert after > before

    @allure.title("Появление заказа пользователя в списке 'В работе'")
    def test_order_appears_in_progress(self, header_page, login_page, constructor_page, feed_page):
        header_page.click_account()
        login_page.sign_in()
        constructor_page.add_ingredient()
        constructor_page.click_make_order()
        order_number = constructor_page.get_order_number()
        constructor_page.close_order_modal()
        header_page.click_order_feed()
        feed_page.wait_order_in_progress()
        in_progress = feed_page.get_in_progress_orders()

        assert order_number.lstrip('0') == in_progress[0].lstrip('0')