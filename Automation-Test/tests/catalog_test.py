from playwright.sync_api import sync_playwright

def login(page):
    """Наша функция логина (чтобы не писать заново)"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")

# --- ЗАПУСК ТЕСТОВ КАТАЛОГА ---
print("🚀 Запускаем тесты каталога...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(15000) # Даем время на загрузку

    # Заходим на сайт
    login(page)

    # --- ТЕСТ 1: Все товары отображаются ---
    print("\n--- ТЕСТ 1: Проверка количества товаров ---")
    items = page.locator(".inventory_item").all()
    assert len(items) == 6, f"Ожидали 6 товаров, а нашли {len(items)}"
    print("✅ Тест 1 пройден: Найдено ровно 6 товаров.")

    # --- ТЕСТ 2: У каждого товара есть картинка и цена ---
    print("\n--- ТЕСТ 2: Проверка картинок и цен ---")
    images = page.locator(".inventory_item_img img").all()
    prices = page.locator(".inventory_item_price").all()
    
    # Проверяем, что картинок и цен столько же, сколько товаров
    assert len(images) == 6, f"Ожидали 6 картинок, а нашли {len(images)}"
    assert len(prices) == 6, f"Ожидали 6 цен, а нашли {len(prices)}"
    print("✅ Тест 2 пройден: У всех товаров есть картинки и цены.")

    # --- ТЕСТ 3: Сортировка по цене (low to high) ---
    print("\n--- ТЕСТ 3: Сортировка по цене (дешевые сначала) ---")
    page.select_option(".product_sort_container", "lohi") # lohi = low to high
    page.wait_for_timeout(1000)
    
    prices_text = page.locator(".inventory_item_price").all_inner_texts()
    prices_float = [float(p.replace("$", "")) for p in prices_text]
    
    assert prices_float == sorted(prices_float), f"Сортировка сломана! Цены: {prices_float}"
    print("✅ Тест 3 пройден: Цены отсортированы корректно.")

    # --- ТЕСТ 4: Добавление в корзину ---
    print("\n--- ТЕСТ 4: Добавление товара в корзину ---")
    page.click("#add-to-cart-sauce-labs-backpack")
    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.inner_text() == "1", "Счетчик корзины не обновился!"
    print("✅ Тест 4 пройден: Товар добавлен, счетчик показывает 1.")

    # --- ТЕСТ 5: Клик по картинке открывает карточку ---
    print("\n--- ТЕСТ 5: Переход в карточку товара ---")
    page.click(".inventory_item_img img") # Кликаем по первой картинке
    page.wait_for_selector(".inventory_details_name")
    item_name = page.locator(".inventory_details_name").inner_text()
    print(f"✅ Тест 5 пройден: Открылась карточка товара '{item_name}'.")

    print("\n🎉 ВСЕ ТЕСТЫ КАТАЛОГА УСПЕШНО ЗАВЕРШЕНЫ! 🎉")
    browser.close()
