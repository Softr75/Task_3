from selenium.webdriver.common.by import By

class FeedPageLocators:
    ORDER_FEED_TITLE = (By.XPATH, "//h1[@class='text text_type_main-large mt-10 mb-5' and text()='Лента заказов']")
    ORDER_BOX = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']")
    ORDER_BOX_NUMBER = (By.XPATH, "//div[@class='Modal_orderBox__1xWdi Modal_modal__contentBox__sCy8X p-10']//p[@class='text text_type_digits-default mb-10 mt-5']")
    ORDER_COUNT_ALL_TIME = (By.XPATH, "//p[contains(., 'Выполнено за все время')]/following-sibling::p")
    ORDER_COUNT_TODAY = (By.XPATH, "//p[contains(., 'Выполнено за сегодня')]/following-sibling::p")
    ORDERS_LIST = (By.XPATH, "//ul[@class='OrderFeed_list__OLh59']")
    FIRST_ORDER = (By.XPATH, "//ul[@class='OrderFeed_list__OLh59']/li[1]")
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi')]//li[contains(text(), '0')]")
    EMPTY_ORDERS_TEXT = (By.XPATH, "//li[text()='Все текущие заказы готовы!']")