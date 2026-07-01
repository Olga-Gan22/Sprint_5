from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators import (
    LINK_REGISTER_FROM_LOGIN,
    INPUT_REG_NAME,
    INPUT_REG_EMAIL,
    INPUT_REG_PASSWORD,
    BTN_REGISTER_SUBMIT,
    ERROR_PASSWORD_INVALID,
    ERROR_PASSWORD_INVALID_TEXT,
)
from data import BASE_URL
from generators import generate_unique_email, generate_password


class TestRegistration:

    @staticmethod
    def _navigate_to_register_page(driver, wait):
        driver.get(f"{BASE_URL}/login")
        btn = wait.until(EC.element_to_be_clickable(LINK_REGISTER_FROM_LOGIN))
        btn.click()
        wait.until(lambda d: "/register" in d.current_url)

    @staticmethod
    def _fill_registration_form(driver, wait, name, email, password):
        name_field = wait.until(EC.element_to_be_clickable(INPUT_REG_NAME))
        name_field.clear()
        name_field.send_keys(name)

        email_field = wait.until(EC.element_to_be_clickable(INPUT_REG_EMAIL))
        email_field.clear()
        email_field.send_keys(email)

        password_field = wait.until(EC.element_to_be_clickable(INPUT_REG_PASSWORD))
        password_field.clear()
        password_field.send_keys(password)
        return password_field

    @staticmethod
    def _trigger_password_blur(driver, password_field):
        driver.execute_script("arguments[0].blur();", password_field)

    # ---------------------------------------------------------
    # ТЕСТ 1: НЕГАТИВНЫЙ СЦЕНАРИЙ
    # Вводим плохой пароль, должна появиться ошибка валидации
    # ---------------------------------------------------------
    def test_registration_invalid_password_shows_error(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 20)

        self._navigate_to_register_page(driver, wait)

        test_name = "TestUser"
        test_email = generate_unique_email()
        bad_password = "12345"  # Специально неверный пароль

        password_field = self._fill_registration_form(driver, wait, test_name, test_email, bad_password)
        self._trigger_password_blur(driver, password_field)

        # Ищем ошибку: пробуем оба локатора, но если ни один не найден - тест падает ниже на assert
        error_element = None
        for locator in (ERROR_PASSWORD_INVALID, ERROR_PASSWORD_INVALID_TEXT):
            try:
                error_element = wait_longer.until(EC.visibility_of_element_located(locator))
                break
            except Exception:
                continue
        
        assert error_element is not None, (
            "Не появилось сообщение «Некорректный пароль» после blur(). "
            "Проверь локаторы или логику валидации на фронтенде."
        )

        # Проверяем, что кнопка кликабельная, и запоминаем URL
        submit_btn = wait_longer.until(EC.element_to_be_clickable(BTN_REGISTER_SUBMIT))
        current_url_before = driver.current_url
        
        submit_btn.click()

        # ГЛАВНЫЙ ASSERT 2: при плохом пароле редиректа быть не должно
        assert driver.current_url == current_url_before, (
            f"При некорректном пароле произошёл редирект! "
            f"Ожидалось остаться на {current_url_before}, но перешли на {driver.current_url}"
        )

    # ---------------------------------------------------------
    # ТЕСТ 2: ПОЗИТИВНЫЙ СЦЕНАРИЙ (УСПЕШНАЯ РЕГИСТРАЦИЯ)
    # Вводим хорошие данные -> редирект на /login
    # ---------------------------------------------------------
    def test_registration_success_flow(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 20)

        self._navigate_to_register_page(driver, wait)

        test_name = "TestUser"
        test_email = generate_unique_email()
        test_password = generate_password()

        password_field = self._fill_registration_form(driver, wait, test_name, test_email, test_password)
        self._trigger_password_blur(driver, password_field)

        # Проверка: убеждаемся, что ошибки валидации НЕТ перед отправкой
        error_visible = False
        for locator in (ERROR_PASSWORD_INVALID, ERROR_PASSWORD_INVALID_TEXT):
            try:
                wait.until(EC.visibility_of_element_located(locator))
                error_visible = True
                break
            except Exception:
                continue
        
        # ASSERT: ошибки быть не должно, иначе мы не должны нажимать кнопку
        assert not error_visible, (
            "Сообщение об ошибке всё ещё отображается после ввода корректного пароля. "
            "Форма не готова к отправке."
        )

        submit_btn = wait_longer.until(EC.element_to_be_clickable(BTN_REGISTER_SUBMIT))
        submit_btn.click()

        # Ждём редирект (20 сек достаточно для нормальной работы)
        wait_longer.until(lambda d: "/login" in d.current_url)

        # ГЛАВНЫЙ ASSERT теста: мы должны быть на странице входа
        assert "/login" in driver.current_url, (
            f"Ожидался редирект на страницу /login, но текущий URL: {driver.current_url}"
        )

    # ---------------------------------------------------------
    # ТЕСТ 3: НЕГАТИВНЫЙ СЦЕНАРИЙ ДЛЯ FIREFOX
    # ---------------------------------------------------------
    def test_registration_invalid_password_shows_error_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 20)

        self._navigate_to_register_page(driver, wait)

        test_name = "TestUser"
        test_email = generate_unique_email()
        bad_password = "12345"

        password_field = self._fill_registration_form(driver, wait, test_name, test_email, bad_password)
        self._trigger_password_blur(driver, password_field)

        error_element = None
        for locator in (ERROR_PASSWORD_INVALID, ERROR_PASSWORD_INVALID_TEXT):
            try:
                error_element = wait_longer.until(EC.visibility_of_element_located(locator))
                break
            except Exception:
                continue

        assert error_element is not None, "Firefox: не появилось сообщение об ошибке валидации."

        submit_btn = wait_longer.until(EC.element_to_be_clickable(BTN_REGISTER_SUBMIT))
        current_url_before = driver.current_url
        submit_btn.click()

        assert driver.current_url == current_url_before, "Firefox: при плохом пароле случился редирект."

    # ---------------------------------------------------------
    # ТЕСТ 4: ПОЗИТИВНЫЙ СЦЕНАРИЙ ДЛЯ FIREFOX
    # ---------------------------------------------------------
    def test_registration_success_flow_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 20)

        self._navigate_to_register_page(driver, wait)

        test_name = "TestUser"
        test_email = generate_unique_email()
        test_password = generate_password()

        password_field = self._fill_registration_form(driver, wait, test_name, test_email, test_password)
        self._trigger_password_blur(driver, password_field)

        error_visible = False
        for locator in (ERROR_PASSWORD_INVALID, ERROR_PASSWORD_INVALID_TEXT):
            try:
                wait.until(EC.visibility_of_element_located(locator))
                error_visible = True
                break
            except Exception:
                continue
        
        assert not error_visible, "Firefox: сообщение об ошибке всё ещё видно."

        submit_btn = wait_longer.until(EC.element_to_be_clickable(BTN_REGISTER_SUBMIT))
        submit_btn.click()

        wait_longer.until(lambda d: "/login" in d.current_url)

        assert "/login" in driver.current_url, (
            f"Firefox: ожидался редирект на /login, но текущий URL: {driver.current_url}"
        )
