import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

BASE_URL = "https://stellarburgers.education-services.ru"
ACTIVE_CLASS = "tab_tab_type_current__2BEPc"
TAB_SELECTOR = ".tab_tab__1SPyG"


def _run_burger_tabs_logic(driver):
    """
    Рабочая логика теста (без изменений).
    Принимает уже созданный driver, выполняет шаги и ничего не закрывает.
    """
    wait = WebDriverWait(driver, 15)
    driver.get(BASE_URL)

    # Защита от модалки
    overlay_locator = (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")
    try:
        wait.until(EC.invisibility_of_element_located(overlay_locator))
    except Exception:
        pytest.fail("Модальное окно блокирует интерфейс")

    def get_tab_by_text(text):
        xpath = f"//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='{text}']/parent::div"
        return wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))

    def wait_for_tab_state(target_text, should_be_active=True):
        target_tab = get_tab_by_text(target_text)
        def condition(d):
            classes = target_tab.get_attribute("class") or ""
            return (ACTIVE_CLASS in classes) == should_be_active
        wait.until(condition)
        return target_tab

    # Шаги проверки
    wait_for_tab_state("Булки", True)
    wait_for_tab_state("Соусы", False)
    wait_for_tab_state("Начинки", False)
    print("✅ Состояние по умолчанию проверено.")

    sauce_tab = get_tab_by_text("Соусы")
    sauce_tab.click()
    wait_for_tab_state("Соусы", True)
    wait_for_tab_state("Булки", False)
    wait_for_tab_state("Начинки", False)
    print("✅ Переход на «Соусы» проверен.")

    filling_tab = get_tab_by_text("Начинки")
    filling_tab.click()
    wait_for_tab_state("Начинки", True)
    wait_for_tab_state("Булки", False)
    wait_for_tab_state("Соусы", False)
    print("✅ Переход на «Начинки» проверен.")

    bun_tab = get_tab_by_text("Булки")
    bun_tab.click()
    wait_for_tab_state("Булки", True)
    wait_for_tab_state("Соусы", False)
    wait_for_tab_state("Начинки", False)
    print("✅ Возврат на «Булки» проверен.")


# --- ТЕСТ ДЛЯ CHROME ---
def test_burger_tabs_navigation_chrome():
    driver = None
    try:
        options = ChromeOptions()
        # Если нужно максимизировать окно — оставляем. Если нет — можно убрать эту строку.
        options.add_argument("--start-maximized")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        _run_burger_tabs_logic(driver)
        print("✅ Chrome OK")
    except Exception as e:
        pytest.fail(f"Chrome упал: {str(e)}")
    finally:
        if driver:
            driver.quit()


# --- ТЕСТ ДЛЯ FIREFOX ---
def test_burger_tabs_navigation_firefox():
    driver = None
    try:
        options = FirefoxOptions()
        # Никаких лишних аргументов. Если Firefox откроется узким — это не сломает логику с табами.
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

        _run_burger_tabs_logic(driver)
        print("✅ Firefox OK")
    except Exception as e:
        pytest.fail(f"Firefox упал: {str(e)}")
    finally:
        if driver:
            driver.quit()
