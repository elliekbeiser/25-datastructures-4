# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!


# 8. Already Seen
# Track a series of user IDs and return the number of new users.
# Input: [101, 102, 101, 103, 104, 102]
# Output: 3

def already_seen(user_ids):
    if not user_ids:
        return 0
    
    seen = {user_ids[0]}
    user_count = 0
    
    for user_id in user_ids[1:]:
        if user_id not in seen:
            user_count += 1
            seen.add(user_id)
    
    return user_count


'''
I chose to use a set data structure for tracking seen user IDs because 
it provides O(1) (I did have to look up what this meant) average time 
complexity for both membership testing and 
insertion operations. The problem required counting "new users" which I 
interpreted as users appearing for the first time after the first user. 
This interpretation aligned with the example outputs of the 3 for the 
given input.

The 30-minute time pressure significantly influenced my approach.
I opted for a straightforward solution that would be easy to implement 
and debug quickly, rather than exploring more complex but potentially 
more efficient alternatives. The set-based solution provided a good 
balance between time complexity and simpler implementation.

Under time constraints, I made the compromise of not handling 
potential error cases like non-integer inputs or extremely large 
datasets that might require different optimization strategies. I also
didn't create a class-based solution that could maintain state between 
multiple calls, instead I focused on the single-function requirement. 
The time pressure led me to prioritize a working solution over elegant 
error handling or extensive documentation. This approach ensured I had a
correct, tested solution within the timeframe, even if it lacked some 
more complex features necessary for usability.

The solution efficiently handles the core requirement with O(n) 
time complexity and O(n) space complexity, which is optimal for this 
problem. The set operations ensure that we only count each unique user 
once on their first appearance after the initial element.
'''