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
    seen = set()
    for product_id in product_ids:
        if product_id in seen:
            return True
        seen.add(product_id)
    return False
'''
I used a set because it has fast lookups and duplication prevention 
already as well as being memory efficient. When a duplicate is found it will return
earlier rather than going through the entire list, the runtime is then less than
the length of the list. This may find that the first two elements are duplicates, a duplicate in the middle,
no duplicates, or the end of the set is a duplicate. Either way once a duplicate
is found the function terminates'''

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

class TaskQueue:
    def __init__(self):
        # Your initialization here
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_oldest_task(self):
        if not self.tasks:
            return None
        return self.tasks.pop(0)

'''
I chose a list becuase it allows me to add items to the end and the beginning
the add_task() operation will append and takes a short amount of time,
remove_oldest_task() uses pop that takes a bit more time because all elements get
shifted. I chose this over a linked list because it is removing the oldest task only'''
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
        self.seen = set()

    def add(self, value):
        self.seen.add(value)

    def get_unique_count(self):
        return len(self.seen)

'''
I chose a set because it automatically handles duplicates and has an average runtime
for adding values and checking is they were already there
the add operation does a single set insertion and get_unique_count()
uses the sets length making it effective for tracking unique values'''