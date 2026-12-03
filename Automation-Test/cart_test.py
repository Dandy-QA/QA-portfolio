from playwright.sync_api import sync_playwright

def login(page):
    """Наша функция логина (чтобы не писать заново)"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")

# --- ЗАПУСК ТЕСТОВ КОРЗИНЫ ---
print("🚀 Запускаем тесты корзины...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(15000)

    # Заходим на сайт
    login(page)

    # --- ТЕСТ 1: Добавление товара и проверка счетчика ---
    print("\n--- ТЕСТ 1: Добавление товара в корзину ---")
    page.click("#add-to-cart-sauce-labs-backpack") # Добавляем рюкзак
    page.click("#add-to-cart-sauce-labs-bike-light") # Добавляем велосипед
    
    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.inner_text() == "2", f"Ожидали 2 товара, а счетчик показывает {cart_badge.inner_text()}"
    print("✅ Тест 1 пройден: Счетчик корзины показывает 2.")

    # --- ТЕСТ 2: Переход в корзину и проверка товаров ---
    print("\n--- ТЕСТ 2: Переход в корзину ---")
    page.click(".shopping_cart_link") # Кликаем на иконку корзины
    page.wait_for_selector(".cart_list") # Ждем загрузки списка
    
    # Проверяем, что в корзине 2 товара
    items = page.locator(".cart_item").all()
    assert len(items) == 2, f"В корзине ожидали 2 товара, а нашли {len(items)}"
    print("✅ Тест 2 пройден: В корзине отображаются 2 товара.")

    # --- ТЕСТ 3: Удаление товара из корзины ---
    print("\n--- ТЕСТ 3: Удаление товара из корзины ---")
    # Нажимаем Remove у рюкзака (первый товар)
    page.click("#remove-sauce-labs-backpack")
    
    # Проверяем, что остался 1 товар и счетчик изменился
    items_after = page.locator(".cart_item").all()
    assert len(items_after) == 1, f"После удаления ожидали 1 товар, а нашли {len(items_after)}"
    
    cart_badge_after = page.locator(".shopping_cart_badge")
    assert cart_badge_after.inner_text() == "1", "Счетчик не обновился после удаления!"
    print("✅ Тест 3 пройден: Товар удален, счетчик показывает 1.")

    # --- ТЕСТ 4: Кнопка Continue Shopping ---
    print("\n--- ТЕСТ 4: Кнопка Continue Shopping ---")
    page.click("#continue-shopping")
    page.wait_for_selector(".inventory_list")
    print("✅ Тест 4 пройден: Кнопка возвращает в каталог.")

    print("\n🎉 ВСЕ ТЕСТЫ КОРЗИНЫ УСПЕШНО ЗАВЕРШЕНЫ! 🎉")
    browser.close()
