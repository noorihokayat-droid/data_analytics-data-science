# session - 7 :

# Task - 1 : <p>Create 'nbfc_rules.ipynb' for a fictional NBFC you name, with an if/elif/else block that sets risk_band from credit_score: 750 or more is 'Prime', 700 or more 'Good', 600 or more 'Watch', otherwise 'Reject'. Copy the block into six cells and test credit_score = 790, 750, 700, 649, 600 and 599. The bands must print Prime, Prime, Good, Watch, Watch and Reject.</p>

![alt text](image-14.png)

# Task - 2 : <p>Add nested conditions for an interest rate on a loan. With monthly_income of 50000 or more: 10.5 when credit_score is 750 or more, 12 when it is 700 or more, else 14. With income from 25000 to 49999: 13 when the score is 700 or more, else 'Needs guarantor'. Below 25000: 'Not eligible'. Test (income, score) = (60000, 780), (55000, 720), (50000, 650), (30000, 710), (30000, 650), (20000, 800). Results: 10.5, 12, 14, 13, 'Needs guarantor', 'Not eligible'.</p>

![alt text](image-15.png)

# Task - 3 : <p>Finish with an approval decision using and, or and not: 'Approve' when credit_score >= 700 and emi_ratio <= 0.4, 'Manual review' when credit_score >= 650 and (emi_ratio <= 0.5 or has_collateral), else 'Reject', plus 'Documents pending' when documents_verified is False. Test (credit_score, emi_ratio, has_collateral, documents_verified) = (720, 0.35, False, True), (680, 0.45, False, True), (690, 0.55, True, False), (640, 0.3, True, True). Run Restart & Run All and submit.</p>

![alt text](image-16.png)

