# session - 18 :

# Task - 1 : <p>Create 'recharge_regex.ipynb' that writes 'recharge_sms.txt' with 10 fictional SMS lines like 'Recharge of Rs.299 for 9000000001 done on 14/03/2026. Support: help@fastnet-example.com'. Use invented numbers from 9000000001 to 9000000010, 4 different example-style emails and amounts from Rs.19 to Rs.999. Read the file back and use re.findall() to extract all 10-digit mobile numbers and all emails, printing both lists and their counts.</p>

import re

amounts = [19, 49, 99, 149, 199, 249, 299, 399, 599, 999]

emails = [
    'help@fastnet-example.com',
    'support@speednet-example.com',
    'care@topup-example.org',
    'team@recharge-example.in'
]

with open('recharge_sms.txt', 'w') as file:

    for i in range(10):

        mobile = 9000000001 + i
        day = 14 + i

        file.write(
            f"Recharge of Rs.{amounts[i]} for {mobile} "
            f"done on {day:02d}/03/2026. "
            f"Support: {emails[i % 4]}\n"
        )

with open('recharge_sms.txt', 'r') as file:
    text = file.read()

mobile_pattern = r'\b[6-9]\d{9}\b'

email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

mobiles = re.findall(mobile_pattern, text)
found_emails = re.findall(email_pattern, text)

print("Mobile Numbers:", mobiles)
print("Mobile Count:", len(mobiles))

print("Emails:", found_emails)
print("Email Count:", len(found_emails))

# Task - 2 : <p>In 'recharge_regex.ipynb', use re.search() with groups to print the first DD/MM/YYYY date with .group(), and re.findall() on r'Rs\.(\d+)' to get every amount. Convert the amounts with int() and print the total recharged and the largest recharge. Hint: The dot in 'Rs.' must be escaped as \. in the pattern, or it matches any character.</p>

first_date = re.search(r'\d{2}/\d{2}/\d{4}', text)

print("First Date:", first_date.group())

amounts_found = re.findall(r'Rs\.(\d+)', text)

amount_values = [int(x) for x in amounts_found]

print("Amounts:", amount_values)

print("Total Recharge:", sum(amount_values))

print("Largest Recharge:", max(amount_values))

# Task - 3 : <p>Use re.sub() to write 'recharge_sms_clean.txt' where each mobile number is masked as XXXXXXX001 style (last three digits kept) and each date is rewritten from DD/MM/YYYY to YYYY-MM-DD with backreferences. Print the first 3 cleaned lines. Hint: re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', text) swaps the date parts.</p>

clean_text = re.sub(
    mobile_pattern,
    lambda m: 'XXXXXXX' + m.group()[-3:],
    text
)

clean_text = re.sub(
    r'(\d{2})/(\d{2})/(\d{4})',
    r'\3-\2-\1',
    clean_text
)

with open('recharge_sms_clean.txt', 'w') as file:
    file.write(clean_text)

print("First 3 Cleaned Lines:")

print('\n'.join(clean_text.splitlines()[:3]))

# Task - 4 : <p>Finish with validate_contact(text) using re.fullmatch() that returns 'email', 'mobile' (10 digits starting 6 to 9) or 'invalid'. Test 'help@fastnet-example.com', 'a.b@site.in', '9000000001', '5000000001', 'name@@x.com', '90000', 'info@host' and 'user_1@example.org'. Expected: email, email, mobile, invalid, invalid, invalid, invalid, email. Save one result per line to 'regex_validation.txt' and submit.</p>

def validate_contact(text):

    email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    mobile_pattern = r'[6-9]\d{9}'

    if re.fullmatch(email_pattern, text):
        return 'email'

    elif re.fullmatch(mobile_pattern, text):
        return 'mobile'

    else:
        return 'invalid'


tests = [
    'help@fastnet-example.com',
    'a.b@site.in',
    '9000000001',
    '5000000001',
    'name@@x.com',
    '90000',
    'info@host',
    'user_1@example.org'
]

results = []

for item in tests:

    result = validate_contact(item)

    results.append(result)

    print(item, ":", result)


with open('regex_validation.txt', 'w') as file:

    for result in results:
        file.write(result + '\n')