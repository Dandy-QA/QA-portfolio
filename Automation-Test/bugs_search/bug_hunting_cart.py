from playwright.sync_api import sync_playwright

print("🚀 Ищем баг с картинками у problem_user...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(15000)

    # Логинимся под problem_user
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "problem_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")

    # Получаем ссылки на картинки всех товаров
    images = page.locator(".inventory_item_img img").all()
    
    # Берем ссылку (src) у первой картинки
    first_img_src = images[0].get_attribute("src")
    print(f"Ссылка на 1-ю картинку: {first_img_src}")

    # Проверяем, совпадает ли ссылка у следующих картинок с первой
    for i, img in enumerate(images[1:], start=2):
        current_src = img.get_attribute("src")
        
        # Если ссылки одинаковые, значит, это баг (все картинки одинаковые)
        assert current_src != first_img_src, f"❌ БАГ НАЙДЕН: Картинка №{i} такая же, как первая! Все картинки одинаковые."
    
    print("✅ Тест пройден: Все картинки разные (баг не найден).")

    browser.close()
