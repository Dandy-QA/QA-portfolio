from playwright.sync_api import sync_playwright

def test_problem_user_bug():
    print("🚀 Запускаем тест на поиск бага (problem_user)...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_default_timeout(15000)

        # Логинимся под проблемным пользователем
        page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
        page.fill("#user-name", "problem_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        page.wait_for_selector(".inventory_list")

        # Выбираем сортировку по цене (дешевые сначала)
        page.select_option(".product_sort_container", "lohi")
        page.wait_for_timeout(1000) # Ждем, пока список обновится

        # Собираем все цены со страницы
        prices = page.locator(".inventory_item_price").all_inner_texts()
        prices_float = [float(p.replace("$", "")) for p in prices]

        # ГЛАВНАЯ ПРОВЕРКА:
        # Если цены идут по порядку, assert пройдет (тест зеленый).
        # Если цены НЕ по порядку (баг), assert упадет (тест красный).
        assert prices_float == sorted(prices_float), f"❌ БАГ НАЙДЕН! Цены не отсортированы: {prices_float}"

        print("✅ Тест пройден: баг не найден (или сайт починили).")
        browser.close()

test_problem_user_bug()
