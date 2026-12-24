import json

class Order:
    def __init__(self, order_id, restaurant_name, amount,
                 delivery_time_minutes, is_delivered):
        self.order_id = order_id
        self.restaurant_name = restaurant_name
        self.amount = amount
        self.delivery_time_minutes = delivery_time_minutes
        self.is_delivered = is_delivered

    def to_dict(self):
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


def save_orders(orders):
    try:
        with open("orders.json", "w") as file:
            json.dump([o.to_dict() for o in orders], file, indent=4)
    except Exception as e:
        print("Error:", e)
    finally:
        print("Operation complete")


def load_orders():
    try:
        with open("orders.json", "r") as file:
            data = json.load(file)
            return [Order.from_dict(o) for o in data]
    except FileNotFoundError:
        return []
    except Exception as e:
        print("Error:", e)
        return []
    finally:
        print("Operation complete")


orders = [
    Order(1, "Pizza Hut", 500, 30, True),
    Order(2, "Dominos", 800, 40, False)
]

save_orders(orders)
loaded_orders = load_orders()

for order in loaded_orders:
    print(order.to_dict())