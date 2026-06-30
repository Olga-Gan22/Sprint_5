# Sprint_5/locators.py
from selenium.webdriver.common.by import By

LOCATORS = {
  
    # --- ГЛАВНАЯ СТРАНИЦА ---
    "btn_login_main": (
        By.XPATH,
        "//button[contains(text(), 'Войти в аккаунт')] | //a[contains(text(), 'Войти в аккаунт')]"
    ),
    "btn_order_main": (
        By.XPATH,
        "//button[contains(text(), 'Оформить заказ')] | //a[contains(text(), 'Оформить заказ')]"
    ),

    # --- СТРАНИЦА ВХОДА (/login) ---
    # Учитываем name="name" для email и name="Пароль" для пароля из твоего HTML
    "input_email": (
        By.CSS_SELECTOR,
        "input[name='name'], input[type='text'][placeholder*='email'], input[placeholder*='Email']"
    ),
    "input_password": (
        By.CSS_SELECTOR,
        "input[name='Пароль'], input[type='password'], input[placeholder*='пароль']"
    ),
    "btn_submit_login": (
        By.XPATH,
        "//button[contains(text(), 'Войти')]"
    ),

 # Ссылка «Зарегистрироваться» под формой входа
    "link_register_from_login": (
        By.XPATH,
        "//a[contains(@href, '/register') and contains(text(), 'Зарегистрироваться')]"
    ),
# --- СТРАНИЦА РЕГИСТРАЦИИ (/register) ---
    "input_reg_name": (
        By.XPATH,
        "//label[contains(text(), 'Имя')]/following::input[1]"
    ),
    "input_reg_email": (
        By.XPATH,
        "//label[contains(text(), 'Email')]/following::input[1]"
    ),
    "input_reg_password": (
        By.CSS_SELECTOR,
        "input[name='Пароль']"
    ),

    # Основной локатор ошибки
    "error_password_invalid": (
        By.CSS_SELECTOR,
        "p.input__error"
    ),
    # Запасной локатор по тексту
    "error_password_invalid_text": (
        By.XPATH,
        "//p[contains(text(), 'Некорректный пароль')]"
    ),

    "btn_register_submit": (
        By.XPATH,
        "//button[contains(text(), 'Зарегистрироваться')]"
    ),
    #для кнопки Войти в форме регистрации
    "link_login_from_register": (
        By.XPATH,
        "//a[contains(@href, '/login') and contains(text(), 'Войти')]"
    ),

    # Кнопка «Восстановить пароль» на странице входа
    "link_forgot_password_from_login": (
        By.XPATH,
        "//a[contains(@href, '/forgot-password') and contains(text(), 'Восстановить пароль')]"
    ),

    # --- ЛИЧНЫЙ КАБИНЕТ (шапка) ---
    #Пользователь авторизован
    "link_header_account": (
        By.XPATH,
        "//a[.//p[contains(text(), 'Личный Кабинет')]]"
    ),

    # --- ПРОФИЛЬ (/account/profile) ---
    "btn_logout": (
        By.XPATH,
        "//button[contains(@class, 'Account_button__') and contains(text(), 'Выход')]"
    ),

   # Это исключает попадание на кнопку «Конструктор»
    "link_header_personal_cabinet_not_logged_in": (
        By.XPATH,
        "//a[contains(., 'Личный Кабинет')]"
    ),

    # --- ВОССТАНОВИТЬ ПАРОЛЬ ---
    "link_login_from_forgot_password": (
        By.XPATH,
        "//a[contains(@href, '/login') and contains(text(), 'Войти')]"
    ),

     # Кнопка «Конструктор» из твоего HTML
    "link_constructor": (
        By.CSS_SELECTOR, 
        ".AppHeader_header__link__3D_hX"
    ),
    
    # Логотип (ссылка внутри div логотипа)
    "link_logo": (
        By.CSS_SELECTOR, 
        ".AppHeader_header__logo__2D0X2 a"
    ),

    # Вкладки конструктора (по тексту)
    "tab_buns": ("xpath", "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Булки']/parent::div"),
    "tab_sauces": ("xpath", "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Соусы']/parent::div"),
    "tab_fillings": ("xpath", "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Начинки']/parent::div")
}
