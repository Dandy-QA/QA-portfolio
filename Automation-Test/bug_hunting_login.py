from playwright.sync_api import sync_playwright

print("🚀 Запускаем тесты безопасности и блокировки...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(15000)

    # ==========================================
    # ТЕСТ 1: Проверка блокировки (locked_out_user)
    # ==========================================
    print("\n--- ТЕСТ 1: Проверка заблокированного пользователя ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    
    # Пытаемся войти под заблокированным юзером
    page.fill("#user-name", "locked_out_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    
    page.wait_for_selector("h3[data-test='error']")
    error_text = page.locator("h3[data-test='error']").inner_text()
    
    if "locked out" in error_text:
        print(f"✅ Тест 1 пройден: Пользователь заблокирован, система выдала ошибку: '{error_text}'")
    else:
        print(f"❌ БАГ: Ожидали сообщение о блокировке, но получили: '{error_text}'")

    # ==========================================
    # ТЕСТ 2: SQL-инъекция в поле Password
    # ==========================================
    print("\n--- ТЕСТ 2: SQL-инъекция в поле Password ---")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    
    # Вводим валидный логин, но в пароль пихаем SQL
    page.fill("#user-name", "standard_user")
    page.fill("#password", "' OR '1'='1") # SQL-инъекция
    page.click("#login-button")
    
    page.wait_for_timeout(2000) # Ждем реакции сайта
    
    # Проверяем, пустил ли нас сайт (появилась ли иконка корзины или каталог)
    if page.locator(".inventory_list").is_visible():
        print("❌ КРИТИЧЕСКИЙ БАГ НАЙДЕН: SQL-инъекция в поле Password обошла авторизацию! Сайт пустил внутрь с неверным паролем.")
    else:
        # Если не пустил, значит либо ошибка, либо нас перекинуло обратно
        error_box = page.locator("h3[data-test='error']")
        if error_box.is_visible():
             print(f"✅ Тест 2 пройден: SQL-инъекция заблокирована. Ошибка: '{error_box.inner_text()}'")
        else:
             print("✅ Тест 2 пройден: Сайт не пустил внутрь (без явной ошибки).")

    print("\n🏁 Завершение работы скрипта.")
    browser.close()
