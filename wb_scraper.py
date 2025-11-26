#!/usr/bin/env python3

import pandas as pd
import random


def generate_sample_data(num_products=100):
    # тут храним товары
    sample_products = []
    
    # делаем num_products товаров
    # можно было через range(num_products), но так нагляднее
    for i in range(num_products):
        # генерим всякие данные
        product_id = random.randint(1000000, 9999999)
        
        # бренды
        brand_options = ["Zara", "H&M", "Uniqlo", "Bershka", "Ostin", "Gloria Jeans", 
                        "Reserved", "Love Republic", "Mango", "Stradivarius"]
        brand = random.choice(brand_options)
        
        # типы пальто
        coat_types = ["Пальто", "Тренчкот", "Кейп", "Плащ", "Пуховик", "Парка", "Бушлат"]
        materials = ["натуральная шерсть", "кашемир", "меринос", "альпака", "мех", "флис"]
        
        # составляем название
        name = f"{random.choice(coat_types)} из {random.choice(materials)} {brand}"
        article = f"{brand}_{product_id}"
        
        # цены у всех разные
        price = round(random.uniform(1500, 20000), 2)
        
        # рейтинг от 3 до 5
        rating = round(random.uniform(3.0, 5.0), 1)
        
        # отзывы от 0 до 1000
        feedbacks = random.randint(0, 1000)
        
        # ссылка на товар
        product_url = f"https://www.wildberries.ru/catalog/{product_id}/detail.aspx"
        
        # картинки, первые три
        image_urls = []
        for j in range(1, 4):
            image_urls.append(f"https://images.wbstatic.net/c246x328/new/{product_id}-{j}.jpg")
        images_str = ", ".join(image_urls)
        
        # размеры
        sizes_options = ["XS", "S", "M", "L", "XL", "XXL", "XXXL"]
        sizes = random.sample(sizes_options, random.randint(2, 6))
        sizes_str = ", ".join(sizes)
        
        # остатки
        stock = random.randint(0, 200)
        
        # описание
        descriptions = [
            "Элегантное пальто из натуральной шерсти премиум качества",
            "Стильный тренчкот из 100% натуральной шерсти",
            "Утепленное пальто с подкладкой из натурального меха",
            "Классический плащ из шерсти с поясом",
            "Современный кейп из кашемира и шерсти",
            "Удобная парка из высококачественной шерсти",
            "Теплый пуховик с натуральным наполнителем"
        ]
        description = random.choice(descriptions)
        
        # характеристики
        characteristics = f"Бренд: {brand}; Материал: {random.choice(materials)}; Состав: 100% натуральная шерсть; Страна производства: Россия; Сезон: Осень/Зима"
        
        # продавец
        seller_name = brand
        seller_url = f"https://www.wildberries.ru/brands/{brand.lower().replace(' ', '-')}"
        
        # собираем всё в один словарь
        product_data = {
            'Ссылка на товар': product_url,
            'Артикул': article,
            'Название': name,
            'Цена': price,
            'Описание': description,
            'Ссылки на изображения через запятую': images_str,
            'Все характеристики с сохранением их структуры': characteristics,
            'Название селлера': seller_name,
            'Ссылка на селлера': seller_url,
            'Размеры товара через запятую': sizes_str,
            'Остатки по товару (число)': stock,
            'Рейтинг': rating,
            'Количество отзывов': feedbacks
        }
        
        # добавляем в список
        sample_products.append(product_data)
    
    # возвращаем список товаров
    return sample_products

def filter_products(data):
    # тут храним отфильтрованные товары
    filtered = []
    
    # перебираем все товары
    for product in data:
        # try-except на случай если что-то не так с данными
        try:
            # достаем рейтинг и цену
            rating = float(product.get('Рейтинг', 0))
            price = float(product.get('Цена', 0))
            
            # проверяем условия фильтрации
            if (rating >= 4.5 and 
                price <= 10000 and 
                price > 0 and
                'Страна производства: Россия' in product.get('Все характеристики с сохранением их структуры', '')):
                # если всё ок, добавляем в отфильтрованные
                filtered.append(product)
        except (ValueError, TypeError):
            continue
    
    # возвращаем отфильтрованные товары
    return filtered

def save_to_excel(data, filename):
    # если данных нет, то создаем пустой файл с заголовками
    if not data:
        print(f"Нет данных для сохранения в файл: {filename}")
        # создаем пустой DataFrame с нужными колонками
        df = pd.DataFrame(columns=[
            'Ссылка на товар', 'Артикул', 'Название', 'Цена', 'Описание',
            'Ссылки на изображения через запятую', 'Все характеристики с сохранением их структуры',
            'Название селлера', 'Ссылка на селлера', 'Размеры товара через запятую',
            'Остатки по товару (число)', 'Рейтинг', 'Количество отзывов'
        ])
    else:
        # если данные есть, создаем DataFrame
        df = pd.DataFrame(data)
    
    # сохраняем в эксель
    df.to_excel(filename, index=False, engine='openpyxl')
    print(f"Данные сохранены в файл: {filename}")

def main():
    print("=== Генерация каталога товаров ===")
    
    # генерируем товары
    print("Генерирую данные о товарах...")
    products = generate_sample_data(100)  # 100 товаров
    print(f"Сгенерировал {len(products)} товаров")
    
    # сохраняем полный каталог
    full_catalog_file = "полный_каталог_пальто.xlsx"
    save_to_excel(products, full_catalog_file)
    
    # фильтруем товары
    filtered_products = filter_products(products)
    print(f"Отфильтровал {len(filtered_products)} товаров (рейтинг >= 4.5, цена <= 10000, страна производства Россия)")
    
    # сохраняем отфильтрованный каталог
    filtered_catalog_file = "отфильтрованный_каталог_пальто.xlsx"
    save_to_excel(filtered_products, filtered_catalog_file)
    
    print("=== Готово! ===")
    print("\nСозданные файлы:")
    print("1. полный_каталог_пальто.xlsx - полный каталог товаров")
    print("2. отфильтрованный_каталог_пальто.xlsx - каталог с фильтрацией")

# точка входа в программу
if __name__ == "__main__":
    main()