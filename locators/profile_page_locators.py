from selenium.webdriver.common.by import By

class ProfilePageLocators:
    ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']")
    ORDER_HISTORY_BUTTON = (By.XPATH, ("//a[@class='Account_link__2ETsJ text text_type_main-medium text_color_inactive' and text()='История заказов']"))
    LOGOUT_BUTTON = (By.XPATH, "//button[@class='Account_button__14Yp3 text text_type_main-medium text_color_inactive' and text()='Выход']")
    PROFILE = (By.XPATH, "//a[@class='Account_link__2ETsJ text text_type_main-medium text_color_inactive Account_link_active__2opc9' and text()='Профиль']")
    ORDERS_LIST = (By.XPATH, "//ul[@class='OrderHistory_profileList__374GU OrderHistory_list__KcLDB']")