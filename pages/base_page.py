from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def get_current_url(self):
        return self.driver.current_url

    def find_element_with_wait(self, locator):
        self.wait.until(
            expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)

    def click_to_element(self, some):
        self.wait.until(
            expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()

    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def js_click_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    def action_click_to_element(self, locator):
        element = self.find_element_with_wait(locator)

        ActionChains(self.driver)\
            .move_to_element(element)\
            .pause(0.2)\
            .click()\
            .perform()

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def find_elements_with_wait(self, locator):
        self.wait.until(
            expected_conditions.visibility_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)
    
    def get_text_from_element(self, locator, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator))
        return element.text
    
    def get_elements_text(self, locator):
        elements = self.find_elements_with_wait(locator)
        return [el.text for el in elements if el.text]

    def is_element_visible(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(locator))
            return True
        except:
            return False
        
    def is_element_invisible(self, locator):
        return self.wait.until(
            expected_conditions.invisibility_of_element_located(locator))

    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)

        return method, locator
    
    def switch_to_another_window(self, driver):
        windows_list = self.driver.window_handles
        self.driver.switch_to.window(windows_list[-1])

    def drag_and_drop(self, source, target):
        ActionChains(self.driver)\
            .click_and_hold(source)\
            .move_to_element(target)\
            .release()\
            .perform()
        
    def js_drag_and_drop(self, source, target):
        self.driver.execute_script("""
            function simulateDragDrop(source, target) {
                const dataTransfer = new DataTransfer();

                source.dispatchEvent(new DragEvent('dragstart', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));

                target.dispatchEvent(new DragEvent('drop', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));

                source.dispatchEvent(new DragEvent('dragend', {
                    dataTransfer: dataTransfer,
                    bubbles: true
                }));
            }

            simulateDragDrop(arguments[0], arguments[1]);
        """, source, target)