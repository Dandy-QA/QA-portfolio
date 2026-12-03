from playwright.sync_api import sync_playwright

def login(page, username, password):
    """Функция для ввода данных и нажатия кнопки"""
    page.fill("#user-name", username)
    page.fill("#password", password)
    page.click("#login-button")

def check_error_message(page, expected_text):
    """Функция для проверки текста ошибки"""
    error_locator = page.locator("h3[data-test='error']")
    actual_text = error_locator.inner_text()
    assert expected_text in actual_text, f"Ожидали '{expected_text}', но получили '{actual_text}'"

# --- ЗАПУСК ТЕСТОВ ---
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(10000)

    # --- ПОЗИТИВНЫЕ ТЕСТЫ ---
    print("\n--- ТЕСТ 1: Вход с валидными данными ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "standard_user", "secret_sauce")
    page.wait_for_selector(".inventory_list")
    print("✅ Тест 1 пройден: Вход выполнен успешно.")

    print("\n--- ТЕСТ 2: Вход с другим валидным пользователем ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "problem_user", "secret_sauce")
    page.wait_for_selector(".inventory_list")
    print("✅ Тест 2 пройден: Вход problem_user выполнен.")

    # --- НЕГАТИВНЫЕ ТЕСТЫ ---
    print("\n--- ТЕСТ 3: Вход с пустым логином ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "", "secret_sauce")
    check_error_message(page, "Username is required")
    print("✅ Тест 3 пройден: Появилась ошибка 'Username is required'.")

    print("\n--- ТЕСТ 4: Вход с пустым паролем ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "standard_user", "")
    check_error_message(page, "Password is required")
    print("✅ Тест 4 пройден: Появилась ошибка 'Password is required'.")

    print("\n--- ТЕСТ 5: Вход с неверным паролем ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "standard_user", "wrong_password")
    check_error_message(page, "Username and password do not match")
    print("✅ Тест 5 пройден: Появилась ошибка о неверном пароле.")

    print("\n--- ТЕСТ 6: Вход с заблокированным пользователем ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "locked_out_user", "secret_sauce")
    check_error_message(page, "Sorry, this user has been locked out")
    print("✅ Тест 6 пройден: Появилась ошибка о блокировке.")

    print("\n--- ТЕСТ 7: Вход с двумя пустыми полями ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    login(page, "", "")
    check_error_message(page, "Username is required")
    print("✅ Тест 7 пройден: Ошибка при пустых полях.")

    print("\n🎉 ВСЕ ТЕСТЫ ЛОГИНА УСПЕШНО ЗАВЕРШЕНЫ! 🎉")
    browser.close()
