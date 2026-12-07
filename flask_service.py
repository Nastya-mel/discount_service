from flask import Flask, request, jsonify
from flask import Flask, request, jsonify, make_response

app = Flask(__name__)

# 1. Базовый класс (ООП)
class BaseCustomer:
    def __init__(self, total_price):
        self.total_price = total_price

    def apply_discount(self):
        return self.total_price

# 2. Дочерние классы (Полиморфизм и Принцип SOLID)
class StandardCustomer(BaseCustomer):
    def apply_discount(self):
        return self.total_price  # Скидка 0%

class SilverCustomer(BaseCustomer):
    def apply_discount(self):
        return self.total_price * 0.95  # Скидка 5%

class GoldCustomer(BaseCustomer):
    def apply_discount(self):
        return (self.total_price * 0.90) - 100  # Скидка 10% + фикс. бонус 100 руб.
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response
# 3. Создаем API, который принимает данные от Django
@app.route('/calculate_discount', methods=['POST'])
def calculate():
    data = request.json
    level = data.get('level')
    total = data.get('total_price')

    # Выбираем нужный класс в зависимости от статуса
    if level == 'Gold':
        customer = GoldCustomer(total)
    elif level == 'Silver':
        customer = SilverCustomer(total)
    else:
        customer = StandardCustomer(total)

    final_price = customer.apply_discount()

    # Отправляем ответ обратно в формате JSON
    return jsonify({"final_price": round(final_price, 2)})

if __name__ == '__main__':
    # Запускаем сервер на 5000 порту
    app.run(port=5000)