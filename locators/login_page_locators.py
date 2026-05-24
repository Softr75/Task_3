from selenium.webdriver.common.by import By

class LoginPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_large__G21Vg' and text()='Войти в аккаунт']")
    RECOVER_PASSWORD_BUTTON = (By.XPATH, "//a[@class='Auth_link__1fOlj' and text()='Восстановить пароль']")
    EMAIL = (By.XPATH, "//input[@class='text input__textfield text_type_main-default' and @type='text']")
    PASSWORD = (By.XPATH, "//input[@class='text input__textfield text_type_main-default' and @type='password']")
    LOGIN = (By.XPATH, "//button[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa' and text()='Войти']")
    OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")