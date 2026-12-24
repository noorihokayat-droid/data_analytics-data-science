# session- 14 :

# task - 1 : <p>Create 'fest_files.ipynb' and use a loop to generate 12 registrations for a fictional college fest with reg_id (FEST001 to FEST012), name (12 first names you choose), department (cycling CSE, Mech, Civil, EC), ticket_type ('Pass' when the number is divisible by 3, else 'Day') and amount_inr (350 for Pass, 150 for Day). Write them to 'fest_registrations.csv' with the csv module and a header row. Hint: Open the file with newline='' to avoid blank lines on Windows.</p>

![alt text](image-20.png)

# Task - 2 : <p>Read 'fest_registrations.csv' back with csv.DictReader, compute the total collection (2600) and registrations per department (3 each) in a dictionary, and write both to 'fest_summary.txt' using open() in 'w' mode. Reopen the file in 'a' mode to append 'Prepared by <your name>', then print the file with read() and the line count from readlines(). Constraint: Use with open(...) blocks for every file.</p>

![alt text](image-21.png)

# Task - 3 : <p>Convert the same rows into 'fest_registrations.json' with json.dump(indent=2), keeping amount_inr as a number, then read it back with json.load and print the names of all 'Pass' holders (4 names). Hint: csv.DictReader returns every value as a string, so convert amount_inr with int() before dumping.</p>

![alt text](image-22.png)

# Task - 4 : <p>Finish with pathlib: use Path('.').glob('fest_*') to list the four fest_ files you created with each file's name, suffix and size in bytes, confirm each with exists(), and print the folder path with Path.cwd(). Run Restart & Run All and submit the notebook plus 'fest_registrations.csv', 'fest_summary.txt' and 'fest_registrations.json'.</p>

![alt text](image-23.png)