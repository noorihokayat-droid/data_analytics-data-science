# Session - 20 : 

# Task - 1 :<p>Create 'gym_encapsulation.ipynb' and copy your Member class (name, age, plan, visits) from 'gym_members.ipynb'. Make age private as __age with get_age() and set_age(new_age), and make the setter raise ValueError unless age is 14 to 80. Test set_age with 25, 12 and 81 using try/except, printing what happens. Hint: If you missed the last session, a Member with __init__(name, age, plan) is enough.</p>
class Member:

    def __init__(self, name, age, plan):
        self.name = name
        self.__age = age
        self.plan = plan
        self.visits = []

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if 14 <= new_age <= 80:
            self.__age = new_age
        else:
            raise ValueError("Age must be between 14 and 80")


member = Member("Aarav", 20, "Monthly")

for age in [25, 12, 81]:
    try:
        member.set_age(age)
        print("Age updated:", member.get_age())
    except ValueError as e:
        print("Error:", e)

# Task - 2 : <p>Add a private __fee_due to Member, set from the plan price (Monthly 1200, Quarterly 3300, Annual 11000), with pay(amount) and balance_due(). pay() must raise ValueError for amounts of 0 or less or above the balance. A Quarterly member paying 1000 then 2300 must reach 0. Then print member.__fee_due outside the class to show the AttributeError, and print member._Member__fee_due to show name mangling.</p>
class Member:

    def __init__(self, name, age, plan):
        self.name = name
        self.__age = age
        self.plan = plan
        self.visits = []

        prices = {
            "Monthly": 1200,
            "Quarterly": 3300,
            "Annual": 11000
        }

        self.__fee_due = prices[plan]

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if 14 <= new_age <= 80:
            self.__age = new_age
        else:
            raise ValueError("Age must be between 14 and 80")

    def pay(self, amount):
        if amount <= 0 or amount > self.__fee_due:
            raise ValueError("Invalid payment amount")

        self.__fee_due -= amount

    def balance_due(self):
        return self.__fee_due


member = Member("Kabir", 22, "Quarterly")

print("Original Balance:", member.balance_due())

member.pay(1000)
print("After ₹1000:", member.balance_due())

member.pay(2300)
print("After ₹2300:", member.balance_due())

try:
    print(member.__fee_due)
except AttributeError as e:
    print("AttributeError:", e)

print("Name Mangling:", member._Member__fee_due)

# Task - 3 : <p>Finish with a class GymDesk whose only public method is renew_membership(member, months). It must hide its steps in two private methods: one that returns the amount (1200 per month for a Monthly member, 10% off for 6 or more months) and one that returns the valid-till date using datetime and timedelta of 30 days per month from 2026-04-01. Print the receipt dictionaries for 1, 3 and 6 months; 6 months must be 6480.</p>
from datetime import datetime, timedelta

class GymDesk:

    def __calculate_amount(self, member, months):
        amount = 1200 * months

        if months >= 6:
            amount = amount * 0.90

        return int(amount)

    def __valid_till(self, months):
        start_date = datetime(2026, 4, 1)

        end_date = start_date + timedelta(days=30 * months)

        return end_date.strftime("%Y-%m-%d")

    def renew_membership(self, member, months):
        if member.plan != "Monthly":
            raise ValueError("This renewal is for Monthly members")

        if months <= 0:
            raise ValueError("Months must be positive")

        return {
            "name": member.name,
            "months": months,
            "amount": self.__calculate_amount(member, months),
            "valid_till": self.__valid_till(months)
        }


monthly_member = Member("Aarav", 25, "Monthly")

desk = GymDesk()

print(desk.renew_membership(monthly_member, 1))
print(desk.renew_membership(monthly_member, 3))
print(desk.renew_membership(monthly_member, 6))