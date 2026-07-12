
sales_data = [
    {"product": "Смартфон", "category": "Електроніка", "quantity": 1, "price": 15000},
    {"product": "Книга 'Python для всіх'", "category": "Книги", "quantity": 2, "price": 700},
    {"product": "Навушники", "category": "Електроніка", "quantity": 2, "price": 2500},
    {"product": "Чайник", "category": "Побутова техніка", "quantity": 1, "price": 1200},
    {"product": "Книга 'Алгоритми'", "category": "Книги", "quantity": 1, "price": 900},
    {"product": "Ноутбук", "category": "Електроніка", "quantity": 1, "price": 32000},
    {"product": "Пилосос", "category": "Побутова техніка", "quantity": 2, "price": 13500}
]
category_report = {}
for sale in sales_data:
    if sale["category"] not in category_report:
        category_report[sale["category"]] = {'total_revenue': 0, 'total_items_sold': 0}

    revenue = sale["quantity"] * sale["price"]
    category_report[sale["category"]]['total_revenue'] += revenue
    category_report[sale["category"]]['total_items_sold'] += sale["quantity"]
print(category_report)


