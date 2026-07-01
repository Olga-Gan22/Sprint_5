from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from locators import (
    BTN_LOGIN_MAIN,
    INPUT_EMAIL,
    INPUT_PASSWORD,
    BTN_SUBMIT_LOGIN,
    BTN_ORDER_MAIN,
    LINK_HEADER_ACCOUNT,
    LINK_CONSTRUCTOR,
    LINK_LOGO,
    MODAL_OVERLAY,
)

from data import BASE_URL, TEST_USER


class TestFullLoginNavigation:

    @staticmethod
    def _ensure_no_modal(driver, wait, timeout=2):
        try:
            overlay = wait.until(
                EC.visibility_of_element_located(MODAL_OVERLAY),
                timeout
            )
            overlay.click()
            wait.until(EC.invisibility_of_element_located(MODAL_OVERLAY))
        except TimeoutException:
            pass  

    @staticmethod
    def _run_full_navigation_scenario(driver, wait):
        driver.get(BASE_URL)

        TestFullLoginNavigation._ensure_no_modal(driver, wait)

        btn = wait.until(EC.element_to_be_clickable(BTN_LOGIN_MAIN))
        btn.click()

        wait.until(lambda d: "/login" in d.current_url)

        email_field = wait.until(EC.element_to_be_clickable(INPUT_EMAIL))
        email_field.clear()
        email_field.send_keys(TEST_USER["email"])

        pass_field = wait.until(EC.element_to_be_clickable(INPUT_PASSWORD))
        pass_field.clear()
        pass_field.send_keys(TEST_USER["password"])

        btn_submit = wait.until(EC.element_to_be_clickable(BTN_SUBMIT_LOGIN))
        btn_submit.click()

        EC.invisibility_of_element_located(BTN_LOGIN_MAIN)(driver)
        wait.until(EC.element_to_be_clickable(BTN_ORDER_MAIN))

        link_account = wait.until(EC.element_to_be_clickable(LINK_HEADER_ACCOUNT))
        link_account.click()
        wait.until(lambda d: "/account/profile" in d.current_url)

        # Перед кликом на «Конструктор» убираем модалку
        TestFullLoginNavigation._ensure_no_modal(driver, wait)

        link_constructor = wait.until(EC.element_to_be_clickable(LINK_CONSTRUCTOR))
        link_constructor.click()
        wait.until(lambda d: d.current_url.endswith("/"))

        # Возврат в профиль
        link_account_return = wait.until(EC.element_to_be_clickable(LINK_HEADER_ACCOUNT))
        link_account_return.click()
        wait.until(lambda d: "/account/profile" in d.current_url)

        # Перед кликом на логотип снова убираем модалку (может появиться повторно)
        TestFullLoginNavigation._ensure_no_modal(driver, wait)

        link_logo = wait.until(EC.element_to_be_clickable(LINK_LOGO))
        link_logo.click()
        wait.until(lambda d: d.current_url.endswith("/"))

    def test_full_login_navigation_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)

        self._run_full_navigation_scenario(driver, wait)

        assert driver.current_url.endswith("/"), "Ожидался возврат на главную после клика по логотипу"

    def test_full_login_navigation_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)

        self._run_full_navigation_scenario(driver, wait)

        assert driver.current_url.endswith("/"), "Ожидался возврат на главную после клика по логотипу"

