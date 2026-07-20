from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from locators import (
    BTN_LOGIN_MAIN,
    INPUT_EMAIL,
    INPUT_PASSWORD,
    BTN_SUBMIT_LOGIN,
    LINK_HEADER_ACCOUNT,
    BTN_LOGOUT,
    MODAL_OVERLAY,
)
from data import BASE_URL, TEST_USER


class TestAccountNavigation:
#Модальное окно , которое вечно всплывает
    @staticmethod
    def _ensure_no_modal(driver, wait, timeout=2):
        try:
            overlay = wait.until(EC.visibility_of_element_located(MODAL_OVERLAY), timeout)
            overlay.click()
            wait.until(EC.invisibility_of_element_located(MODAL_OVERLAY))
        except TimeoutException:
            pass

    @staticmethod
    def _run_login_logout_scenario(driver, wait, wait_longer, email, password):
        driver.get(BASE_URL)
        TestAccountNavigation._ensure_no_modal(driver, wait)

        btn = wait.until(EC.element_to_be_clickable(BTN_LOGIN_MAIN))
        btn.click()

        wait.until(lambda d: "/login" in d.current_url)

        field = wait.until(EC.element_to_be_clickable(INPUT_EMAIL))
        field.clear()
        field.send_keys(email)

        field = wait.until(EC.element_to_be_clickable(INPUT_PASSWORD))
        field.clear()
        field.send_keys(password)

        btn = wait.until(EC.element_to_be_clickable(BTN_SUBMIT_LOGIN))
        btn.click()

        EC.invisibility_of_element_located(BTN_LOGIN_MAIN)(driver)
        wait.until(EC.element_to_be_clickable(LINK_HEADER_ACCOUNT))

        TestAccountNavigation._ensure_no_modal(driver, wait)
        btn = wait.until(EC.element_to_be_clickable(LINK_HEADER_ACCOUNT))
        btn.click()

        wait.until(lambda d: "/account/profile" in d.current_url)

        TestAccountNavigation._ensure_no_modal(driver, wait)
        btn = wait.until(EC.element_to_be_clickable(BTN_LOGOUT))
        btn.click()

        wait_longer.until(lambda d: "/login" in d.current_url)

    def test_login_logout_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        self._run_login_logout_scenario(
            driver, wait, wait_longer, TEST_USER["email"], TEST_USER["password"]
        )
        assert "/login" in driver.current_url, "Ожидался редирект на страницу входа после выхода"

    def test_login_logout_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        self._run_login_logout_scenario(
            driver, wait, wait_longer, TEST_USER["email"], TEST_USER["password"]
        )
        assert "/login" in driver.current_url, "Ожидался редирект на страницу входа после выхода"
