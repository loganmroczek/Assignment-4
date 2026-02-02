# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!
"""
2. Running Total with Reset
Track a running total of values. If a negative number is added, reset the total to 0.
Input: [5, 7, -1, 3, 2]
Output: [5, 12, 0, 3, 5]
"""

def running_total(number_list):
    if not isinstance(number_list, list):
        return "Input must be a list of numbers"

    if not all(isinstance(num, (int,float)) for num in number_list): 
        return "Input must be a list of numbers"
    
    total = 0
    running_total_list = []
    
    for num in number_list:
        if num >= 0:
            total += num
            running_total_list.append(total)
        else:
            total = 0
            running_total_list.append(total)

    return running_total_list

test = [5, 7, -1, 3, 2]
test2 = [5, 7, "error", 3, 2]
print(running_total(test))
print(running_total(test2))

"""
Reflection:

I decided to use Python-delivered lists for my structure since we are not manipulating from the middle or front of a list, so a list is an efficient data structure to 
utilize in terms of memory and simplicity. The function loops through the number_list and keeps a variable for the running total and appends it to a list. If the number 
in the iteration is below 0, it resets the total to 0 as the instructions require. I then return the list of running totals when the loop finishes iterating



The time limit did not significantly influence my decision, as the problem wasn't complicated enough to be rushed by the 30-minute time limit. I had plenty of time,so I 
added error checking on the parameter to ensure it was indeed a list of numbers. I did, however, consider another design implementation and opted for this simpler approach. 
I considered eliminating the total variable and instead using just the list by retrieving the -1 index, and then incrementing it with the current number in the iteration 
before appending. I would have to check if the list was empty to add the first number without pulling the -1 value, so it adds additional code complexity, but it also adds 
an additional operation to pull the value. I didn't think it was worth it to add an operation and increase code complexity, although time was not a consideration in this, 
as I would've had ample time to implement the solution.
"""