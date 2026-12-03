from playwright.sync_api import sync_playwright

print("🚀 Запускаем тесты-ловушки для каталога...")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(60000) # Увеличили таймаут из-за интернета

    # Авторизуемся под проблемным пользователем
    print("🔐 Логинимся под problem_user...")
    page.goto("https://www.saucedemo.com/", wait_until="domcontentloaded")
    page.fill("#user-name", "problem_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    page.wait_for_selector(".inventory_list")

    # ==========================================
    # ТЕСТ 1: Поиск бага с картинками
    # ==========================================
    print("\n--- ТЕСТ 1: Проверка картинок товаров ---")
    
    # Получаем все картинки товаров
    images = page.locator(".inventory_item_img img").all()
    first_img_src = images[0].get_attribute("src")
    
    # Проверяем, совпадают ли картинки у следующих товаров с первой
    bug_found_images = False
    for i, img in enumerate(images[1:], start=2):
        current_src = img.get_attribute("src")
        if current_src == first_img_src:
            print(f"❌ БАГ НАЙДЕН: Картинка товара №{i} такая же, как у первого!")
            bug_found_images = True
            break # Нам достаточно найти один совпадающий src
            
    if not bug_found_images:
        print("✅ Тест 1 пройден: Все картинки разные.")
# ==========================================
    # ТЕСТ 2: Поиск бага с кнопкой Remove
    # ==========================================
    print("\n--- ТЕСТ 2: Проверка кнопки Remove (Add to cart) ---")
    
    # Находим карточку рюкзака (по тексту) и внутри неё ищем кнопку
    backpack_card = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    button = backpack_card.locator("button")
    
    # Кликаем
    button.click()
    page.wait_for_timeout(1000) # Ждем обновления UI
    
    # Проверяем текст кнопки
    button_text = button.inner_text()
    
    if button_text != "Remove":
        print(f"❌ БАГ НАЙДЕН: Кнопка не поменялась на 'Remove'. Текущий текст: '{button_text}'")
    else:
        print("✅ Тест 2 пройден: Кнопка поменяла текст на 'Remove'.")
        
        # Если кнопка стала Remove, проверяем, меняется ли она обратно
        button.click() # Кликаем Remove
        page.wait_for_timeout(1000)
        button_text_after = button.inner_text()
        if button_text_after != "Add to cart":
             print(f"❌ БАГ НАЙДЕН: Кнопка не вернулась в 'Add to cart'. Текущий текст: '{button_text_after}'")
        else:
             print("✅ Тест 2 полностью пройден: Кнопка работает корректно в обе стороны.")
