from selenium.webdriver.common.by import By

class ConstructorPageLocators:
    ASSEMBLE_BURGER_TITLE = (By.XPATH, "//h1[@class='text text_type_main-large mb-5 mt-10' and text()='Соберите бургер']")
    CRATER_BUN = (By.XPATH, "//img[@alt='Краторная булка N-200i']/preceding-sibling::div")
    CRATER_BUN_COUNTER = (By.XPATH, "//img[@alt='Краторная булка N-200i']/preceding-sibling::div/p")
    CLOSE_BUTTON = (By.XPATH, "//section[@class='Modal_modal_opened__3ISw4 Modal_modal__P3_V5']//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']")
    CONSTRUCTOR_POS_TOP = (By.XPATH, "//div[@class='constructor-element constructor-element_pos_top']")
    MAKE_ORDER = (By.XPATH, "//button[@class='button_button__33qZ0 button_button_type_primary__1O7Bx button_button_size_large__G21Vg' and text()='Оформить заказ']")
    INGREDIENT_DETAILS = (By.XPATH, "//h2[@class='Modal_modal__title_modified__3Hjkd Modal_modal__title__2L34m text text_type_main-large pl-10' and text()='Детали ингредиента']")
    INGREDIENT_CONTENT_BOX = (By.XPATH, "//div[@class='Modal_modal__contentBox__sCy8X pt-10 pb-15']")
    ORDER_STARTED = (By.XPATH, "//p[@class='undefined text text_type_main-small mb-2' and text()='Ваш заказ начали готовить']")
    ORDER_NUMBER = (By.XPATH, "//div[@class='Modal_modal__contentBox__sCy8X pt-30 pb-30']//h2")