# Create interest sets for two friends
friend_a = {"Python", "Cooking", "Hiking", "Movies"}
friend_b = {"Hiking", "Gaming", "Photography", "Python"}

# Set operations
shared_interests = friend_a & friend_b        # Intersection
all_interests = friend_a | friend_b           # Union
unique_to_a = friend_a - friend_b              # Difference

# Output results
print("Shared Interests:", shared_interests)
print("All Interests:", all_interests)
print("Interests unique to Friend A:", unique_to_a)
