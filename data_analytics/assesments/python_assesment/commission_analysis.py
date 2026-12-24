from functools import reduce

restaurants = [
    {"id": 1, "name": "Pizza Hut", "amount": 500},
    {"id": 2, "name": "Dominos", "amount": 1200},
    {"id": 3, "name": "KFC", "amount": 800},
    {"id": 4, "name": "Subway", "amount": 2000},
    {"id": 5, "name": "Burger King", "amount": 3000},
    {"id": 6, "name": "Taco Bell", "amount": 4000}
]

def calculate_commission(amount):
    if amount <= 1000:
        return amount * 0.05
    elif amount <= 3000:
        return amount * 0.10
    else:
        return amount * 0.15

result = list(map(
    lambda r: {**r, "fee": calculate_commission(r["amount"])},
    restaurants
))

filtered = list(filter(lambda r: r["fee"] > 100, result))

total_fee = reduce(lambda total, r: total + r["fee"], filtered, 0)

print("All Restaurants:", result)
print("Filtered Restaurants:", filtered)
print("Total Commission:", total_fee)