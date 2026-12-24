restaurant_names = [
    "  pizza hut ",
    "DOMINOS",
    "KFC",
    "",
    " burger king ",
    "12345",
    "Subway",
    "  taco bell  "
]

amounts = [
    "Rs 150",
    "200.50",
    "Rs 300",
    "Rs 100",
    "Rs 250",
    "Rs 50",
    "Rs 180",
    "Rs 120"
]
valid_count = 0
skipped_count = 0
total_amount = 0.0

for name, amount in zip(restaurant_names, amounts):

    clean_name = name.strip().title()

    if clean_name == "" or clean_name.isdigit():
        print("Invalid restaurant:", name)
        skipped_count += 1
        continue
    amount = amount.replace("Rs", "").strip()
    amount = float(amount)

    valid_count += 1
    total_amount += amount

    print("Restaurant:", clean_name)
    print("Amount:", amount)
print("\n----- FINAL SUMMARY -----")
print("Valid Restaurants:", valid_count)
print("Skipped Restaurants:", skipped_count)
print("Total Amount:", total_amount)