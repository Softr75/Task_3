from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    RECOVER_BUTTON = (By.XPATH, "//button[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_medium__3zxIa' and text()='Восстановить']")
    EMAIL = (By.XPATH, "//input[@class='text input__textfield text_type_main-default']")
    RECOVER_PASSWORD_BUTTON = (By.XPATH, "//a[@class='Auth_link__1fOlj' and text()='Восстановить пароль']")
    PASSWORD_RECOVER_TITLE = (By.XPATH, "//h2[text()='Восстановление пароля']")
    PASSWORD_TOGGLE_BUTTON = (By.XPATH, "//div[contains(@class,'input__icon input__icon-action')]//*[name()='svg']")
    RECOVERY_LABEL = (By.XPATH, "//label[@class='input__placeholder text noselect text_type_main-default' and text()='Введите код из письма']")