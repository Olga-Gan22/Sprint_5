# Sprint_5/helpers.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class PageLoadError(Exception):
    pass

class ElementNotFoundError(Exception):
    pass

class RegistrationFlowError(Exception):
    pass

class LoginFlowError(Exception):
    pass

class NavigationFlowError(Exception):
    pass


class BasePage:
    @staticmethod
    def wait_app_ready(wait, driver, locators):
        """Ждём загрузки SPA: либо исчезнет лоадер, либо появится главный контейнер"""
        try:
            wait.until(EC.invisibility_of_element_located((By.XPATH, locators["app_loader"])))
        except TimeoutException:
            try:
                wait.until(EC.presence_of_element_located((By.XPATH, locators["app_root"])))
            except TimeoutException:
                raise PageLoadError("Приложение не загрузилось за отведённое время")

    @staticmethod
    def wait_and_click(wait, locator, timeout=15):
        el = wait.until(EC.element_to_be_clickable(locator))
        el.click()

    @staticmethod
    def wait_and_send_keys(wait, locator, value, timeout=15):
        el = wait.until(EC.visibility_of_element_located(locator))
        el.clear()
        el.send_keys(value)

    @staticmethod
    def is_element_present(wait, locator):
        try:
            wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False
