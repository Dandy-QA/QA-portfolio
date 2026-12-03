from playwright.sync_api import sync_playwright

def login_and_add_item(page):
    """Подготовка: логин и добавление товара"""
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")
    page.click("#add-to-cart-sauce-labs-backpack")
    page.click(".shopping_cart_link")
    page.wait_for_selector(".cart_list")

print("🚀 Запускаем ПОЛНЫЙ цикл тестов Checkout...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(15000)

    # --- БЛОК 1: ВАЛИДАЦИЯ ПОЛЕЙ ---
    print("\n--- ТЕСТ 1: Все поля пустые (First Name is required) ---")
    login_and_add_item(page)
    page.click("#checkout")
    page.wait_for_selector("#first-name")
    page.click("#continue") # Жмем, ничего не заполняя
    error = page.locator("h3[data-test='error']")
    assert "First Name is required" in error.inner_text()
    print("✅ Пройден.")

    print("\n--- ТЕСТ 2: Заполнено только First Name (Last Name is required) ---")
    page.fill("#first-name", "Ivan")
    page.click("#continue")
    assert "Last Name is required" in error.inner_text()
    print("✅ Пройден.")

    print("\n--- ТЕСТ 3: Заполнено First и Last Name (Postal Code is required) ---")
    page.fill("#last-name", "Ivanov")
    page.click("#continue")
    assert "Postal Code is required" in error.inner_text()
    print("✅ Пройден.")

    # --- БЛОК 2: УСПЕШНОЕ ОФОРМЛЕНИЕ ---
    print("\n--- ТЕСТ 4: Успешное оформление (Happy Path) ---")
    page.fill("#postal-code", "123456")
    page.click("#continue")
    
    # Проверяем страницу обзора
    page.wait_for_selector(".checkout_summary_container")
    assert page.locator(".summary_total_label").is_visible()
    print("✅ Переход на страницу обзора, итоговая сумма видна.")

    # Завершаем
    page.click("#finish")
    page.wait_for_selector(".checkout_complete_container")
    assert "Thank you for your order!" in page.locator(".complete-header").inner_text()
    print("✅ Заказ оформлен, страница 'Thank you for your order!' отображается.")

    # --- БЛОК 3: ПРОВЕРКИ ПОСЛЕ ЗАКАЗА ---
    print("\n--- ТЕСТ 5: Корзина очищается после оформления ---")
    # Проверяем, что счетчик корзины исчез (или показывает 0)
    cart_badge = page.locator(".shopping_cart_badge")
    assert not cart_badge.is_visible(), "Счетчик корзины не исчез!"
    print("✅ Корзина пуста.")

    print("\n--- ТЕСТ 6: Кнопка Back Home возвращает в каталог ---")
    page.click("#back-to-products")
    page.wait_for_selector(".inventory_list")
    print("✅ Возврат в каталог выполнен.")

    # --- БЛОК 4: КНОПКА ОТМЕНЫ ---
    print("\n--- ТЕСТ 7: Кнопка Cancel отменяет оформление ---")
    login_and_add_item(page)
    page.click("#checkout")
    page.wait_for_selector("#first-name")
    page.click("#cancel") # Жмем отмену
    page.wait_for_selector(".cart_list") # Должны вернуться в корзину
    print("✅ Кнопка Cancel вернула в корзину.")

    print("\n🎉 ПОЛНЫЙ ЦИКЛ ТЕСТОВ CHECKOUT УСПЕШНО ЗАВЕРШЕН! 🎉")
    browser.close()
