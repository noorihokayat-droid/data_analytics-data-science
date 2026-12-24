# session - 22 :

# Task - 1 : Create 'gym_inheritance.ipynb' with a base class Member (name, age) whose monthly_fee() returns 1200 and describe() returns a text line. Add subclasses StudentMember and PremiumMember using single inheritance and super().__init__(); PremiumMember also takes trainer_name. Create one object of each and print describe() for all three to show the inherited method works without rewriting it.</p>
class Member:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def monthly_fee(self):
        return 1200

    def describe(self):
        return f"Name: {self.name}, Age: {self.age}"


class StudentMember(Member):

    def __init__(self, name, age):
        super().__init__(name, age)

    def monthly_fee(self):
        return super().monthly_fee() * 0.8


class PremiumMember(Member):

    def __init__(self, name, age, trainer_name):
        super().__init__(name, age)
        self.trainer_name = trainer_name

    def monthly_fee(self):
        return super().monthly_fee() + 800


m1 = Member("Aarav", 25)
m2 = StudentMember("Diya", 19)
m3 = PremiumMember("Kabir", 30, "Rahul")

print(m1.describe())
print(m2.describe())
print(m3.describe())

# Task - 2 : Override monthly_fee() so StudentMember pays 20% less (960) and PremiumMember pays 800 more (2000). Put one Member, one StudentMember and one PremiumMember in a list and call monthly_fee() on each in a loop, printing type(m).__name__ with each fee. Hint: Call super().monthly_fee() inside PremiumMember so the base fee is reused.</p>
members = [m1, m2, m3]

for m in members:
    print(type(m).__name__, m.monthly_fee())


# Task - 3 : Finish with total_monthly_income(members) that sums monthly_fee() over any list of members. Build 8 members (3 Member, 3 StudentMember, 2 PremiumMember); it must return 10480. Use isinstance() to count the students (3) and print a final table of class name, count and income per class. Run Restart & Run All and submit.</p>
def total_monthly_income(members):
    return sum(m.monthly_fee() for m in members)


all_members = [
    Member("Aarav", 25),
    Member("Meera", 28),
    Member("Neel", 32),

    StudentMember("Diya", 19),
    StudentMember("Riya", 20),
    StudentMember("Isha", 21),

    PremiumMember("Kabir", 30, "Rahul"),
    PremiumMember("Dev", 35, "Anita")
]


print("Total Monthly Income:", total_monthly_income(all_members))


student_count = sum(
    isinstance(m, StudentMember) for m in all_members
)

print("Student Count:", student_count)


print("Class Name | Count | Income")

for cls in [Member, StudentMember, PremiumMember]:

    group = [m for m in all_members if type(m) is cls]

    print(
        cls.__name__,
        "|",
        len(group),
        "|",
        total_monthly_income(group)
    )