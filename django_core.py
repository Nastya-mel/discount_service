import requests

# 1. Модели Django (Имитация базы данных)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self, customer_level):
        self.products = []
        self.customer_level = customer_level # Standard, Silver или Gold

    def add_product(self, product):
        self.products.append(product)

    def get_total_price(self):
        # Считаем общую сумму товаров
        return sum(p.price for p in self.products)

# 2. Функция оформления заказа (Интеграция с Flask)
def checkout(cart):
    base_price = cart.get_total_price()
    print(f"--- КЛИЕНТ: {cart.customer_level} ---")
    print(f"Базовая сумма корзины: {base_price} руб.")

    # Формируем JSON для отправки во Flask
    data_to_send = {
        "level": cart.customer_level,
        "total_price": base_price
    }
    
    print("Отправка API-запроса в сервис скидок (Flask)...")
    # Отправляем POST-запрос
    response = requests.post('http://127.0.0.1:5000/calculate_discount', json=data_to_send)
    
    # Получаем финальную цену
    final_price = response.json().get('final_price')
    print(f"ИТОГО к оплате со скидкой: {final_price} руб.\n")

# 3. Тестирование работы
if __name__ == '__main__':
    # Сценарий 1: Обычный клиент
    cart1 = Cart(customer_level='Standard')
    cart1.add_product(Product("Футболка", 1000))
    cart1.add_product(Product("Джинсы", 2000))
    checkout(cart1)

    # Сценарий 2: Серебряный клиент
    cart2 = Cart(customer_level='Silver')
    cart2.add_product(Product("Кроссовки", 4000))
    checkout(cart2)

    # Сценарий 3: Золотой клиент
    cart3 = Cart(customer_level='Gold')
    cart3.add_product(Product("Телефон", 30000))
    checkout(cart3)