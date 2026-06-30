import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from helpers import RegistrationFlowError
from locators import LOCATORS

BASE_URL = "https://stellarburgers.education-services.ru"
TEST_EMAIL = "gangova48@yandex.ru"
TEST_PASSWORD = "1234Gan!"

# Вспомогательная штука: просто закрывает модалку, если она есть.
# Она не ломает Chrome (там модалки нет -> просто ничего не делает).
# Она спасает Firefox (там модалка есть -> мы её убираем).
def _ensure_no_modal(driver, wait):
    overlay_locator = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")
    try:
        # Ищем оверлей. Если не находим за 2 секунды — значит, его нет, выходим спокойно.
        overlay = wait.until(EC.visibility_of_element_located(overlay_locator), 2)
        overlay.click()
        # Ждём, пока он исчезнет, чтобы кнопки стали доступны
        wait.until(EC.invisibility_of_element_located(overlay_locator))
    except TimeoutException:
        pass  # Модалки нет — всё ок, идём дальше
    except Exception:
        pass  # Если клик не прошёл (например, модалка уже закрывалась сама) — не страшно


def _run_full_login_navigation_scenario(driver, wait):
    driver.get(BASE_URL)

    # Клик «Войти в аккаунт» на главной
    btn_login = wait.until(EC.element_to_be_clickable(LOCATORS["btn_login_main"]))
    btn_login.click()

    wait.until(lambda d: "/login" in d.current_url)

    # Email
    email_field = wait.until(EC.element_to_be_clickable(LOCATORS["input_email"]))
    email_field.clear()
    email_field.send_keys(TEST_EMAIL)

    # Пароль
    pass_field = wait.until(EC.element_to_be_clickable(LOCATORS["input_password"]))
    pass_field.clear()
    pass_field.send_keys(TEST_PASSWORD)

    # Войти
    btn_submit = wait.until(EC.element_to_be_clickable(LOCATORS["btn_submit_login"]))
    btn_submit.click()

    EC.invisibility_of_element_located(LOCATORS["btn_login_main"])(driver)
    wait.until(EC.element_to_be_clickable(LOCATORS["btn_order_main"]))

    # Личный кабинет
    link_account = wait.until(EC.element_to_be_clickable(LOCATORS["link_header_account"]))
    link_account.click()
    wait.until(lambda d: "/account/profile" in d.current_url)
    print(f"Успешно попали в профиль: {driver.current_url}")

    # ============================================================
    # ВАЖНО: Перед кликом на «Конструктор» убеждаемся, что модалка не перекрывает кнопки
    # Это единственный способ победить ошибку в Firefox. В Chrome это ничего не меняет.
    # ============================================================
    _ensure_no_modal(driver, wait)

    # Конструктор
    link_constructor = wait.until(EC.element_to_be_clickable(LOCATORS["link_constructor"]))
    link_constructor.click()
    wait.until(lambda d: d.current_url.endswith("/"))

    # Возврат в профиль
    link_account_return = wait.until(EC.element_to_be_clickable(LOCATORS["link_header_account"]))
    link_account_return.click()
    wait.until(lambda d: "/account/profile" in d.current_url)

    # ============================================================
    # ВАЖНО: Перед кликом на Логотип снова проверяем модалку.
    # Иногда она появляется повторно.
    # ============================================================
    _ensure_no_modal(driver, wait)

    # Логотип
    link_logo = wait.until(EC.element_to_be_clickable(LOCATORS["link_logo"]))
    link_logo.click()
    wait.until(lambda d: d.current_url.endswith("/"))
    print("Все переходы успешны.")


# --- ТЕСТ ДЛЯ CHROME ---
def test_full_login_navigation_chrome():
    driver = None
    try:
        options = ChromeOptions()
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_full_login_navigation_scenario(driver, wait)
        print("✅ Chrome OK")
    except Exception as e:
        pytest.fail(f"Chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()


# --- ТЕСТ ДЛЯ FIREFOX ---
# Никаких размеров, никаких аргументов. Только чистый запуск.
def test_full_login_navigation_firefox():
    driver = None
    try:
        options = FirefoxOptions()
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        _run_full_login_navigation_scenario(driver, wait)
        print("✅ Firefox OK")
    except Exception as e:
        pytest.fail(f"Firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
