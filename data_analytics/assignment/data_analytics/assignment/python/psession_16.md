# Session - 16 :

# Task - 1 : <p>Create 'fest_iterators.ipynb' with reg_ids from 'FEST001' to 'FEST012'. Turn them into an iterator with iter(), call next() four times to print the first four ids, then use a while True loop with try/except StopIteration to count the remaining ids and print the count (8).</p>

![alt text](image-29.png)

# Task - 2 : <p>In 'fest_iterators.ipynb', load names, departments and amounts from 'fest_registrations.csv' (or recreate the 12 rows), then use zip() to join the three lists and enumerate(start=1) to print 12 lines like '01 | Meet | CSE | Rs 150'. Hint: Number formatting such as f'{i:02d}' pads the serial to two digits.</p>

![alt text](image-30.png)

# Task - 3 : <p>Write a generator function ticket_stream(n) that yields the amount of ticket i for i from 1 to n: 350 when i is divisible by 3, otherwise 150. Call next() five times on ticket_stream(10) to get 150, 150, 350, 150, 150. Then print sys.getsizeof(list(ticket_stream(100000))) next to sys.getsizeof(ticket_stream(100000)) to show the memory difference.</p>

![alt text](image-31.png)

# Task - 4 : <p>Finish with a generator running_total(stream) that yields the cumulative amount from ticket_stream(10000). Use enumerate(..., start=1) in a loop and break at the first ticket where the cumulative total reaches 50000. It must report ticket 231 and total 50050. Save the result line to 'fest_milestone.txt' and submit the notebook with it.</p>

![alt text](image-32.png)