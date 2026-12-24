# Session - 15 :

# Task - 1 :<p>Create 'fest_safe_loader.ipynb' with load_registrations(path) that reads a CSV with csv.DictReader and returns a list of dicts. Use try, except FileNotFoundError (print 'File not found: <path>' and return []), else (print the row count) and finally (print 'Load finished'). Test with 'fest_registrations.csv' (12 rows) and 'missing.csv'. Hint: If you missed the last session, first write a 12-row CSV with reg_id, name, department, ticket_type and amount_inr.</p>

![alt text](image-24.png)

# Task - 2 : <p>Define class InvalidTicketError(Exception) with just pass, and write validate_row(row) that raises it when ticket_type is not 'Day' or 'Pass', or when the amount does not match (Day 150, Pass 350), and lets a ValueError come from int() when amount_inr is not a number. Test 5 rows you build: 2 valid, a 'VIP' ticket, a Day ticket priced 350, and an amount of 'abc'. Print each caught exception message.</p>

![alt text](image-25.png)

![alt text](image-26.png)

# Task - 3 : <p>Finish by writing 'fest_dirty.csv' with 10 rows, 3 of them bad (a 'VIP' ticket, a Day ticket priced 350, an amount of 'abc'). Process it row by row with validate_row(): valid rows go to 'fest_clean.csv', and each bad row's reg_id and error message go to 'fest_errors.txt'. Use finally to print 'Processing complete' and print 'good=7 bad=3'. Submit the notebook and the three files.</p>

![alt text](image-27.png)

![alt text](image-28.png)
