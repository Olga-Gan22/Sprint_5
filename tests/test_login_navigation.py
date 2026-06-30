import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# ПРАВИЛЬНЫЙ импорт WebDriverWait (был ошибкой в прошлом варианте)
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from helpers import RegistrationFlowError
from locators import LOCATORS

BASE_URL = "https://stellarburgers.education-services.ru"
LOGIN_PATH = "/login"
REGISTER_PATH = "/register"
FORGOT_PASSWORD_PATH = "/forgot-password"


# --- ВСПОМОГАТЕЛЬНЫЕ СЦЕНАРИИ (твоя логика без изменений) ---

def _run_scenario_header_not_logged_in(driver, wait):
    """Сценарий 1: НЕавторизованный пользователь кликает ЛК → попадает на /login."""
    driver.get(BASE_URL)
    driver.save_screenshot("debug_login_header_before_click.png")

    try:
        btn = wait.until(EC.element_to_be_clickable(LOCATORS["link_header_personal_cabinet_not_logged_in"]))
    except TimeoutException:
        driver.save_screenshot("debug_login_header_no_button_found.png")
        raise RegistrationFlowError(
            "Не удалось найти кнопку «Личный кабинет». Смотри скриншот."
        )

    btn.click()
    driver.save_screenshot("debug_login_header_after_click.png")

    if LOGIN_PATH not in driver.current_url:
        driver.save_screenshot("debug_login_header_wrong_url.png")
        raise RegistrationFlowError(
            f"Клик выполнен, но переход не произошёл. Ожидался URL с '{LOGIN_PATH}', "
            f"но остался: {driver.current_url}. Смотри скриншот."
        )


def _run_scenario_register_to_login(driver, wait):
    """Сценарий 2: Страница регистрации → кнопка «Войти» → /login."""
    driver.get(f"{BASE_URL}{REGISTER_PATH}")
    driver.save_screenshot("debug_nav_register_before_click.png")

    try:
        btn = wait.until(EC.element_to_be_clickable(LOCATORS["link_login_from_register"]))
    except TimeoutException:
        driver.save_screenshot("debug_nav_register_no_button.png")
        raise RegistrationFlowError(
            "Не удалось найти кнопку «Войти» под формой регистрации. Смотри скриншот."
        )

    btn.click()
    driver.save_screenshot("debug_nav_register_after_click.png")

    if LOGIN_PATH not in driver.current_url:
        driver.save_screenshot("debug_nav_register_wrong_url.png")
        raise RegistrationFlowError(
            f"Клик выполнен, но переход не произошёл. Ожидался URL с '{LOGIN_PATH}', "
            f"но остался: {driver.current_url}. Смотри скриншот."
        )


def _run_scenario_forgot_cycle(driver, wait):
    """Сценарий 3: Цикл /login → /forgot → /login через кнопки навигации."""
    # ШАГ 1: заходим на страницу входа
    driver.get(f"{BASE_URL}{LOGIN_PATH}")
    driver.save_screenshot("debug_nav_forgot_before_step1.png")

    # Ищем кнопку «Восстановить пароль»
    try:
        btn_forgot = wait.until(EC.element_to_be_clickable(LOCATORS["link_forgot_password_from_login"]))
    except TimeoutException:
        driver.save_screenshot("debug_nav_forgot_no_forgot_btn.png")
        raise RegistrationFlowError(
            "Не удалось найти кнопку «Восстановить пароль» на странице входа. Смотри скриншот."
        )

    btn_forgot.click()
    driver.save_screenshot("debug_nav_forgot_after_step1_before_check.png")

    # Проверяем, что перешли на страницу восстановления пароля
    if FORGOT_PASSWORD_PATH not in driver.current_url:
        driver.save_screenshot("debug_nav_forgot_wrong_url_after_step1.png")
        raise RegistrationFlowError(
            f"Клик на «Восстановить пароль» выполнен, но переход не произошёл. "
            f"Ожидался URL с '{FORGOT_PASSWORD_PATH}', но остался: {driver.current_url}. Смотри скриншот."
        )

    # ШАГ 2: на странице восстановления пароля ищем кнопку «Войти»
    try:
        btn_login = wait.until(EC.element_to_be_clickable(LOCATORS["link_login_from_forgot_password"]))
    except TimeoutException:
        driver.save_screenshot("debug_nav_forgot_no_login_btn_on_forgot.png")
        raise RegistrationFlowError(
            "На странице восстановления пароля не найдена кнопка «Войти». Смотри скриншот."
        )

    btn_login.click()
    driver.save_screenshot("debug_nav_forgot_after_step2_before_check.png")

    # Проверяем, что вернулись на страницу входа
    if LOGIN_PATH not in driver.current_url:
        driver.save_screenshot("debug_nav_forgot_wrong_url_after_step2.png")
        raise RegistrationFlowError(
            f"Клик на кнопку «Войти» со страницы восстановления выполнен, но возврат на /login не произошёл. "
            f"Текущий URL: {driver.current_url}. Смотри скриншот."
        )


# ==========================================
# ТЕСТЫ ДЛЯ CHROME (автономные)
# ==========================================

def test_header_link_chrome():
    """Chrome: ЛК в шапке при отсутствии авторизации → /login"""
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_header_not_logged_in(driver, wait)
        print("✅ test_header_link_chrome успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_header_link_chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Chrome корректно закрыт.")


def test_register_to_login_chrome():
    """Chrome: Регистрация → «Войти» → /login"""
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_register_to_login(driver, wait)
        print("✅ test_register_to_login_chrome успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_register_to_login_chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Chrome корректно закрыт.")


def test_forgot_cycle_chrome():
    """Chrome: Цикл /login ↔ /forgot-password"""
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_forgot_cycle(driver, wait)
        print("✅ test_forgot_cycle_chrome успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_forgot_cycle_chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Chrome корректно закрыт.")

# ==========================================
# ТЕСТЫ ДЛЯ FIREFOX (автономные, исправленные)
# ==========================================

import time

def test_header_link_firefox():
    """Firefox: ЛК в шапке при отсутствии авторизации → /login"""
    driver = None
    try:
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_header_not_logged_in(driver, wait)
        print("✅ test_header_link_firefox успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_header_link_firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("Firefox корректно закрыт.")


def test_register_to_login_firefox():
    """Firefox: Регистрация → «Войти» → /login"""
    driver = None
    try:
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_register_to_login(driver, wait)
        print("✅ test_register_to_login_firefox успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_register_to_login_firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("Firefox корректно закрыт.")


def test_forgot_cycle_firefox():
    """Firefox: Цикл /login ↔ /forgot-password"""
    driver = None
    try:
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_scenario_forgot_cycle(driver, wait)
        print("✅ test_forgot_cycle_firefox успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_forgot_cycle_firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("Firefox корректно закрыт.")
