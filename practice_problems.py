"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    # Your implementation here
    if len(product_ids) == len(set(product_ids)):
        return False
    else:
        return True

test1 = [10, 20, 30, 20, 40]
test2 = [1, 2, 3, 4, 5]

print(has_duplicates(test1))
print(has_duplicates(test2))

# I chose to turn the product_ids to a set and compare the length to the original list to see if the conversion removed any duplicate 
# values since sets automatically remove duplicates. Since the instructions are to provide a boolean value as a response, the loss of 
# order is not a concern, making this the most efficient approach

"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""
class Node:
    def __init__(self, task):
        self.task = task
        self.next = None

class TaskQueue:
    def __init__(self):
        # Your initialization here
        self.front = None
        self.rear = None

    def add_task(self, task):
        new_task = Node(task)

        if self.front is None:
            self.front = new_task
            self.rear = new_task
            return    
        
        self.rear.next = new_task
        self.rear = new_task

    def remove_oldest_task(self):
        if self.front is None:
            return "Task Queue is empty"

        oldest_task = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return oldest_task.task

task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
print(task_queue.remove_oldest_task())

# I chose to do a queue because the instructions require us to maintain a list where the oldest task is serviced first, which 
# follows a queue's structure. However, I also decided to implement it as a linked list rather than utilizing python lists because 
# queues entail the need to constantly remove from the front of the structure which is inefficient in lists because they utilize 
# contiguous memory.

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.list = []

    def add(self, value):
        self.list.append(value)

    def get_unique_count(self):
        return len(set(self.list))

tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
print(tracker.get_unique_count())

# I used a list to maintain the integer values coming in since we only ever need to append to the list, so a list ends up being 
# the most memory efficient and makes the code simple and readable. I then turn that list into a set, which ensures uniqueness 
# by removing duplicates, and return the length of the set.