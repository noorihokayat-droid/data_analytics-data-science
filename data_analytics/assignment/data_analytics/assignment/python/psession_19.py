# Session - 19

# Task - 1 : <p>Create 'gym_members.ipynb' and define a class Member with __init__(self, name, age, plan) storing name, age and plan ('Monthly', 'Quarterly' or 'Annual') and an empty list visits. Create five Member objects for a fictional gym you name, and print each object's name, age and plan using attribute access.</p>

class Member:

    def __init__(self, name, age, plan):
        self.name = name
        self.age = age
        self.plan = plan
        self.visits = []


members = [
    Member('Aarav', 22, 'Monthly'),
    Member('Diya', 24, 'Monthly'),
    Member('Kabir', 26, 'Quarterly'),
    Member('Meera', 23, 'Annual'),
    Member('Riya', 25, 'Quarterly')
]

for member in members:
    print(member.name, member.age, member.plan)

# Task - 2 : <p>Add methods check_in(date_text) that appends to visits, visit_count() that returns len(visits), and plan_price() that returns 1200 for Monthly, 3300 for Quarterly and 11000 for Annual. Check in the first object on '2026-03-01', '2026-03-03' and '2026-03-05' and the second on two dates, then print visit_count() and plan_price() for all five objects. Hint: Create visits inside __init__, not at class level, so each object gets its own list.</p>

def check_in(self, date_text):
    self.visits.append(date_text)


def visit_count(self):
    return len(self.visits)


def plan_price(self):
    prices = {
        'Monthly': 1200,
        'Quarterly': 3300,
        'Annual': 11000
    }

    return prices[self.plan]


Member.check_in = check_in
Member.visit_count = visit_count
Member.plan_price = plan_price


members[0].check_in('2026-03-01')
members[0].check_in('2026-03-03')
members[0].check_in('2026-03-05')

members[1].check_in('2026-03-02')
members[1].check_in('2026-03-04')


for member in members:
    print(member.name, member.visit_count(), member.plan_price())

# Task - 3 : <p>Finish with six Member objects whose plans are Monthly, Monthly, Quarterly, Annual, Quarterly, Monthly. Add check-ins so the visit counts differ, then print total revenue (it must be 21200) and the name of the member with the most visits, and write the same lines to 'gym_report.txt'. Run Restart & Run All and submit. Constraint: Do not use inheritance yet.</p>

six_members = [
    Member('Aarav', 22, 'Monthly'),
    Member('Diya', 24, 'Monthly'),
    Member('Kabir', 26, 'Quarterly'),
    Member('Meera', 23, 'Annual'),
    Member('Riya', 25, 'Quarterly'),
    Member('Neel', 27, 'Monthly')
]

visit_dates = [
    ['2026-03-01', '2026-03-03', '2026-03-05', '2026-03-07'],
    ['2026-03-02', '2026-03-04'],
    ['2026-03-03'],
    ['2026-03-01', '2026-03-02', '2026-03-03', '2026-03-04', '2026-03-05'],
    ['2026-03-05', '2026-03-06', '2026-03-07'],
    ['2026-03-06', '2026-03-08']
]

for member, dates in zip(six_members, visit_dates):
    for date in dates:
        member.check_in(date)


revenue = sum(member.plan_price() for member in six_members)

most_visits = max(six_members, key=lambda member: member.visit_count())

print("Total Revenue:", revenue)
print("Most Visits:", most_visits.name)


with open('gym_report.txt', 'w') as file:
    file.write(f"Total Revenue: {revenue}\n")
    file.write(f"Most Visits: {most_visits.name}\n")

# output :-

# Aarav 22 Monthly
# Diya 24 Monthly
# Kabir 26 Quarterly
# Meera 23 Annual
# Riya 25 Quarterly
# Aarav 3 1200
# Diya 2 1200
# Kabir 0 3300
# Meera 0 11000
# Riya 0 3300
# Total Revenue: 21200
# Most Visits: Meera

