import pytest
import random
import string
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from helpers import BasePage, RegistrationFlowError
from locators import LOCATORS

BASE_URL = "https://stellarburgers.education-services.ru"

# --- ГЕНЕРАЦИЯ ДАННЫХ (твои функции, без изменений) ---
def _random_string(length=8):
    return ''.join(random.choices(string.ascii_letters, k=length))

def _generate_unique_email():
    first_name = _random_string(6).lower()
    last_name = _random_string(8).lower()
    cohort = "1999"
    digits = ''.join(random.choices(string.digits, k=3))
    return f"{first_name}_{last_name}_{cohort}_{digits}@yandex.ru"

def _generate_password():
    letters = random.choices(string.ascii_letters, k=4)
    digits = random.choices(string.digits, k=2)
    pwd_chars = letters + digits
    random.shuffle(pwd_chars)
    return ''.join(pwd_chars)


def _perform_successful_registration(driver, wait, wait_longer):
    """
    Твоя логика регистрации: негативный сценарий (плохой пароль), 
    проверка блокировки кнопки, позитивный сценарий и финальный редирект.
    Ничего не сломано, все проверки и скриншоты сохранены.
    """
    driver.get(f"{BASE_URL}/login")

    btn = wait.until(EC.element_to_be_clickable(LOCATORS["link_register_from_login"]))
    btn.click()

    wait.until(lambda d: "/register" in d.current_url)

    test_name = _random_string(10)
    test_email = _generate_unique_email()
    test_password = _generate_password()

    name_field = wait.until(EC.element_to_be_clickable(LOCATORS["input_reg_name"]))
    name_field.clear()
    name_field.send_keys(test_name)

    email_field = wait.until(EC.element_to_be_clickable(LOCATORS["input_reg_email"]))
    email_field.clear()
    email_field.send_keys(test_email)

    password_field = wait.until(EC.element_to_be_clickable(LOCATORS["input_reg_password"]))
    password_field.clear()

    # --- НЕГАТИВНЫЙ СЦЕНАРИЙ: плохой пароль ---
    password_field.send_keys("12345")
    driver.execute_script("arguments[0].blur();", password_field)

    error_found = False
    for locator_key in ["error_password_invalid", "error_password_invalid_text"]:
        try:
            wait_longer.until(EC.visibility_of_element_located(LOCATORS[locator_key]))
            error_found = True
            break
        except TimeoutException:
            continue

    if not error_found:
        driver.save_screenshot("debug_reg_no_error_message_after_blur.png")
        raise RegistrationFlowError("Не появилось сообщение «Некорректный пароль» после blur(). Смотри скриншот.")

    # ПРОВЕРКА БЛОКИРОВКИ КНОПКИ (отсутствие редиректа при клике с плохим паролем)
    submit_btn = wait.until(EC.element_to_be_clickable(LOCATORS["btn_register_submit"]))
    current_url_before_bad_click = driver.current_url
    submit_btn.click()

    try:
        wait_longer.until(lambda d: d.current_url != current_url_before_bad_click)
        driver.save_screenshot("debug_reg_bad_password_redirected.png")
        raise RegistrationFlowError(
            "При некорректном пароле произошёл редирект на /login (это баг фронтенда). Смотри скриншот."
        )
    except TimeoutException:
        pass  # Это нормально: редиректа не было

    # --- ПОЗИТИВНЫЙ СЦЕНАРИЙ: исправляем пароль ---
    password_field.clear()
    password_field.send_keys(test_password)
    driver.execute_script("arguments[0].blur();", password_field)

    error_disappeared = False
    for locator_key in ["error_password_invalid", "error_password_invalid_text"]:
        try:
            wait_longer.until(EC.invisibility_of_element_located(LOCATORS[locator_key]))
            error_disappeared = True
            break
        except TimeoutException:
            continue

    if not error_disappeared:
        driver.save_screenshot("debug_reg_error_did_not_disappear.png")
        raise RegistrationFlowError(
            "Сообщение об ошибке не исчезло после ввода корректного пароля. Смотри скриншот."
        )

    # Финальный клик
    submit_btn = wait.until(EC.element_to_be_clickable(LOCATORS["btn_register_submit"]))
    submit_btn.click()

    wait_longer.until(lambda d: "/login" in d.current_url)

    # --- ФИНАЛЬНАЯ ПРОВЕРКА: ошибок быть не должно ---
    error_still_visible = False
    for locator_key in ["error_password_invalid", "error_password_invalid_text"]:
        try:
            wait_longer.until(EC.invisibility_of_element_located(LOCATORS[locator_key]))
            error_still_visible = False
            break
        except TimeoutException:
            error_still_visible = True
            continue

    if error_still_visible:
        driver.save_screenshot("debug_reg_error_after_redirect.png")
        raise RegistrationFlowError(
            "После редиректа обнаружена ошибка валидации. Смотри скриншот."
        )


# === АВТОНОМНЫЙ ТЕСТ ДЛЯ CHROME ===
def test_registration_chrome():
    """
    Автономный тест регистрации в Chrome:
    - сам открывает браузер
    - прогоняет полный сценарий (включая негативный кейс)
    - сам закрывает браузер через driver.quit()
    """
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        _perform_successful_registration(driver, wait, wait_longer)

        print("✅ test_registration_chrome успешно пройден.")

    except Exception as e:
        # Твой стиль: не просто падение, а понятное исключение
        pytest.fail(f"Тест test_registration_chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Chrome корректно закрыт.")


# === АВТОНОМНЫЙ ТЕСТ ДЛЯ FIREFOX ===
def test_registration_firefox():
    """
    Автономный тест регистрации в Firefox:
    - тот же сценарий, другой браузер
    - полная автономность и гарантированный quit
    """
    driver = None
    try:
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        _perform_successful_registration(driver, wait, wait_longer)

        print("✅ test_registration_firefox успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_registration_firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Firefox корректно закрыт.")
