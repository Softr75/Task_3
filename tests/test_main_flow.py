import pytest
import allure

@allure.feature("Проверка основного функционала")
class TestMainFlow:
    @allure.title("Отображение конструктора")
    def test_constructor_transition(self, header_page, constructor_page):
        header_page.click_constructor()

        assert constructor_page.is_constructor_title_shown()

    @allure.title("Открытие ленты заказов")
    def test_order_feed_transition(driver, header_page, feed_page):
        header_page.click_order_feed()

        assert feed_page.is_feed_page_opened()

    @allure.title("Отображение деталей ингредиента")
    def test_ingredient_modal(self, constructor_page):
        constructor_page.click_to_ingredient()
        
        assert constructor_page.is_ingredient_details_shown()

    @allure.title("Закрытие окна деталей")
    def test_closing_modal(self, constructor_page):
        constructor_page.click_to_ingredient()
        constructor_page.close_order_modal()
        
        assert constructor_page.is_ingredient_modal_closed()

    @allure.title("Увеличение каунтера ингредиента")
    def test_add_ingredient_increases_counter(self, constructor_page):
        before = constructor_page.get_counter()
        constructor_page.add_ingredient()
        after = constructor_page.get_counter()

        assert after > before

    @allure.title("Создание заказа авторизованным пользователем")
    def test_make_order_authorized(self, login_page, header_page, constructor_page):
        header_page.click_account()
        login_page.sign_in()
        constructor_page.add_ingredient()
        constructor_page.click_make_order()

        assert constructor_page.is_order_started_text_visible()