from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators import (
    TAB_BUNS,
    TAB_SAUCES,
    TAB_FILLINGS,
    ACTIVE_CLASS,         
)

from data import BASE_URL


class TestBurgerTabsNavigation:

    @staticmethod
    def _wait_for_tab_state(driver, wait, locator, expected_active: bool, tab_name: str):
        tab = wait.until(EC.element_to_be_clickable(locator))

        def condition(d):
            classes = tab.get_attribute("class") or ""
            is_active = ACTIVE_CLASS in classes
            return is_active == expected_active

        wait.until(condition)

        # Если wait.until выбросил TimeoutException — тест упадёт сам по себе.
        # Но если вдруг логика дальше требует явного контроля, можно оставить assert:
        final_classes = tab.get_attribute("class") or ""
        final_is_active = ACTIVE_CLASS in final_classes
        assert final_is_active == expected_active, (
            f"Неверное состояние вкладки '{tab_name}': "
            f"ожидалось active={expected_active}, но active={final_is_active}. "
            f"Классы элемента: '{final_classes}'. "
            f"Возможно, клик не сработал или интерфейс завис."
        )

    @staticmethod
    def _run_burger_tabs_logic(driver, wait):
        driver.get(BASE_URL)

        # --- ШАГ 1: Начальное состояние (по умолчанию активны «Булки») ---
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_BUNS, True, "Булки")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_SAUCES, False, "Соусы")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_FILLINGS, False, "Начинки")

        # --- ШАГ 2: Переход на «Соусы» ---
        sauce_tab = wait.until(EC.element_to_be_clickable(TAB_SAUCES))
        sauce_tab.click()

        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_SAUCES, True, "Соусы")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_BUNS, False, "Булки")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_FILLINGS, False, "Начинки")

        # --- ШАГ 3: Переход на «Начинки» ---
        filling_tab = wait.until(EC.element_to_be_clickable(TAB_FILLINGS))
        filling_tab.click()

        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_FILLINGS, True, "Начинки")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_BUNS, False, "Булки")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_SAUCES, False, "Соусы")

        # --- ШАГ 4: Возврат на «Булки» ---
        bun_tab = wait.until(EC.element_to_be_clickable(TAB_BUNS))
        bun_tab.click()

        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_BUNS, True, "Булки")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_SAUCES, False, "Соусы")
        TestBurgerTabsNavigation._wait_for_tab_state(driver, wait, TAB_FILLINGS, False, "Начинки")

        assert BASE_URL in driver.current_url, (
            f"Ожидался URL, содержащий {BASE_URL}, но текущий URL: {driver.current_url}"
        )

    def test_burger_tabs_chrome(self, chrome_driver):
        driver = chrome_driver
        wait = WebDriverWait(driver, 15)
        self._run_burger_tabs_logic(driver, wait)

    def test_burger_tabs_firefox(self, firefox_driver):
        driver = firefox_driver
        wait = WebDriverWait(driver, 15)
        self._run_burger_tabs_logic(driver, wait)
