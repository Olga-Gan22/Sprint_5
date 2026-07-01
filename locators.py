from selenium.webdriver.common.by import By

# --- ГЛАВНАЯ СТРАНИЦА ---
BTN_LOGIN_MAIN = (
    By.XPATH,
    "//button[contains(text(), 'Войти в аккаунт')] | //a[contains(text(), 'Войти в аккаунт')]"
)

BTN_ORDER_MAIN = (
    By.XPATH,
    "//button[contains(text(), 'Оформить заказ')] | //a[contains(text(), 'Оформить заказ')]"
)

# --- СТРАНИЦА ВХОДА (/login) ---
INPUT_EMAIL = (
    By.CSS_SELECTOR,
    "input[name='name'], input[type='text'][placeholder*='email'], input[placeholder*='Email']"
)

INPUT_PASSWORD = (
    By.CSS_SELECTOR,
    "input[name='Пароль'], input[type='password'], input[placeholder*='пароль']"
)

BTN_SUBMIT_LOGIN = (
    By.XPATH,
    "//button[contains(text(), 'Войти')]"
)

LINK_REGISTER_FROM_LOGIN = (
    By.XPATH,
    "//a[contains(@href, '/register') and contains(text(), 'Зарегистрироваться')]"
)

LINK_FORGOT_PASSWORD_FROM_LOGIN = (
    By.XPATH,
    "//a[contains(@href, '/forgot-password') and contains(text(), 'Восстановить пароль')]"
)

# --- СТРАНИЦА РЕГИСТРАЦИИ (/register) ---
INPUT_REG_NAME = (
    By.XPATH,
    "//label[contains(text(), 'Имя')]/following::input[1]"
)

INPUT_REG_EMAIL = (
    By.XPATH,
    "//label[contains(text(), 'Email')]/following::input[1]"
)

INPUT_REG_PASSWORD = (
    By.CSS_SELECTOR,
    "input[name='Пароль']"
)

ERROR_PASSWORD_INVALID = (
    By.CSS_SELECTOR,
    "p.input__error"
)

ERROR_PASSWORD_INVALID_TEXT = (
    By.XPATH,
    "//p[contains(text(), 'Некорректный пароль')]"
)

BTN_REGISTER_SUBMIT = (
    By.XPATH,
    "//button[contains(text(), 'Зарегистрироваться')]"
)

LINK_LOGIN_FROM_REGISTER = (
    By.XPATH,
    "//a[contains(@href, '/login') and contains(text(), 'Войти')]"
)

# --- ЛИЧНЫЙ КАБИНЕТ (шапка) ---
LINK_HEADER_ACCOUNT = (
    By.XPATH,
    "//a[.//p[contains(text(), 'Личный Кабинет')]]"
)

LINK_HEADER_PERSONAL_CABINET_NOT_LOGGED_IN = (
    By.XPATH,
    "//a[contains(., 'Личный Кабинет')]"
)

# --- ПРОФИЛЬ (/account/profile) ---
BTN_LOGOUT = (
    By.XPATH,
    "//button[contains(@class, 'Account_button__') and contains(text(), 'Выход')]"
)

# --- ВОССТАНОВЛЕНИЕ ПАРОЛЯ ---
LINK_LOGIN_FROM_FORGOT_PASSWORD = (
    By.XPATH,
    "//a[contains(@href, '/login') and contains(text(), 'Войти')]"
)

# --- КОНСТРУКТОР И ШАПКА ---
LINK_CONSTRUCTOR = (
    By.CSS_SELECTOR, 
    ".AppHeader_header__link__3D_hX"
)

LINK_LOGO = (
    By.CSS_SELECTOR, 
    ".AppHeader_header__logo__2D0X2 a"
)

TAB_BUNS = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Булки']/parent::div"
)

TAB_SAUCES = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Соусы']/parent::div"
)

TAB_FILLINGS = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab__1SPyG')]//span[normalize-space()='Начинки']/parent::div"
)

# --- ВСПОМОГАТЕЛЬНЫЕ (для стабильности тестов) ---
MODAL_OVERLAY = (
    By.CSS_SELECTOR,
    "div.Modal_modal_overlay__x2ZCr"
)

ACTIVE_CLASS = "tab_tab_type_current__2BEPc"