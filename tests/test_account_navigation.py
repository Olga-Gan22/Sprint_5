import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from locators import LOCATORS

BASE_URL = "https://stellarburgers.education-services.ru"
# Только эти данные работают на стенде — менять нельзя
TEST_EMAIL = "gangova48@yandex.ru"
TEST_PASSWORD = "1234Gan!"


def _run_login_logout_scenario(driver, wait, wait_longer, email, password):
    driver.get(BASE_URL)

    btn = wait.until(EC.element_to_be_clickable(LOCATORS["btn_login_main"]))
    btn.click()

    wait.until(lambda d: "/login" in d.current_url)

    field = wait.until(EC.element_to_be_clickable(LOCATORS["input_email"]))
    field.clear()
    field.send_keys(email)

    field = wait.until(EC.element_to_be_clickable(LOCATORS["input_password"]))
    field.clear()
    field.send_keys(password)

    btn = wait.until(EC.element_to_be_clickable(LOCATORS["btn_submit_login"]))
    btn.click()

    EC.invisibility_of_element_located(LOCATORS["btn_login_main"])(driver)
    wait.until(EC.element_to_be_clickable(LOCATORS["btn_order_main"]))

    btn = wait.until(EC.element_to_be_clickable(LOCATORS["link_header_account"]))
    btn.click()

    wait.until(lambda d: "/account/profile" in d.current_url)

    btn = wait.until(EC.element_to_be_clickable(LOCATORS["btn_logout"]))
    btn.click()

    wait_longer.until(lambda d: "/login" in d.current_url)


def test_login_logout_chrome():
    driver = None
    try:
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        # Используем строго фиксированные данные стенда
        _run_login_logout_scenario(driver, wait, wait_longer, TEST_EMAIL, TEST_PASSWORD)

        print("✅ test_login_logout_chrome успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_login_logout_chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Chrome корректно закрыт.")


def test_login_logout_firefox():
    """Автономный тест для Mozilla Firefox."""
    driver = None
    try:
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        wait = WebDriverWait(driver, 10)
        wait_longer = WebDriverWait(driver, 30)

        # Используем те же фиксированные данные
        _run_login_logout_scenario(driver, wait, wait_longer, TEST_EMAIL, TEST_PASSWORD)

        print("✅ test_login_logout_firefox успешно пройден.")

    except Exception as e:
        pytest.fail(f"Тест test_login_logout_firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
            print("🏁 Firefox корректно закрыт.")