from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

from locators import (
    LINK_HEADER_PERSONAL_CABINET_NOT_LOGGED_IN,
    LINK_LOGIN_FROM_REGISTER,
    LINK_FORGOT_PASSWORD_FROM_LOGIN,
    LINK_LOGIN_FROM_FORGOT_PASSWORD,
    MODAL_OVERLAY,
)

from data import BASE_URL, LOGIN_PATH, REGISTER_PATH, FORGOT_PASSWORD_PATH


class TestNavigationFlows:

    @staticmethod
    def _ensure_no_modal(driver, wait, timeout=2):
        try:
            overlay = wait.until(EC.visibility_of_element_located(MODAL_OVERLAY), timeout)
            overlay.click()
            wait.until(EC.invisibility_of_element_located(MODAL_OVERLAY))
        except TimeoutException:
            pass  # Модалки нет — это нормально

    @staticmethod
    def _run_scenario_header_not_logged_in(driver, wait):
        driver.get(BASE_URL)
        TestNavigationFlows._ensure_no_modal(driver, wait)

        btn = wait.until(EC.element_to_be_clickable(LINK_HEADER_PERSONAL_CABINET_NOT_LOGGED_IN))
        btn.click()

        wait.until(lambda d: LOGIN_PATH in d.current_url)

    @staticmethod
    def _run_scenario_register_to_login(driver, wait):
        driver.get(f"{BASE_URL}{REGISTER_PATH}")
        TestNavigationFlows._ensure_no_modal(driver, wait)

        btn = wait.until(EC.element_to_be_clickable(LINK_LOGIN_FROM_REGISTER))
        btn.click()

        wait.until(lambda d: LOGIN_PATH in d.current_url)

    @staticmethod
    def _run_scenario_forgot_cycle(driver, wait):
        # Шаг 1: /login → /forgot-password
        driver.get(f"{BASE_URL}{LOGIN_PATH}")
        TestNavigationFlows._ensure_no_modal(driver, wait)

        btn_forgot = wait.until(EC.element_to_be_clickable(LINK_FORGOT_PASSWORD_FROM_LOGIN))
        btn_forgot.click()

        wait.until(lambda d: FORGOT_PASSWORD_PATH in d.current_url)

        # Шаг 2: /forgot-password → /login
        TestNavigationFlows._ensure_no_modal(driver, wait)
        btn_login = wait.until(EC.element_to_be_clickable(LINK_LOGIN_FROM_FORGOT_PASSWORD))
        btn_login.click()

        wait.until(lambda d: LOGIN_PATH in d.current_url)

    def test_header_link_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_header_not_logged_in(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался переход на страницу входа после клика по ЛК в шапке"

    def test_header_link_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_header_not_logged_in(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался переход на страницу входа после клика по ЛК в шапке"

    def test_register_to_login_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_register_to_login(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался переход на страницу входа со страницы регистрации"

    def test_register_to_login_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_register_to_login(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался переход на страницу входа со страницы регистрации"

    def test_forgot_cycle_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_forgot_cycle(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался возврат на страницу входа из цикла восстановления пароля"

    def test_forgot_cycle_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)

        self._run_scenario_forgot_cycle(driver, wait)
        assert LOGIN_PATH in driver.current_url, "Ожидался возврат на страницу входа из цикла восстановления пароля"
